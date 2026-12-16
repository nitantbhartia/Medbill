"""What happened to a mailed letter: Lob's webhooks, a daily catch-up for missed ones, and the hourly retries."""

from __future__ import annotations

import logging
from datetime import datetime, timezone

import config
import lob_client
import mail_orders
import payment
from db import get_db

log = logging.getLogger(__name__)
# Lob's event name -> our step. USPS scans can be missing or out of order, so each step can be reached from any earlier one.
WEBHOOK_STEPS = {
    "letter.certified.in_transit": "in_transit", "letter.certified.in_local_area": "in_transit",
    "letter.certified.processed_for_delivery": "in_transit", "letter.certified.pickup_available": "in_transit",
    "letter.certified.re-routed": "in_transit", "letter.certified.issue": "in_transit",
    "letter.certified.delivered": "delivered", "letter.certified.returned_to_sender": "returned",
}
SCAN_STEPS = {"in transit": "in_transit", "in local area": "in_transit", "processed for delivery": "in_transit",
              "pickup available": "in_transit", "re-routed": "in_transit", "issue": "in_transit",
              "delivered": "delivered", "returned to sender": "returned"}
REACHED_FROM = {"in_transit": ("printing",), "delivered": ("printing", "in_transit"),
                "returned": ("printing", "in_transit", "delivered")}
NOT_MAILED = ("letter.failed", "letter.rejected")


def _utc(iso: str | None) -> str:
    """Lob's ISO time as our UTC stamp. A missing or odd value means now."""
    try:
        return mail_orders.stamp(datetime.fromisoformat((iso or "").replace("Z", "+00:00")).astimezone(timezone.utc))
    except ValueError:
        return mail_orders.stamp()


def _record_step(order: dict, step: str, occurred_at: str) -> None:
    if mail_orders.move(order, REACHED_FROM[step], step):
        mail_orders.add_event(order["bill_id"], step, "lob", order["id"],
                              external_id=f"{order['public_id']}:{step}", occurred_at=occurred_at)


def handle_webhook(event: dict) -> None:
    name = (event.get("event_type") or {}).get("id") or ""
    with get_db() as db:
        row = db.execute("SELECT * FROM mail_orders WHERE lob_id = ?", (event.get("reference_id"),)).fetchone()
    if not row:
        return  # a letter from another product, or one whose id we haven't saved yet (the daily catch-up finds it)
    order = dict(row)
    if name in NOT_MAILED and mail_orders.move(order, ("printing",), "refund_pending", last_error_code=name):
        log.error("Lob could not mail order %s (%s); refunding", order["public_id"], name)
        mail_orders.refund(order["id"])
    elif name in WEBHOOK_STEPS:
        _record_step(order, WEBHOOK_STEPS[name], _utc(event.get("date_created")))


def catch_up() -> None:
    """Daily: read each open letter's scans from Lob, in case a webhook never arrived."""
    for order in _orders("status IN ('printing', 'in_transit')"):
        try:
            letter = lob_client.get_letter(order["lob_id"])
        except (lob_client.LobRejected, lob_client.LobUnavailable):
            continue
        for scan in letter.get("tracking_events") or []:
            step = SCAN_STEPS.get(str(scan.get("name") or "").lower())
            if step:
                _record_step(order, step, _utc(scan.get("time")))
    for order in orders_needing_attention():
        log.warning("Mail order %s needs attention: %s", order["public_id"], order["status"])


def _orders(where: str, params: tuple = ()) -> list[dict]:
    """`where` is always one of the fixed strings in this file."""
    with get_db() as db:
        return [dict(row) for row in db.execute(f"SELECT * FROM mail_orders WHERE {where} ORDER BY id", params).fetchall()]


def orders_needing_attention() -> list[dict]:
    """Returned letters, letters with no delivery scan for two weeks, and refunds that keep failing."""
    return _orders("status = 'returned' OR (status IN ('printing', 'in_transit') AND paid_at < ?) OR (status = 'refund_pending' AND updated_at < ?)",
                   (mail_orders.hours_ago(config.MAIL_NO_SCAN_DAYS * 24), mail_orders.hours_ago(config.MAIL_GIVE_UP_HOURS)))


def check_payment(order: dict) -> int | None:
    """Ask Stripe whether an order was paid, in case its webhook is late. Returns the row id when it is ready to mail."""
    if order["status"] != "awaiting_payment" or not order["stripe_session_id"]:
        return None
    try:
        return mail_orders.record_payment(payment.get_session(order["stripe_session_id"]))
    except (RuntimeError, OSError):
        return None


def run_hourly() -> None:
    """Retry everything that is stuck: unseen payments, letters Lob didn't take, refunds Stripe didn't take."""
    for order in _orders("status = 'awaiting_payment'"):
        check_payment(order)
        if order["created_at"] < mail_orders.hours_ago(config.MAIL_CHECKOUT_HOURS):
            mail_orders.move(order, ("awaiting_payment",), "expired")
    for order in _orders("status = 'submitting' AND updated_at < ?", (mail_orders.hours_ago(config.MAIL_STUCK_MINUTES / 60),)):
        mail_orders.move(order, ("submitting",), "paid")  # the process stopped mid-request
    for order in _orders("status = 'paid'"):
        mail_orders.submit(order["id"])
    for order in _orders("status = 'refund_pending'"):
        mail_orders.refund(order["id"])


def forget_old_letters() -> None:
    """Daily: wipe the text and addresses of finished letters. The payment record stays."""
    marks = ",".join("?" * len(mail_orders.FINISHED))
    with get_db() as db:
        db.execute(f"UPDATE mail_orders SET letter_text = NULL, sender_json = NULL, recipient_json = NULL "
                   f"WHERE status IN ({marks}) AND updated_at < ?",
                   (*mail_orders.FINISHED, mail_orders.hours_ago(config.MAIL_KEEP_TEXT_DAYS * 24)))
