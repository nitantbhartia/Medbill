"""What happened to a mailed letter: Lob's webhooks, a daily catch-up for missed ones, and the hourly retries."""

from __future__ import annotations

import logging
import billing_directory
import config
import email_service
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
NOT_MAILED = ("letter.failed", "letter.rejected", "letter.deleted")


def _utc(iso: str | None) -> str:
    """Lob's ISO time as our UTC stamp. A missing or odd value means now."""
    return mail_orders.stamp(mail_orders.parse_time(iso))


def _record_step(order: dict, step: str, occurred_at: str) -> None:
    if mail_orders.move(order, REACHED_FROM[step], step, **{f"{step}_at": occurred_at}):
        billing_directory.record_mail_result(order, step)
        mail_orders.add_event(order["bill_id"], step, "lob", order["id"],
                              external_id=f"{order['public_id']}:{step}", occurred_at=occurred_at)
        if step in ("in_transit", "delivered") and order.get("appeal_id"):
            import device_appeals  # printed and gone, so it can't be canceled any more: the app promises the photos go now
            device_appeals.remove_denial_pages(order["appeal_id"])
        if step == "returned" and order.get("appeal_id"):
            # The insurer never got it, so the decision clock never started and the person can send it again.
            with get_db() as db:
                db.execute("UPDATE device_appeals SET sent_on = NULL, sent_channel = NULL WHERE id = ? AND sent_channel = 'mail' "
                           "AND decision IS NULL", (order["appeal_id"],))


def handle_webhook(event: dict) -> None:
    name = (event.get("event_type") or {}).get("id") or ""
    with get_db() as db:
        row = db.execute("SELECT * FROM mail_orders WHERE lob_id = ?", (event.get("reference_id"),)).fetchone()
    if not row:
        return  # a letter from another product, or one whose id we haven't saved yet (the daily catch-up finds it)
    order = dict(row)
    if name in NOT_MAILED:
        _refund_unmailed(order, name)
    elif name in WEBHOOK_STEPS:
        _record_step(order, WEBHOOK_STEPS[name], _utc(event.get("date_created")))


def _refund_unmailed(order: dict, reason: str) -> None:
    if mail_orders.move(order, ("printing",), "refund_pending", last_error_code=reason):
        log.warning("Order %s was not mailed (%s); refunding", order["public_id"], reason)
        mail_orders.refund(order["id"])


def _read_from_lob(orders: list[dict]) -> None:
    """Each letter's own record at Lob, in case a webhook never arrived."""
    for order in orders:
        try:
            letter = lob_client.get_letter(order["lob_id"])
        except (lob_client.LobRejected, lob_client.LobUnavailable):
            continue
        if letter.get("deleted"):
            _refund_unmailed(order, "letter.deleted")
            continue
        if letter.get("status") == "failed":  # Lob couldn't turn it into a printable letter, so it is never mailed
            _refund_unmailed(order, "letter.failed")
            continue
        for scan in letter.get("tracking_events") or []:
            step = SCAN_STEPS.get(str(scan.get("name") or "").lower())
            if step:
                _record_step(order, step, _utc(scan.get("time")))


def catch_up() -> None:
    """Daily: every open letter."""
    _read_from_lob(_orders("status IN ('printing', 'in_transit') AND sandbox = 0 AND paid_at > ?", (mail_orders.hours_ago(config.MAIL_KEEP_TEXT_DAYS * 24),)))
    for order in orders_needing_attention():
        log.warning("Mail order %s needs attention: %s", order["public_id"], order["status"])


def _orders(where: str, params: tuple = ()) -> list[dict]:
    """`where` is always one of the fixed strings in this file."""
    with get_db() as db:
        return [dict(row) for row in db.execute(f"SELECT * FROM mail_orders WHERE {where} ORDER BY id", params).fetchall()]


def orders_needing_attention() -> list[dict]:
    """Returned letters, letters with no delivery scan for two weeks, refunds that keep failing, and paid letters the printer hasn't taken."""
    return _orders("sandbox = 0 AND (status = 'returned' OR (status IN ('printing', 'in_transit') AND paid_at < ?) OR (status = 'refund_pending' AND updated_at < ?) "
                   "OR (status IN ('paid', 'submitting') AND paid_at < ?) OR (status = 'faxing' AND paid_at < ?))",
                   (mail_orders.hours_ago(config.MAIL_NO_SCAN_DAYS * 24), mail_orders.hours_ago(config.MAIL_GIVE_UP_HOURS),
                    mail_orders.hours_ago(config.MAIL_ALERT_HOURS), mail_orders.hours_ago(24)))


ALERTS = {"returned": "came back to the sender", "faxing": "is a fax with no result after a day", "refund_pending": "is owed a refund that keeps failing",
          "printing": "has no delivery scan after two weeks", "in_transit": "has no delivery scan after two weeks",
          "paid": "is paid but the printer hasn't taken it", "submitting": "is paid but the printer hasn't taken it"}


def alert_team() -> None:
    """One email about letters that need a person, sent once for each problem. Order numbers only, nothing about the patient."""
    # One problem can show as two statuses, so the problem's words are what we remember.
    orders = [o for o in orders_needing_attention() if o["alerted_status"] != ALERTS[o["status"]]]
    if not orders or not config.OPS_NOTIFY_EMAIL:
        return
    lines = "".join(f"<li>Order {o['public_id']} {ALERTS[o['status']]}. Last error: {o['last_error_code'] or 'none'}.</li>" for o in orders)
    if not email_service.send_email(config.OPS_NOTIFY_EMAIL, f"[BillKarma] Mailed letters that need attention: {len(orders)}", f"<ul>{lines}</ul>"):
        return
    with get_db() as db:
        db.executemany("UPDATE mail_orders SET alerted_status = ? WHERE id = ?", [(ALERTS[o["status"]], o["id"]) for o in orders])


def retry_cancellations() -> None:
    """Letters someone canceled while the printer wasn't answering."""
    for order in _orders("status = 'paid' AND cancel_requested_at IS NOT NULL"):
        mail_orders.submit(order["id"])
    for order in _orders("status = 'printing' AND cancel_requested_at IS NOT NULL"):
        try:
            mail_orders.finish_cancel(order)
        except lob_client.LobUnavailable:
            continue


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
    for order in _orders("status = 'submitting' AND channel = 'mail' AND updated_at < ?", (mail_orders.hours_ago(config.MAIL_STUCK_MINUTES / 60),)):
        mail_orders.move(order, ("submitting",), "paid")  # the process stopped mid-request; Lob's idempotency key stops a double letter
    for order in _orders("status = 'paid'"):
        mail_orders.submit(order["id"])
    for order in _orders("status = 'faxing' AND updated_at < ?", (mail_orders.hours_ago(config.FAX_WATCH_MINUTES / 60),)):
        mail_orders.check_fax(order)  # in case Sinch's callback never arrived
    # A fax the service never confirmed taking blocks another try, so after a few hours it counts as failed.
    for order in _orders("status = 'submitting' AND channel = 'fax' AND fax_id IS NULL AND updated_at < ?", (mail_orders.hours_ago(config.FAX_GIVE_UP_HOURS),)):
        mail_orders.move(order, ("submitting",), "refund_pending", last_error_code="fax_not_confirmed")
    for order in _orders("status = 'refund_pending'"):
        mail_orders.refund(order["id"])
    # A letter that fails does so before it is printed, so the new ones are read every hour. Reading is free.
    _read_from_lob(_orders("status = 'printing' AND paid_at > ?", (mail_orders.hours_ago(config.MAIL_WATCH_HOURS),)))
    alert_team()


def forget_old_letters() -> None:
    """Daily: wipe the text and addresses of finished letters, and of mailed ones USPS has stopped reporting on. The payment record stays."""
    done = (*mail_orders.FINISHED, "printing", "in_transit")
    marks = ",".join("?" * len(done))
    with get_db() as db:
        db.execute(f"UPDATE mail_orders SET letter_text = NULL, sender_json = NULL, recipient_json = NULL "
                   f"WHERE status IN ({marks}) AND updated_at < ?",
                   (*done, mail_orders.hours_ago(config.MAIL_KEEP_TEXT_DAYS * 24)))
