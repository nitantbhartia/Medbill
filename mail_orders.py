"""Letters people pay us to mail: one payment, at most one letter, and a refund whenever we can't mail it.

awaiting_payment -> paid -> submitting -> printing -> in_transit -> delivered | returned
Anything that can't be mailed goes refund_pending -> refunded. An unpaid order ends as expired.
Every change of state is an UPDATE that names the state it expects, so two workers can't both act on an order."""

from __future__ import annotations

import json
import logging
import secrets
from datetime import datetime, timedelta, timezone

import config
import device_appeals
import fax_client
import lob_client
import mail_letter
import payment
from db import get_db

log = logging.getLogger(__name__)
IN_PROGRESS = ("paid", "submitting", "printing", "in_transit", "faxing")
FINISHED = ("delivered", "returned", "refunded", "expired")
MONEY_BACK = ("refund_pending", "refunded")
SANDBOX_LETTER = "sandbox_"


def stamp(moment: datetime | None = None) -> str:
    """UTC, in the same form as SQLite's CURRENT_TIMESTAMP."""
    return (moment or datetime.now(timezone.utc)).strftime("%Y-%m-%d %H:%M:%S")


def parse_time(iso: str | None) -> datetime | None:
    """Lob's ISO time in UTC. None when it is missing or odd."""
    try:
        return datetime.fromisoformat((iso or "").replace("Z", "+00:00")).astimezone(timezone.utc)
    except ValueError:
        return None


def hours_ago(hours: float) -> str:
    return stamp(datetime.now(timezone.utc) - timedelta(hours=hours))


def is_enabled() -> bool:
    return bool(config.MAIL_LETTERS_ENABLED and config.LOB_API_KEY and config.STRIPE_SECRET_KEY)


def get_order(public_id: str) -> dict | None:
    with get_db() as db:
        row = db.execute("SELECT * FROM mail_orders WHERE public_id = ?", (public_id,)).fetchone()
    return dict(row) if row else None


def move(order: dict, expected: tuple[str, ...], status: str, **fields) -> bool:
    """Change state only from an expected one. False means someone else got there first."""
    columns = {"status": status, "updated_at": stamp(), **fields}
    with get_db() as db:
        changed = db.execute(
            f"UPDATE mail_orders SET {', '.join(f'{name} = ?' for name in columns)} "
            f"WHERE id = ? AND status IN ({','.join('?' * len(expected))})",
            (*columns.values(), order["id"], *expected)).rowcount
    return changed == 1


def add_event(bill_id: int | None, kind: str, source: str, order_id: int | None = None,
              detail: dict | None = None, external_id: str | None = None, occurred_at: str | None = None) -> None:
    """A repeated external_id is ignored, so a webhook sent twice adds one event."""
    if not bill_id:
        return
    with get_db() as db:
        db.execute("INSERT OR IGNORE INTO dispute_events (bill_id, mail_order_id, kind, occurred_at, source, external_id, detail_json) "
                   "SELECT ?, ?, ?, ?, ?, ?, ? WHERE EXISTS (SELECT 1 FROM bills WHERE id = ?)",
                   (bill_id, order_id, kind, occurred_at or stamp(), source, external_id, json.dumps(detail or {}), bill_id))


def mailed_today(device_id: str) -> int:
    """Letters the person canceled count too: Stripe keeps its fee on every refund."""
    with get_db() as db:
        return db.execute("SELECT COUNT(*) FROM mail_orders WHERE device_id = ? AND paid_at > ? "
                          "AND (status NOT IN ('refund_pending', 'refunded') OR last_error_code = 'canceled')",
                          (device_id, hours_ago(24))).fetchone()[0]


def create(device_id: str, bill_id: int | None, kind: str, text: str, sender: dict, recipient: dict, disputed: float | None,
           appeal_id: int | None = None, attachments: list[int] | None = None, pages: int | None = None,
           amount_cents: int | None = None, channel: str = "mail", topic: str | None = None, replaces: str | None = None) -> dict:
    """Save the approved letter and open Stripe Checkout. Returns {"order_id", "checkout_url"}.
    An appeal's order has no bill: it names the appeal, the files mailed with the letter and their page count."""
    public_id = secrets.token_urlsafe(config.MAIL_ORDER_ID_BYTES)
    amount = amount_cents or config.MAIL_LETTER_PRICE_CENTS
    with get_db() as db:
        # A second try replaces an unpaid first one. If the old page is paid anyway, record_payment refunds it.
        if appeal_id:
            db.execute("UPDATE mail_orders SET status = 'expired' WHERE appeal_id = ? AND status = 'awaiting_payment'", (appeal_id,))
        else:
            db.execute("UPDATE mail_orders SET status = 'expired' WHERE bill_id = ? AND status = 'awaiting_payment'", (bill_id,))
        db.execute(
            "INSERT INTO mail_orders (public_id, bill_id, appeal_id, device_id, kind, status, letter_text, sender_json, recipient_json, "
            "consent_version, approved_at, amount_cents, disputed, attachments_json, pages, channel, topic, replaces) "
            "VALUES (?, ?, ?, ?, ?, 'awaiting_payment', ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (public_id, bill_id, appeal_id, device_id, kind, text, json.dumps(sender), json.dumps(recipient),
             config.MAIL_CONSENT_VERSION, stamp(), amount, disputed, json.dumps(attachments) if attachments else None, pages, channel,
             topic, replaces))
    try:
        session = payment.create_mail_checkout(public_id, amount, "Fax to your insurer" if channel == "fax" else "Certified letter")
    except (RuntimeError, OSError) as exc:
        move(get_order(public_id), ("awaiting_payment",), "expired", last_error_code="checkout_failed")
        raise payment.CheckoutFailed from exc
    with get_db() as db:
        db.execute("UPDATE mail_orders SET stripe_session_id = ? WHERE public_id = ?", (session["id"], public_id))
    return {"order_id": public_id, "checkout_url": session["url"]}


def create_with_credit(device_id: str, bill_id: int, kind: str, text: str, sender: dict, recipient: dict, disputed: float | None,
                       credit_id: int) -> dict | None:
    """The letter's mailing was bought in the app with the letter, so the order is paid already and goes straight out.
    None when the credit was used by another request first. If it can't be mailed, refund() gives the credit back."""
    public_id = secrets.token_urlsafe(config.MAIL_ORDER_ID_BYTES)
    with get_db() as db:
        row_id = db.execute(
            "INSERT INTO mail_orders (public_id, bill_id, device_id, kind, status, letter_text, sender_json, recipient_json, "
            "consent_version, approved_at, amount_cents, disputed, paid_at) VALUES (?, ?, ?, ?, 'paid', ?, ?, ?, ?, ?, 0, ?, ?)",
            (public_id, bill_id, device_id, kind, text, json.dumps(sender), json.dumps(recipient), config.MAIL_CONSENT_VERSION,
             stamp(), disputed, stamp())).lastrowid
        claimed = db.execute("UPDATE mail_credits SET order_id = ? WHERE id = ? AND order_id IS NULL AND refunded_at IS NULL",
                             (row_id, credit_id)).rowcount == 1
        if not claimed:
            db.execute("DELETE FROM mail_orders WHERE id = ?", (row_id,))
            return None
        db.execute("UPDATE mail_orders SET sandbox = (SELECT sandbox FROM mail_credits WHERE id = ?) WHERE id = ?", (credit_id, row_id))
    add_event(bill_id, "approved", "app", row_id, {"amount": disputed}, external_id=f"{public_id}:approved")
    return {"order_id": public_id, "checkout_url": None, "row_id": row_id}


def _give_credit_back(order_id: int) -> bool:
    """True when the order was paid with a mailing bought in the app, which is now free to use again."""
    with get_db() as db:
        return db.execute("UPDATE mail_credits SET order_id = NULL WHERE order_id = ?", (order_id,)).rowcount == 1


def create_prepaid(device_id: str, appeal_id: int, text: str, sender: dict, recipient: dict, disputed: float | None,
                   attachments: list[int] | None, pages: int, amount_cents: int, channel: str, session_id: str,
                   payment_intent: str | None) -> int:
    """A web appeal's all-in plan already paid for this letter or fax. The order is saved as paid and goes straight out;
    if it fails, only amount_cents of that payment is refunded. Returns the order's row id."""
    public_id = secrets.token_urlsafe(config.MAIL_ORDER_ID_BYTES)
    with get_db() as db:
        # Each Stripe payment can stand behind one order at a time; a refunded one gives its session back.
        db.execute("UPDATE mail_orders SET stripe_session_id = NULL, stripe_payment_intent_id = NULL "
                   "WHERE stripe_session_id = ? AND status IN ('refunded', 'expired')", (session_id,))
        row_id = db.execute(
            "INSERT INTO mail_orders (public_id, bill_id, appeal_id, device_id, kind, status, letter_text, sender_json, recipient_json, "
            "consent_version, approved_at, amount_cents, disputed, attachments_json, pages, channel, prepaid, stripe_session_id, "
            "stripe_payment_intent_id, paid_at) VALUES (?, NULL, ?, ?, 'appeal', 'paid', ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1, ?, ?, ?)",
            (public_id, appeal_id, device_id, text, json.dumps(sender), json.dumps(recipient), config.MAIL_CONSENT_VERSION, stamp(),
             amount_cents, disputed, json.dumps(attachments) if attachments else None, pages, channel, session_id, payment_intent,
             stamp())).lastrowid
    add_event(None, "approved", "web", row_id, {"amount": disputed}, external_id=f"{public_id}:approved")
    return row_id


def record_payment(session: dict) -> int | None:
    """A finished Stripe Checkout session. Returns the order's row id when it is ready to mail."""
    with get_db() as db:
        row = db.execute("SELECT * FROM mail_orders WHERE stripe_session_id = ? OR public_id = ?",
                         (session.get("id"), (session.get("metadata") or {}).get("mail_order_id"))).fetchone()
    if not row or session.get("payment_status") != "paid":
        return None
    order = dict(row)
    paid = {"stripe_session_id": session["id"], "stripe_payment_intent_id": session.get("payment_intent"), "paid_at": stamp()}
    right_amount = session.get("amount_total") == order["amount_cents"] and session.get("currency") == "usd"
    if right_amount and move(order, ("awaiting_payment",), "paid", **paid):
        add_event(order["bill_id"], "approved", "stripe", order["id"], {"amount": order["disputed"]},
                  external_id=f"{order['public_id']}:approved")
        return order["id"]
    # Paid the wrong amount, or paid after the order was replaced or its bill deleted: give the money back.
    if move(order, ("awaiting_payment", "expired"), "refund_pending", last_error_code="unexpected_payment", **paid):
        refund(order["id"])
    return None


def _by_id(order_id: int) -> dict:
    with get_db() as db:
        return dict(db.execute("SELECT * FROM mail_orders WHERE id = ?", (order_id,)).fetchone())


def submit(order_id: int) -> None:
    """Hand a paid letter to Lob. Safe to call again: only one caller can take the order, and Lob sees one key."""
    order = _by_id(order_id)
    if order.get("channel") == "fax":
        return submit_fax(order)
    if not move(order, ("paid",), "submitting", attempts=order["attempts"] + 1):
        return
    if order.get("sandbox"):  # an App Store test purchase: show every step, mail nothing, spend nothing
        return _mailed(order, {"id": f"{SANDBOX_LETTER}{order['public_id']}"})
    try:
        # After a timeout, look before mailing again or giving money back: Lob may have made the letter,
        # and it forgets idempotency keys after a day.
        letter = lob_client.find_letter(order["public_id"]) if order["attempts"] else None
        if not letter:
            if reason := _why_not_mail(order) or _undeliverable_collector_letter(order):
                return _give_up(order, reason)
            try:
                pdf = mail_letter.make_pdf(order["letter_text"], _attachment_paths(order))
            except Exception:  # any rendering problem means we can't mail it, so the person gets their money back
                log.exception("Mail order %s could not be turned into a PDF", order["public_id"])
                return _give_up(order, "pdf_failed")
            described = ({"description": "Insurance appeal"} if order.get("appeal_id")
                         else {"description": "Debt dispute"} if order["kind"] == "collector"
                         else {"description": "Credit report dispute"} if order["kind"] == "credit_bureau"
                         else {"description": "Financial assistance application"} if order["kind"] == "assistance"
                         else {"description": "Itemized bill request"} if order["kind"] == "itemized"
                         else {"description": "Settlement offer"} if order["kind"] == "settlement" else {})
            letter = lob_client.create_letter(pdf, json.loads(order["sender_json"]), json.loads(order["recipient_json"]), order["public_id"],
                                              **described)
    except lob_client.LobRejected as exc:
        return _give_up(order, str(exc))
    except lob_client.LobUnavailable as exc:
        move(order, ("submitting",), "paid", last_error_code=str(exc))
        return
    _mailed(order, letter)
    order = _by_id(order_id)
    if order["cancel_requested_at"]:  # asked for while we didn't know whether Lob had the letter
        try:
            finish_cancel(order)
        except lob_client.LobUnavailable:
            pass  # tried again every few minutes


def _undeliverable_collector_letter(order: dict) -> str | None:
    """A collector letter's addresses aren't checked before payment (checking costs us money), so they're checked now.
    An address USPS can't deliver to means a refund instead of a letter that comes back."""
    if order["kind"] not in config.NO_BILL_MAIL_KINDS:
        return None
    if not order["sender_json"] or not order["recipient_json"]:
        return "forgotten"  # the person deleted their data before it went out
    for field in ("sender_json", "recipient_json"):
        if lob_client.verify_address(json.loads(order[field]))["deliverability"] == "undeliverable":  # LobUnavailable: tried again later
            return "undeliverable_address"
    return None


def _attachment_paths(order: dict) -> list[str]:
    """The appeal's files that go with the letter, in the order the person saw them. A file deleted since is a reason not to mail."""
    wanted = json.loads(order.get("attachments_json") or "[]")
    if not wanted:
        return []
    with get_db() as db:
        rows = {row["id"]: row["path"] for row in db.execute(
            f"SELECT id, path FROM appeal_files WHERE appeal_id = ? AND id IN ({','.join('?' * len(wanted))})", (order["appeal_id"], *wanted))}
    if len(rows) != len(wanted):
        raise FileNotFoundError("an attachment was deleted")
    return [rows[file_id] for file_id in wanted]


def _why_not_mail(order: dict) -> str | None:
    if _by_id(order["id"])["cancel_requested_at"]:
        return "canceled"
    if not order["letter_text"]:
        return "bill_deleted"
    if order["attempts"] and order["paid_at"] < hours_ago(config.MAIL_GIVE_UP_HOURS):
        return "printer_unavailable"
    return None


def _mailed(order: dict, letter: dict) -> None:
    # Lob counts from when it made the letter, which can be well before now after a timeout and a retry.
    prints_at = parse_time(letter.get("send_date"))
    cancel_until = (prints_at - timedelta(minutes=config.MAIL_CANCEL_MARGIN_MINUTES) if prints_at
                    else datetime.now(timezone.utc) + timedelta(minutes=config.MAIL_CANCEL_MINUTES))
    move(order, ("submitting",), "printing", lob_id=letter["id"], tracking_number=letter.get("tracking_number"),
         expected_delivery=letter.get("expected_delivery_date"), cancel_until=stamp(cancel_until), last_error_code=None,
         printing_at=stamp())
    add_event(order["bill_id"], "printing", "lob", order["id"], external_id=f"{order['public_id']}:printing")
    if order["bill_id"] and order["kind"] not in config.NON_DISPUTE_MAIL_KINDS:
        with get_db() as db:
            db.execute("UPDATE bills SET sent_at = ?, sent_channel = 'mail' WHERE id = ?", (stamp(), order["bill_id"]))
    if order.get("appeal_id"):
        with get_db() as db:
            us_day = (datetime.now(timezone.utc) - timedelta(hours=config.US_DAY_OFFSET_HOURS)).date().isoformat()
            db.execute("UPDATE device_appeals SET sent_on = ?, sent_channel = 'mail' WHERE id = ? AND sent_on IS NULL", (us_day, order["appeal_id"]))


def _give_up(order: dict, code: str) -> None:
    log.error("Mail order %s could not be mailed (%s); refunding", order["public_id"], code)
    if move(order, ("submitting",), "refund_pending", last_error_code=code):
        refund(order["id"])


def refund(order_id: int) -> None:
    """Give the money back. If Stripe is down the order stays refund_pending and the hourly job tries again."""
    order = _by_id(order_id)
    if order["status"] != "refund_pending":
        return
    try:
        if _give_credit_back(order["id"]) or not order["stripe_session_id"]:
            pass  # nothing was charged by us: the person can mail it again (unless they deleted their data since)
        elif not order["chargeback_at"]:  # the bank has already taken that money back, and Stripe won't refund it twice
            if order.get("prepaid"):  # part of a bigger payment: give back only this part
                payment.issue_refund_for_checkout_session(order["stripe_session_id"], amount_cents=order["amount_cents"])
            else:
                payment.issue_refund_for_checkout_session(order["stripe_session_id"])
    except (RuntimeError, OSError) as exc:
        log.error("Refund for mail order %s failed: %s", order["public_id"], type(exc).__name__)
        return
    if move(order, ("refund_pending",), "refunded"):
        add_event(order["bill_id"], "refunded", "stripe", order["id"], external_id=f"{order['public_id']}:refunded")
        if order["lob_id"] and order["kind"] not in config.NON_DISPUTE_MAIL_KINDS:  # an order that never reached the printer says nothing about the letters that did
            _restore_sent_date(order["bill_id"])
        if order.get("appeal_id") and order["lob_id"]:  # only the order that went to the printer marked the appeal sent
            with get_db() as db:
                db.execute("UPDATE device_appeals SET sent_on = NULL, sent_channel = NULL WHERE id = ? AND sent_channel = 'mail'", (order["appeal_id"],))


def _restore_sent_date(bill_id: int | None) -> None:
    """A refunded letter wasn't sent, so the bill goes back to the last one that was (or none)."""
    with get_db() as db:
        last = db.execute("SELECT occurred_at, json_extract(detail_json, '$.channel') AS channel FROM dispute_events "
                          "WHERE bill_id = ? AND kind = 'sent' ORDER BY id DESC LIMIT 1", (bill_id,)).fetchone()
        db.execute("UPDATE bills SET sent_at = ?, sent_channel = ? WHERE id = ? AND sent_channel = 'mail'",
                   (last["occurred_at"] if last else None, last["channel"] if last else None, bill_id))


def cancel(order: dict) -> bool:
    """Stop a letter that hasn't been printed yet. True when it was stopped; the refund follows.
    Raises LobUnavailable when the printer didn't answer: the request is kept and tried again every few minutes."""
    order = _by_id(order["id"])
    if order["status"] == "paid" and order["attempts"]:  # Lob may have the letter without us knowing
        move(order, ("paid",), "paid", cancel_requested_at=stamp())
        submit(order["id"])
        order = _by_id(order["id"])
        if order["status"] == "paid" or order["cancel_requested_at"] and order["status"] not in MONEY_BACK:
            raise lob_client.LobUnavailable("unreachable")
    elif move(order, ("paid",), "refund_pending", last_error_code="canceled"):
        refund(order["id"])
        return True
    order = _by_id(order["id"])
    if order["status"] in MONEY_BACK:
        return True
    if order["status"] != "printing" or order["cancel_until"] < stamp():
        return False
    move(order, ("printing",), "printing", cancel_requested_at=stamp())
    return finish_cancel(order)


def finish_cancel(order: dict) -> bool:
    """Ask Lob to stop the letter, and refund it once Lob has."""
    try:
        _stop_at_lob(order["lob_id"])
    except lob_client.LobRejected:
        move(order, ("printing",), "printing", cancel_requested_at=None)
        return False
    if move(order, ("printing",), "refund_pending", last_error_code="canceled"):
        refund(order["id"])
    return _by_id(order["id"])["status"] in MONEY_BACK  # Lob's webhook may have got there first


def _stop_at_lob(lob_id: str) -> None:
    """Returns once the letter is stopped. An earlier try may have worked even though its answer never arrived."""
    if lob_id.startswith(SANDBOX_LETTER):
        return
    try:
        lob_client.cancel_letter(lob_id)
    except (lob_client.LobRejected, lob_client.LobUnavailable):
        if not lob_client.get_letter(lob_id).get("deleted"):
            raise


def record_outside_refund(charge: dict) -> None:
    """Someone refunded a letter in Stripe's dashboard. Stop it if we still can; otherwise the timeline says the money went back."""
    order = _for_payment(charge.get("payment_intent"))
    if not order or not charge.get("refunded") or order["status"] in MONEY_BACK:  # `refunded` is only true for the full amount
        return
    move(order, ("submitting",), "submitting", cancel_requested_at=stamp())  # stopped as soon as Lob answers
    try:
        if cancel(order):
            return
    except lob_client.LobUnavailable:
        pass  # tried again every few minutes
    add_event(order["bill_id"], "money_back", "stripe", order["id"], external_id=f"{order['public_id']}:money_back")


def _for_payment(payment_intent: str | None) -> dict | None:
    with get_db() as db:
        row = db.execute("SELECT * FROM mail_orders WHERE stripe_payment_intent_id = ?", (payment_intent,)).fetchone()
    return dict(row) if row else None


def record_chargeback(dispute: dict) -> None:
    """The person's bank took the payment back. Stop the letter if we still can; one that is on its way stays on its way."""
    order = _for_payment(dispute.get("payment_intent"))
    if not order or order["status"] not in (*IN_PROGRESS, "refund_pending"):
        return
    if not str(dispute.get("status")).startswith("warning"):  # a warning is only a question so far: no money has moved
        with get_db() as db:
            db.execute("UPDATE mail_orders SET chargeback_at = ? WHERE id = ?", (stamp(), order["id"]))
    log.warning("Mail order %s was charged back", order["public_id"])
    if order["status"] == "refund_pending":
        return refund(order["id"])
    move(order, ("submitting",), "submitting", cancel_requested_at=stamp())  # stopped as soon as Lob answers
    try:
        cancel(order)
    except lob_client.LobUnavailable:
        pass  # tried again every few minutes


def record_chargeback_closed(dispute: dict) -> None:
    """We won, so the bank gave us the money. If the letter was never mailed, it belongs to the person."""
    order = _for_payment(dispute.get("payment_intent"))
    if not order or not order["chargeback_at"] or dispute.get("status") != "won":
        return
    with get_db() as db:
        db.execute("UPDATE mail_orders SET chargeback_at = NULL WHERE id = ?", (order["id"],))
    if move(order, ("refunded",), "refund_pending"):
        refund(order["id"])


def forget_device_letters(device_id: str) -> None:
    """The person deleted their data: stop their collector letters if we still can and wipe the text and addresses.
    The payment record stays."""
    with get_db() as db:
        orders = [dict(row) for row in db.execute("SELECT * FROM mail_orders WHERE device_id = ? AND kind IN ('collector', 'credit_bureau')", (device_id,)).fetchall()]
    for order in orders:
        move(order, ("awaiting_payment",), "expired")
        if order["status"] in IN_PROGRESS:
            move(order, ("submitting",), "submitting", cancel_requested_at=stamp())  # stopped as soon as Lob answers
            try:
                cancel(order)
            except lob_client.LobUnavailable:
                pass  # already with the printer: it goes out, but we keep nothing
    with get_db() as db:
        db.executemany("DELETE FROM settlement_results WHERE mail_order_id = ?", [(order["id"],) for order in orders])
        db.execute("UPDATE mail_orders SET device_id = NULL, letter_text = NULL, sender_json = NULL, recipient_json = NULL, disputed = NULL, "
                   "topic = NULL, replaces = NULL, answer = NULL, answered_on = NULL, answer_due_on = NULL "
                   "WHERE device_id = ? AND kind IN ('collector', 'credit_bureau')", (device_id,))


def forget_bill(bill_id: int) -> bool:
    """The bill is being deleted: stop its letters if we still can and wipe their text and addresses.
    The payment record stays. True when a letter is already on its way and can't be stopped."""
    with get_db() as db:
        orders = [dict(row) for row in db.execute("SELECT * FROM mail_orders WHERE bill_id = ?", (bill_id,)).fetchall()]
    still_going = False
    for order in orders:
        move(order, ("awaiting_payment",), "expired")
        if order["status"] not in IN_PROGRESS:
            continue
        move(order, ("submitting",), "submitting", cancel_requested_at=stamp())  # stopped as soon as Lob answers
        try:
            still_going = not cancel(order) or still_going
        except lob_client.LobUnavailable:
            still_going = True
    with get_db() as db:
        db.execute("DELETE FROM dispute_events WHERE bill_id = ?", (bill_id,))
        db.execute("UPDATE mail_orders SET bill_id = NULL, device_id = NULL, letter_text = NULL, sender_json = NULL, "
                   "recipient_json = NULL, disputed = NULL, topic = NULL, replaces = NULL, answer = NULL, answered_on = NULL, "
                   "answer_due_on = NULL WHERE bill_id = ?", (bill_id,))
    return still_going


# ---------------------------------------------------------------- faxed appeals: same payment, refund and chargeback handling

def fax_callback_key(public_id: str) -> str:
    import hashlib
    import hmac
    return hmac.new(config.SECRET_KEY.encode(), f"fax:{public_id}".encode(), hashlib.sha256).hexdigest()[:32]


def submit_fax(order: dict) -> None:
    """Hand a paid fax to Sinch once. A fax can't be called back, so after a failed start we look before sending again."""
    if order.get("fax_id") or not move(order, ("paid",), "submitting", attempts=order["attempts"] + 1):
        return
    if reason := _why_not_mail(order):
        return _give_up(order, reason)
    to = json.loads(order["recipient_json"] or "{}").get("fax")
    try:
        pdf = mail_letter.make_pdf(order["letter_text"], _attachment_paths(order), top_margin_for_address=False)
    except Exception:
        log.exception("Fax order %s could not be turned into a PDF", order["public_id"])
        return _give_up(order, "pdf_failed")
    callback = f"{config.APP_URL.rstrip('/')}/api/fax/status/{order['public_id']}/{fax_callback_key(order['public_id'])}"
    try:
        fax = fax_client.send(pdf, to, callback, header="Insurance appeal")
    except fax_client.FaxRejected as exc:
        return _give_up(order, str(exc))
    except fax_client.FaxUnavailable as exc:
        # Sinch may have taken it anyway; the person sees "sending" and the hourly job asks a person to check.
        move(order, ("submitting",), "submitting", last_error_code=str(exc))
        return
    move(order, ("submitting",), "faxing", fax_id=fax.get("id"), last_error_code=None)


def check_fax(order: dict) -> None:
    """Read the fax's status from Sinch and act on it: delivered marks the appeal sent; failed gives the money back."""
    if order.get("status") != "faxing" or not order.get("fax_id"):
        return
    try:
        fax = fax_client.get(order["fax_id"])
    except (fax_client.FaxRejected, fax_client.FaxUnavailable):
        return
    outcome = fax_client.DONE.get(str(fax.get("status") or "").upper())
    if outcome == "delivered" and move(order, ("faxing",), "delivered"):
        if order.get("appeal_id"):
            with get_db() as db:
                us_day = (datetime.now(timezone.utc) - timedelta(hours=config.US_DAY_OFFSET_HOURS)).date().isoformat()
                db.execute("UPDATE device_appeals SET sent_on = ?, sent_channel = 'fax' WHERE id = ? AND sent_on IS NULL",
                           (us_day, order["appeal_id"]))
            device_appeals.add_event(order["appeal_id"], "faxed")
            device_appeals.remove_denial_pages(order["appeal_id"])  # the insurer has every page now
    elif outcome == "failed" and move(order, ("faxing",), "refund_pending", last_error_code=f"fax_{fax.get('errorType') or 'failed'}".lower()):
        refund(order["id"])
