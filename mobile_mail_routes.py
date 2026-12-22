"""iOS app API: the dispute timeline, the follow-up letter, and letters we mail for a fee."""

from __future__ import annotations

import json
import re
import time

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Request
from fastapi.concurrency import run_in_threadpool
from fastapi.responses import RedirectResponse

import bill_contact
import billing_directory
import config
import device_appeals
import dispute_timeline
import follow_up_letter
import hold_calls
import lob_client
import mail_letter
import mail_letters
import mail_orders
import mail_tracking
import mobile_auth
import mobile_purchases
import own_price
import report
import spend_limits
from api import _check_rate_limit, _request_client_key
from compliance import log_audit
from db import get_db
from mobile_routes import ok

router = APIRouter()
ADDRESS_FIELDS = {"name": config.MAIL_NAME_MAX_LEN, "line1": config.MAIL_LINE_MAX_LEN, "line2": config.MAIL_LINE_MAX_LEN,
                  "city": config.MAIL_LINE_MAX_LEN, "state": 2, "zip": 10}
CHECK_THE_UNIT = {"deliverable_unnecessary_unit", "deliverable_incorrect_unit", "deliverable_missing_unit"}
PO_BOX = re.compile(r"\bP\.?\s*O\.?\s*Box\b", re.IGNORECASE)
ONE_LINE_ADDRESS = re.compile(r"(?P<street>.+?),\s*(?P<city>[^,]+),\s*(?P<state>[A-Za-z]{2})\.?,?\s+(?P<zip>\d{5}(?:-\d{4})?)\s*$", re.DOTALL)


_checked: dict[tuple, tuple[dict, float]] = {}  # in memory only


NO_UNLOCK_KINDS = {"assistance", "itemized", "settlement"}  # anyone can apply for financial assistance, ask for the itemized bill or offer to settle; the mailing itself is paid first


def _open_bill(device_id: str, bill_id: int, kind: str | None = None) -> dict:
    mobile_auth.require_device_bill_access(device_id, bill_id)
    if kind not in NO_UNLOCK_KINDS:
        mobile_purchases.ensure_unlocked(device_id, bill_id)
    with get_db() as db:
        return dict(db.execute("SELECT * FROM bills WHERE id = ?", (bill_id,)).fetchone())


FIELD_NAMES = {"name": "name", "line1": "street address", "line2": "apartment or suite", "city": "city", "state": "state", "zip": "ZIP code"}


def _address(payload, who: str) -> dict:
    """Structured fields only, so a suite is never lost."""
    if not isinstance(payload, dict):
        raise HTTPException(400, f"{who} address is missing")
    address = {field: " ".join(str(payload.get(field) or "").split()) for field in ADDRESS_FIELDS}
    for field, limit in ADDRESS_FIELDS.items():
        if len(address[field]) > limit:
            raise HTTPException(400, f"{who} {FIELD_NAMES[field]} can be at most {limit} characters.")
        if not address[field] and field != "line2":
            raise HTTPException(400, f"{who} {FIELD_NAMES[field]} is missing.")
    address["state"] = address["state"].upper()
    if not re.fullmatch(r"[A-Z]{2}", address["state"]) or not re.fullmatch(r"\d{5}(-\d{4})?", address["zip"]):
        raise HTTPException(400, f"{who} address needs a two-letter state and a ZIP code")
    return address


def _split_address(text: str | None) -> dict | None:
    """The bill's or directory's one-line address as fields for the person to check. None when it can't be read safely."""
    match = ONE_LINE_ADDRESS.search(" ".join((text or "").split()))
    if not match:
        return None
    street, _, unit = match["street"].partition(",")
    if "," in unit or not (PO_BOX.search(street) or re.match(r"\d", street)):
        return None  # a department or hospital name is mixed in
    return {"line1": street.strip(), "line2": unit.strip(), "city": match["city"].strip(), "state": match["state"].upper(), "zip": match["zip"]}


def _came_back_from(bill_id: int, address: dict | None) -> bool:
    with get_db() as db:
        rows = db.execute("SELECT recipient_json FROM mail_orders WHERE bill_id = ? AND status = 'returned'", (bill_id,)).fetchall()
    failed = [json.loads(row["recipient_json"] or "{}") for row in rows]
    return any(address and all(str(old.get(key) or "").lower() == address[key].lower() for key in ("line1", "city", "state")) for old in failed)


def _check_with_lob(address: dict, device_id: str, request: Request) -> dict:
    """Lob charges for each look, so an address checked in the last hour isn't looked up again. The name isn't part of the check."""
    now = time.monotonic()
    for old in [key for key, (_, at) in list(_checked.items()) if now - at > config.MAIL_CHECK_REUSE_SECONDS]:
        _checked.pop(old, None)
    key = tuple(address[field].lower() for field in ("line1", "line2", "city", "state", "zip"))
    found = _checked.get(key, (None, now))[0]
    if not found:
        spend_limits.count_lookup(device_id, _request_client_key(request), paid=_has_paid(device_id))
        found = _ask_lob(address)
        _checked[key] = (found, now)
    return {"result": found["result"], "normalized": {**found["normalized"], "name": address["name"]}}


def _has_paid(device_id: str) -> bool:
    """This phone has paid real money for something: a report, an appeal or a letter. Plus from RevenueCat counts too;
    free Plus earned in the app doesn't."""
    with get_db() as db:
        if db.execute(
            "SELECT 1 FROM report_unlocks u JOIN bill_access_sessions s ON s.bill_id = u.bill_id WHERE s.session_id = ? "
            "AND u.status = 'paid' AND u.stripe_session_id NOT LIKE 'plus:%' LIMIT 1", (device_id,)).fetchone():
            return True
        if db.execute("SELECT 1 FROM device_appeals WHERE device_id = ? AND unlock_key LIKE 'iap:%' LIMIT 1", (device_id,)).fetchone():
            return True
        if db.execute("SELECT 1 FROM mail_orders WHERE device_id = ? AND paid_at IS NOT NULL LIMIT 1", (device_id,)).fetchone():
            return True
        row = db.execute("SELECT plus_active FROM mobile_entitlements WHERE device_id = ?", (device_id,)).fetchone()
    return bool(row and row["plus_active"])


def _ask_lob(address: dict) -> dict:
    try:
        found = lob_client.verify_address(address)
    except lob_client.LobRejected:
        return {"result": "undeliverable", "normalized": address}
    except lob_client.LobUnavailable as exc:
        raise HTTPException(503, "We can't check addresses right now. Please try again later.") from exc
    deliverability = found["deliverability"]
    result = "ok" if deliverability == "deliverable" else "check_unit" if deliverability in CHECK_THE_UNIT else "undeliverable"
    return {"result": result, "normalized": found["normalized"]}


def _require_enabled() -> None:
    if not mail_orders.is_enabled():
        raise HTTPException(503, "Mailing isn't available right now.")


def _has_charges(bill_id: int) -> bool:
    with get_db() as db:
        return bool(db.execute("SELECT 1 FROM findings WHERE bill_id = ? AND finding_type != 'price_info' LIMIT 1", (bill_id,)).fetchone())


def _has_lower_posted_price(bill_id: int) -> bool:
    """The hospital's own price file lists a lower cash price for something on this bill, so there's a request to mail."""
    found = own_price.compare(bill_id)
    return bool(found and found.get("over"))  # no "over" when no hospital matched


def _require_a_mailable_bill(device_id: str, kind: str | None = None) -> None:
    """Address checks cost us money, so they are only for someone who could mail a letter. A bill with nothing to dispute is
    unlocked for free, so it doesn't count, except for a financial assistance application, which needs only a bill. Those
    checks come out of the smaller budget for people who haven't paid."""
    with get_db() as db:
        bills = [row["bill_id"] for row in db.execute("SELECT bill_id FROM bill_access_sessions WHERE session_id = ? ORDER BY bill_id DESC", (device_id,))]
    if kind in NO_UNLOCK_KINDS and bills:
        return
    if any(report.is_unlocked(bill_id) and (_has_charges(bill_id) or _has_lower_posted_price(bill_id)) for bill_id in bills):
        return
    with get_db() as db:
        if db.execute("SELECT 1 FROM device_appeals WHERE device_id = ? AND unlocked_at IS NOT NULL LIMIT 1", (device_id,)).fetchone():
            return
    raise HTTPException(403, "Unlock a bill with charges to dispute before mailing a letter.")


@router.get("/api/m/bills/{bill_id}/timeline")
def timeline(bill_id: int, device_id: str = Depends(mobile_auth.device_from_request)):
    mobile_auth.require_device_bill_access(device_id, bill_id)
    with get_db() as db:
        device = db.execute("SELECT situations_json FROM mobile_devices WHERE device_id = ?", (device_id,)).fetchone()
    in_collections = "collections" in json.loads(device["situations_json"] or "[]")
    return ok({**dispute_timeline.build(bill_id), "in_collections": in_collections})


@router.post("/api/m/bills/{bill_id}/reply")
def reply(bill_id: int, payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    """What the hospital said, when it isn't an outcome. Lowered and no change go to /outcome."""
    mobile_auth.require_device_bill_access(device_id, bill_id)
    if payload.get("kind") not in config.REPLY_KINDS:
        raise HTTPException(400, f"kind must be one of: {', '.join(sorted(config.REPLY_KINDS))}")
    dispute_timeline.record_reply(bill_id, payload["kind"], dispute_timeline.valid_reply_date(payload.get("received_on")))
    return ok(dispute_timeline.build(bill_id))


@router.post("/api/m/bills/{bill_id}/follow-up-letter")
def make_follow_up(bill_id: int, payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    _open_bill(device_id, bill_id)
    name = str(payload.get("requestor_name") or "[Your Name]")[:config.MAX_NAME_LEN]
    account = str(payload.get("account_number") or "[Account Number]")[:config.MAX_ACCOUNT_NUMBER_LEN]
    letter = follow_up_letter.build(bill_id, name, account)
    if not letter:
        raise HTTPException(409, "Send your first letter before a follow-up.")
    return ok({**letter, "bill_id": bill_id})


@router.get("/api/m/bills/{bill_id}/mail-options")
def mail_options(bill_id: int, kind: str | None = None, device_id: str = Depends(mobile_auth.device_from_request)):
    bill = _open_bill(device_id, bill_id, kind)
    if not mail_orders.is_enabled():
        return ok({"enabled": False, "price_cents": config.MAIL_LETTER_PRICE_CENTS, "consent_version": config.MAIL_CONSENT_VERSION,
                   "included": False, "recipient": None, "recipient_text": None, "recipient_source": None, "po_box": False, "phone": None})
    contact = bill_contact.contact_for(bill)
    text = contact["address"]
    if text and _came_back_from(bill_id, _split_address(text)):
        text = None  # the last letter to this address was returned, so the person types the right one
    source = None if not text else "bill" if bill.get("billing_address") else "verified" if contact["source"] == "verified" else "directory"
    return ok({"enabled": True, "price_cents": config.MAIL_LETTER_PRICE_CENTS, "consent_version": config.MAIL_CONSENT_VERSION,
               "included": kind not in NO_UNLOCK_KINDS and mobile_purchases.mail_credit(device_id, bill_id) is not None, "recipient": _split_address(text), "recipient_text": text, "recipient_source": source,
               "recipient_note": contact.get("note") if source == "verified" else None,
               "po_box": bool(PO_BOX.search(text or "")), "phone": contact["phone"],
               "address_call": hold_calls.address_call_offer(device_id, bill_id) if source != "bill" else None})


@router.post("/api/m/mail/check-address")
def check_address(request: Request, payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    """Nothing is stored. The address goes to Lob, so the person must have agreed first."""
    _require_enabled()
    if payload.get("agreed_to_share") is not True:
        raise HTTPException(400, "Tap Agree and continue first.")
    _require_a_mailable_bill(device_id, payload.get("kind"))
    if not _check_rate_limit(f"m-mail-check:{device_id}", config.MAIL_CHECKS_PER_HOUR):
        raise HTTPException(429, "Too many address checks. Try again later.")
    return ok(_check_with_lob(_address(payload.get("address"), "The"), device_id, request))


def _letter_for_paper(payload: dict) -> tuple[str, dict, dict]:
    sender, recipient = _address(payload.get("sender"), "Your"), _address(payload.get("recipient"), "The hospital's")
    text = payload.get("letter_text")
    if not isinstance(text, str) or not text.strip():
        raise HTTPException(400, "letter_text is missing")
    if len(text) > config.MAIL_MAX_TEXT_LEN:
        raise HTTPException(400, "This letter is too long to mail. Choose fewer charges.")
    return mail_letter.prepare_text(text, sender, recipient), sender, recipient


@router.post("/api/m/bills/{bill_id}/mail-preview")
def mail_preview(bill_id: int, payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    """The letter exactly as it will be printed, with anything still to fill in."""
    _open_bill(device_id, bill_id, payload.get("kind"))
    _require_enabled()
    text, sender, recipient = _letter_for_paper(payload)
    return ok({"letter_text": text, "pages": mail_letter.page_count(text), "max_pages": config.MAIL_MAX_PAGES,
               "blanks": mail_letter.blanks_left(text), "unprintable": _unprintable(text, sender, recipient)})


def _unprintable(text: str, sender: dict, recipient: dict) -> list[str]:
    return mail_letter.unprintable(text, *sender.values(), *recipient.values())


def _refuse_unmailable(bill_id: int, device_id: str, payload: dict) -> None:
    if payload.get("kind") not in config.MAIL_KINDS:
        raise HTTPException(400, f"kind must be one of: {', '.join(sorted(config.MAIL_KINDS))}")
    if payload.get("consent_version") != config.MAIL_CONSENT_VERSION:
        raise HTTPException(400, "Update the app to mail a letter.")
    if payload["kind"] == "follow_up" and not follow_up_letter.first_letter(bill_id):
        raise HTTPException(409, "Send your first letter before a follow-up.")
    if payload["kind"] == "own_price":
        if not _has_lower_posted_price(bill_id):
            raise HTTPException(409, "The hospital's price file doesn't list a lower price for this bill.")
    elif payload["kind"] in NO_UNLOCK_KINDS:
        if payload.get("pay_with") == "included":
            raise HTTPException(402, "Mailing included with a letter is for that letter. Pay for mailing to send this one.")
    elif not _has_charges(bill_id):
        raise HTTPException(409, "This bill has no charges to dispute.")
    if payload["kind"] in config.NON_DISPUTE_MAIL_KINDS:
        with get_db() as db:
            if db.execute(f"SELECT 1 FROM mail_orders WHERE bill_id = ? AND kind = ? AND status IN ({', '.join('?' * len(mail_orders.IN_PROGRESS))})",
                          (bill_id, payload["kind"], *mail_orders.IN_PROGRESS)).fetchone():
                raise HTTPException(409, "This letter is already on its way.")
    elif dispute_timeline.is_being_mailed(bill_id):
        raise HTTPException(409, "A letter for this bill is already being mailed.")
    if mail_orders.mailed_today(device_id) >= config.MAIL_LETTERS_PER_DAY:
        raise HTTPException(429, f"You can mail up to {config.MAIL_LETTERS_PER_DAY} letters a day. Try again tomorrow.")


@router.post("/api/m/bills/{bill_id}/mail-orders")
def create_order(request: Request, bill_id: int, payload: dict, background: BackgroundTasks,
                 device_id: str = Depends(mobile_auth.device_from_request)):
    """The person approved this exact text and recipient. Everything the app checked is checked again here."""
    _open_bill(device_id, bill_id, payload.get("kind"))
    _require_enabled()
    _refuse_unmailable(bill_id, device_id, payload)
    if not _check_rate_limit(f"m-mail-order:{device_id}", config.MAIL_CHECKS_PER_HOUR):
        raise HTTPException(429, "Too many tries. Try again later.")
    text, sender, recipient = _letter_for_paper(payload)
    if text != payload["letter_text"].strip():
        raise HTTPException(409, "The letter changed. Review it again before you pay.")
    if mail_letter.blanks_left(text):
        raise HTTPException(400, "Fill in the blanks in your letter first.")
    if characters := _unprintable(text, sender, recipient):
        raise HTTPException(400, f"We can't print these characters: {' '.join(characters[:10])}. Use English letters instead.")
    if mail_letter.page_count(text) > config.MAIL_MAX_PAGES:
        raise HTTPException(400, f"Letters can be at most {config.MAIL_MAX_PAGES} pages. Choose fewer charges.")
    for address, confirmed, who in ((sender, payload.get("sender_unit_confirmed"), "your"),
                                    (recipient, payload.get("recipient_unit_confirmed"), "the hospital's")):
        result = _check_with_lob(address, device_id, request)["result"]
        if result == "undeliverable" or (result == "check_unit" and confirmed is not True):
            raise HTTPException(400, f"USPS can't deliver to {who} address. Check it and try again.")
    disputed = payload.get("disputed")
    disputed = float(disputed) if isinstance(disputed, (int, float)) and not isinstance(disputed, bool) else None
    if payload.get("pay_with") == "included":
        credit = mobile_purchases.mail_credit(device_id, bill_id)
        created = credit and mail_orders.create_with_credit(device_id, bill_id, payload["kind"], text, sender, recipient, disputed, credit)
        if not created:
            raise HTTPException(402, "Mailing isn't included with this letter. Pay for mailing to send it.")
        background.add_task(mail_orders.submit, created.pop("row_id"))
        log_audit(action="mail_order_created", resource_type="mail_order", resource_id=created["order_id"], bill_id=bill_id,
                  metadata={"paid_with": "included"})
        return ok(created)
    try:
        created = mail_orders.create(device_id, bill_id, payload["kind"], text, sender, recipient, disputed)
    except mail_orders.payment.CheckoutFailed as exc:
        raise HTTPException(502, "We couldn't open the payment page. You haven't been charged.") from exc
    log_audit(action="mail_order_created", resource_type="mail_order", resource_id=created["order_id"], bill_id=bill_id)
    return ok(created)


# ── Answering a debt collector: the letter isn't tied to a bill, and its details stay on the phone ──────────────
# Nothing is checked with Lob before payment, since that costs us money and anyone can open the app. The letter goes
# to Lob only once Stripe has the payment, and a letter Lob can't deliver is refunded.

def _collector_letter(payload: dict) -> tuple[str, dict, dict]:
    sender, recipient = _address(payload.get("sender"), "Your"), _address(payload.get("recipient"), "The collector's")
    text = payload.get("letter_text")
    if not isinstance(text, str) or not text.strip():
        raise HTTPException(400, "letter_text is missing")
    if len(text) > config.MAIL_MAX_TEXT_LEN:
        raise HTTPException(400, "This letter is too long to mail.")
    return mail_letter.prepare_text(text, sender, recipient), sender, recipient


def _is_bureau(recipient: dict) -> bool:
    """The letter goes to one of the bureaus' own dispute addresses, so this route can't mail anything else as a bureau dispute."""
    def norm(value) -> str:
        return "".join(ch for ch in str(value or "").upper() if ch.isalnum())
    return any(norm(recipient.get("line1")) == norm(b["line1"]) and norm(recipient.get("zip"))[:5] == norm(b["zip"])[:5]
               for b in config.CREDIT_BUREAUS)


@router.get("/api/m/credit-bureaus")
def credit_bureaus(device_id: str = Depends(mobile_auth.device_from_request)):
    return ok({"bureaus": config.CREDIT_BUREAUS})


@router.get("/api/m/collector/known-address")
def collector_known_address(name: str = "", device_id: str = Depends(mobile_auth.device_from_request)):
    """Only the collector's name is sent, when the person taps to look it up. Nothing about them is kept."""
    if not _check_rate_limit(f"m-collector-lookup:{device_id}", config.COLLECTOR_LOOKUPS_PER_HOUR):
        raise HTTPException(429, "Too many lookups. Try again later.")
    found = billing_directory.collector_address(name[:120])
    return ok({"address": found["address"], "label": found["label"]} if found else {"address": None, "label": None})


@router.get("/api/m/collector/mail-options")
def collector_mail_options(device_id: str = Depends(mobile_auth.device_from_request)):
    return ok({"enabled": mail_orders.is_enabled(), "price_cents": config.MAIL_LETTER_PRICE_CENTS, "consent_version": config.MAIL_CONSENT_VERSION,
               "included": False, "recipient": None, "recipient_text": None, "recipient_source": None, "po_box": False, "phone": None})


@router.post("/api/m/collector/mail-preview")
def collector_mail_preview(payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    _require_enabled()
    if not _check_rate_limit(f"m-collector-preview:{device_id}", config.MAIL_CHECKS_PER_HOUR):
        raise HTTPException(429, "Too many tries. Try again later.")
    text, sender, recipient = _collector_letter(payload)
    return ok({"letter_text": text, "pages": mail_letter.page_count(text), "max_pages": config.MAIL_MAX_PAGES,
               "blanks": mail_letter.blanks_left(text), "unprintable": _unprintable(text, sender, recipient)})


@router.post("/api/m/collector/mail-orders")
def create_collector_order(payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    """The person approved this exact text and both addresses. Payment comes first; nothing reaches Lob before it."""
    _require_enabled()
    kind = payload.get("kind")
    if kind not in config.NO_BILL_MAIL_KINDS:
        raise HTTPException(400, "kind must be collector or credit_bureau")
    if payload.get("consent_version") != config.MAIL_CONSENT_VERSION:
        raise HTTPException(400, "Update the app to mail a letter.")
    if mail_orders.mailed_today(device_id) >= config.MAIL_LETTERS_PER_DAY:
        raise HTTPException(429, f"You can mail up to {config.MAIL_LETTERS_PER_DAY} letters a day. Try again tomorrow.")
    if not _check_rate_limit(f"m-mail-order:{device_id}", config.MAIL_CHECKS_PER_HOUR):
        raise HTTPException(429, "Too many tries. Try again later.")
    text, sender, recipient = _collector_letter(payload)
    if text != payload["letter_text"].strip():
        raise HTTPException(409, "The letter changed. Review it again before you pay.")
    if mail_letter.blanks_left(text):
        raise HTTPException(400, "Fill in the blanks in your letter first.")
    if kind == "credit_bureau" and not _is_bureau(recipient):
        raise HTTPException(400, "A credit report dispute goes to a credit bureau's dispute address.")
    if characters := _unprintable(text, sender, recipient):
        raise HTTPException(400, f"We can't print these characters: {' '.join(characters[:10])}. Use English letters instead.")
    if mail_letter.page_count(text) > config.MAIL_MAX_PAGES:
        raise HTTPException(400, f"Letters can be at most {config.MAIL_MAX_PAGES} pages.")
    replaces = payload.get("replaces")
    if replaces and _own_order(str(replaces), device_id)["kind"] != kind:
        raise HTTPException(400, "That letter is of another kind.")
    with get_db() as db:  # a second try replaces an unpaid first one
        db.execute("UPDATE mail_orders SET status = 'expired' WHERE device_id = ? AND kind = ? AND status = 'awaiting_payment'",
                   (device_id, kind))
    disputed = payload.get("disputed")
    disputed = float(disputed) if isinstance(disputed, (int, float)) and not isinstance(disputed, bool) else None
    try:
        created = mail_orders.create(device_id, None, kind, text, sender, recipient, disputed, topic=mail_letters.topic_for(payload),
                                     replaces=str(replaces) if replaces else None)
    except mail_orders.payment.CheckoutFailed as exc:
        raise HTTPException(502, "We couldn't open the payment page. You haven't been charged.") from exc
    log_audit(action="mail_order_created", resource_type="mail_order", resource_id=created["order_id"], metadata={"kind": kind})
    return ok(created)


def _own_order(order_id: str, device_id: str) -> dict:
    """Letters with no bill belong to the phone that ordered them, and to the others signed in to the same account, as bills do."""
    order = mail_orders.get_order(order_id)
    if order and (order.get("appeal_id") or order["kind"] in config.NO_BILL_MAIL_KINDS) and order["device_id"] in device_appeals.same_person(device_id):
        return order
    if not order or not order["bill_id"]:
        raise HTTPException(404, "Letter not found")
    mobile_auth.require_device_bill_access(device_id, order["bill_id"])
    return order


@router.get("/api/m/mail-orders/{order_id}")
def order_status(order_id: str, background: BackgroundTasks, device_id: str = Depends(mobile_auth.device_from_request)):
    """The app asks here after payment. Stripe is checked directly, in case its webhook is late."""
    order = _own_order(order_id, device_id)
    # Each check is a call to Stripe; capped so a loop of requests can't use up the account's Stripe rate limit.
    ready = None
    if _check_rate_limit(f"m-order-stripe:{order_id}", config.MAIL_STATUS_CHECKS_PER_ORDER) and \
            _check_rate_limit(f"m-order-stripe-device:{device_id}", config.MAIL_STATUS_CHECKS_PER_DEVICE):
        ready = mail_tracking.check_payment(order)
    if ready:
        background.add_task(mail_orders.submit, ready)
    return ok(mail_letters.view(_own_order(order_id, device_id)))


@router.post("/api/m/mail-orders/{order_id}/cancel")
def cancel_order(order_id: str, device_id: str = Depends(mobile_auth.device_from_request)):
    order = _own_order(order_id, device_id)
    try:
        stopped = mail_orders.cancel(order)
    except lob_client.LobUnavailable:
        stopped = True  # the request is kept and tried again every few minutes; the order says cancel_pending until then
    if not stopped:
        raise HTTPException(409, "This letter is already being mailed and can't be stopped.")
    log_audit(action="mail_order_canceled", resource_type="mail_order", resource_id=order_id, bill_id=order["bill_id"])
    return ok(mail_letters.view(_own_order(order_id, device_id)))


@router.get("/api/m/letters")
def letters(device_id: str = Depends(mobile_auth.device_from_request)):
    """Every letter we mailed for this person, newest first."""
    return ok({"letters": mail_letters.for_device(device_id)})


@router.get("/api/m/mail-orders/{order_id}/letter")
def letter_to_send_again(order_id: str, device_id: str = Depends(mobile_auth.device_from_request)):
    return ok(mail_letters.text_to_send_again(_own_order(order_id, device_id)))


@router.post("/api/m/mail-orders/{order_id}/answer")
def record_answer(order_id: str, payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    """What the collector, credit bureau or hospital said to this letter. The next step and its date come back with it."""
    order = _own_order(order_id, device_id)
    mail_letters.record_answer(order, payload, device_id)
    log_audit(action="mail_letter_answer", resource_type="mail_order", resource_id=order_id, bill_id=order["bill_id"], metadata={"answer": payload["answer"]})
    return ok(mail_letters.view(_own_order(order_id, device_id)))


@router.post("/api/lob/webhook")
async def lob_webhook(request: Request):
    payload = await request.body()
    if not config.LOB_WEBHOOK_SECRET:
        raise HTTPException(503, "Webhook secret not configured")
    if not lob_client.webhook_is_authentic(payload, request.headers.get("lob-signature", ""), request.headers.get("lob-signature-timestamp", "")):
        raise HTTPException(400, "Invalid webhook signature")
    try:
        event = json.loads(payload)
    except json.JSONDecodeError as exc:
        raise HTTPException(400, "Invalid JSON") from exc
    await run_in_threadpool(mail_tracking.handle_webhook, event)  # may refund, which calls Stripe
    return {"status": "ok", "data": {}}


@router.get("/mail/return")
def back_to_app(result: str = ""):
    """Stripe only returns to a web address, so this hands over to the app. The app trusts the order's status, not this link."""
    return RedirectResponse(f"billkarma://mail-return?result={'paid' if result == 'paid' else 'canceled'}", status_code=302)
