"""B17.1: BillKarma calls a billing office, gets through the phone menu, waits on hold and rings the patient when a person
picks up. It never speaks for the patient, and nothing is transcribed or kept after a person answers.

An address call (purpose "address") is the same call with one difference: when a person answers, the assistant says it is
automated and that the call is transcribed, asks one question (the mailing address for written billing disputes), reads
the answer back and hangs up once it's confirmed. The address goes into billing_directory, so the next patient of that
hospital gets it without a call. Anything else the office needs (verifying the patient, say) is handed to the patient,
who is rung into the call. Only the confirmed address is kept, never the transcript."""

from __future__ import annotations

import hashlib
import json
import logging
import re
from datetime import datetime, timedelta, timezone
from xml.sax.saxutils import escape
from zoneinfo import ZoneInfo

import billing_directory
import config
import fax_client
import mobile_purchases
import report
import twilio_client
from analyzer import find_hospital_match
from db import get_db

log = logging.getLogger(__name__)

ACTIVE_STATUSES = ("queued", "dialing", "menu", "holding", "human", "asking", "confirming", "connecting", "connected")
STATE_TIMEZONES = {
    **dict.fromkeys(("CA", "WA", "OR", "NV"), "America/Los_Angeles"), "AZ": "America/Phoenix", "ID": "America/Boise",
    **dict.fromkeys(("UT", "CO", "NM", "MT", "WY"), "America/Denver"),
    **dict.fromkeys(("TX", "IL", "WI", "MN", "MO", "TN", "AL", "LA", "AR", "IA", "KS", "MS", "NE", "ND", "SD", "OK"), "America/Chicago"),
    **dict.fromkeys(("NY", "FL", "PA", "OH", "GA", "NC", "MA", "NJ", "VA", "MD", "DC", "DE", "CT", "RI", "NH", "VT", "ME", "WV", "SC", "KY"),
                    "America/New_York"),
    "MI": "America/Detroit", "IN": "America/Indiana/Indianapolis", "AK": "America/Anchorage", "HI": "Pacific/Honolulu", "PR": "America/Puerto_Rico"}
DEFAULT_TIMEZONE = "America/Los_Angeles"


def _marks() -> str:
    return ", ".join("?" for _ in ACTIVE_STATUSES)


class HoldCallError(Exception):
    """A request we refuse, with the HTTP status the route should answer."""

    def __init__(self, status: int, message: str):
        super().__init__(message)
        self.status, self.message = status, message


def to_e164(number: str) -> str:
    """A normal US or Canadian number, or "". Premium and overseas numbers are refused: someone could own one and profit from our calls."""
    return fax_client.to_e164(number) or ""


def phone_hash(number: str) -> str:
    return hashlib.sha256(f"{config.SECRET_KEY}:{to_e164(number)}".encode()).hexdigest()


def log_status(call_id: int, status: str, detail: str = "") -> None:
    with get_db() as db:
        db.execute("UPDATE hold_calls SET status = ? WHERE id = ?", (status, call_id))
        db.execute("INSERT INTO hold_call_events (call_id, status, detail) VALUES (?, ?, ?)", (call_id, status, detail))
    log.info("hold call %s: %s %s", call_id, status, detail)


# ── Rules before a call is placed ──────────────────────────────────────────────

def hospital_timezone(bill_id: int) -> str:
    with get_db() as db:
        row = db.execute("SELECT h.state FROM bills b JOIN hospitals h ON lower(h.name) = lower(b.provider_name) "
                         "WHERE b.id = ? LIMIT 1", (bill_id,)).fetchone()
    return STATE_TIMEZONES.get(row["state"], DEFAULT_TIMEZONE) if row else DEFAULT_TIMEZONE


def next_opening(now: datetime, tz_name: str) -> datetime:
    """Now if the billing office is open (weekdays, HOLD_CALL_OPEN to HOLD_CALL_CLOSE local time), else the next opening. UTC."""
    local = now.astimezone(ZoneInfo(tz_name))
    open_at = local.replace(hour=config.HOLD_CALL_OPEN[0], minute=config.HOLD_CALL_OPEN[1], second=0, microsecond=0)
    close_at = local.replace(hour=config.HOLD_CALL_CLOSE[0], minute=config.HOLD_CALL_CLOSE[1], second=0, microsecond=0)
    if local.weekday() < 5 and open_at <= local < close_at:
        return now
    day = local if (local.weekday() < 5 and local < open_at) else local + timedelta(days=1)
    day = day.replace(hour=config.HOLD_CALL_OPEN[0], minute=config.HOLD_CALL_OPEN[1], second=0, microsecond=0)
    while day.weekday() >= 5:
        day += timedelta(days=1)
    return day.astimezone(timezone.utc)


def connected_calls(bill_id: int) -> int:
    """Calls that used up an allowance: only one that connected the patient to a person counts."""
    with get_db() as db:
        return db.execute("SELECT COUNT(*) FROM hold_calls WHERE bill_id = ? AND status = 'connected'", (bill_id,)).fetchone()[0]


def credits_available(device_id: str) -> int:
    with get_db() as db:
        return db.execute("SELECT COUNT(*) FROM hold_call_credits WHERE device_id = ? AND used = 0", (device_id,)).fetchone()[0]


def entitlement(device_id: str, bill_id: int) -> str | None:
    """Which allowance a call would use: the one included with the unlock, a Plus allowance, or a purchased call."""
    if not report.is_paid(bill_id) and not mobile_purchases.plus_is_active(device_id):
        return None
    used = connected_calls(bill_id)
    if used == 0:
        return "included"
    if mobile_purchases.plus_is_active(device_id) and used < config.PLUS_HOLD_CALLS_PER_BILL:
        return "plus"
    return "purchased" if credits_available(device_id) else None


def phone_is_verified(device_id: str, number: str) -> bool:
    oldest = (datetime.now(timezone.utc) - timedelta(days=config.PHONE_VERIFY_VALID_DAYS)).strftime("%Y-%m-%d %H:%M:%S")
    with get_db() as db:
        return db.execute("SELECT 1 FROM phone_verifications WHERE device_id = ? AND phone_hash = ? AND verified_at >= ?",
                          (device_id, phone_hash(number), oldest)).fetchone() is not None


def todays_estimated_spend_cents() -> int:
    with get_db() as db:
        return db.execute("SELECT COALESCE(SUM(MAX(cost_cents, ?)), 0) FROM hold_calls WHERE date(COALESCE(started_at, created_at)) = date('now') "
                          "AND NOT (status = 'failed' AND started_at IS NULL)", (config.HOLD_CALL_COST_ESTIMATE_CENTS,)).fetchone()[0]


def address_call_refusal(device_id: str, bill_id: int) -> tuple[int, str] | None:
    """Why an address call can't be placed for this bill, or None when it can. It needs a paid report or Plus (the call
    costs us money), and it isn't placed when the office already confirmed its address or this bill already found it."""
    if not (config.ADDRESS_CALLS_ENABLED and config.HOLD_CALLS_ENABLED and twilio_client.configured()):
        return 503, "Asking by phone isn't available yet."
    if not report.is_paid(bill_id) and not mobile_purchases.plus_is_active(device_id):
        return 402, "We can call for the address once your report is unlocked."
    if billing_directory.has_recent_call_confirmation(billing_directory.facility_for_bill(bill_id)):
        return 409, "The billing office already confirmed its address with us. It's filled in for you."
    if not known_billing_number(bill_id):
        return 409, "We don't have a billing number for this hospital to call."
    with get_db() as db:
        if db.execute("SELECT 1 FROM hold_calls WHERE bill_id = ? AND purpose = 'address' AND status = 'found'", (bill_id,)).fetchone():
            return 409, "We already found this address for you."
        if db.execute("SELECT COUNT(*) FROM hold_calls WHERE bill_id = ? AND purpose = 'address'", (bill_id,)).fetchone()[0] \
                >= config.ADDRESS_CALLS_PER_BILL:
            return 429, "We've already called about this bill. Call the billing office yourself, or enter the address from your bill."
        if db.execute("SELECT COUNT(*) FROM hold_calls WHERE device_id = ? AND purpose = 'address' AND created_at >= datetime('now', '-1 day')",
                      (device_id,)).fetchone()[0] >= config.ADDRESS_CALLS_PER_DEVICE_PER_DAY:
            return 429, "You've asked for several calls today. Try again tomorrow."
    return None


def known_billing_number(bill_id: int) -> str | None:
    """The only number an address call dials: the billing number printed on the bill, or the hospital's number in our
    directory. Never a number the app sends, so nobody can point our assistant (or the address it learns) elsewhere."""
    import bill_contact
    with get_db() as db:
        bill = db.execute("SELECT * FROM bills WHERE id = ?", (bill_id,)).fetchone()
    return to_e164(bill_contact.contact_for(dict(bill)).get("phone") or "") if bill else None


def address_call_offer(device_id: str, bill_id: int) -> dict | None:
    """For the mail flow: whether to offer "We'll call and ask". None when the feature is off."""
    if not (config.ADDRESS_CALLS_ENABLED and config.HOLD_CALLS_ENABLED and twilio_client.configured()):
        return None
    refusal = address_call_refusal(device_id, bill_id)
    now = datetime.now(timezone.utc)
    opening = next_opening(now, hospital_timezone(bill_id))
    return {"available": refusal is None, "reason": refusal[1] if refusal else None,
            "open_now": opening <= now, "next_opening": opening.isoformat()}


def request_call(device_id: str, bill_id: int, hospital_number: str, user_number: str, now: datetime | None = None,
                 purpose: str = "hold") -> dict:
    """Check everything, then queue the call (dialing now if the office is open). Raises HoldCallError with the reason."""
    now = now or datetime.now(timezone.utc)
    if purpose not in ("hold", "address"):
        raise HoldCallError(400, "Unknown call")
    if not config.HOLD_CALLS_ENABLED or not twilio_client.configured():
        raise HoldCallError(503, "Waiting on hold isn't available yet.")
    if purpose == "address" and (refusal := address_call_refusal(device_id, bill_id)):
        raise HoldCallError(*refusal)
    hospital = known_billing_number(bill_id) if purpose == "address" else to_e164(hospital_number)
    user = to_e164(user_number)
    if not hospital or not user:
        raise HoldCallError(400, "Enter 10-digit US phone numbers.")
    if not phone_is_verified(device_id, user):
        raise HoldCallError(403, "Verify your phone number first.")
    # An address call spends no allowance unless it ends up connecting the patient, which then counts as their hold call
    # (checked again at the hand-off: with no allowance left, the patient isn't rung in).
    allowance = "address" if purpose == "address" else entitlement(device_id, bill_id)
    if not allowance:
        raise HoldCallError(402, "A hold call comes with your unlocked report. Unlock it or buy a call.")
    with get_db() as db:
        if db.execute(f"SELECT 1 FROM hold_calls WHERE device_id = ? AND status IN ({_marks()}) AND ended_at IS NULL",
                      (device_id, *ACTIVE_STATUSES)).fetchone():
            raise HoldCallError(409, "You already have a call in progress.")
    if todays_estimated_spend_cents() + config.HOLD_CALL_COST_ESTIMATE_CENTS > config.HOLD_CALL_DAILY_BUDGET_CENTS:
        raise HoldCallError(503, "We're at our call limit for today. Please try again tomorrow.")
    opening = next_opening(now, hospital_timezone(bill_id))
    with get_db() as db:
        bill = db.execute("SELECT provider_name, zip_code FROM bills WHERE id = ?", (bill_id,)).fetchone()
        match = find_hospital_match(bill["provider_name"] or "", bill["zip_code"]) if bill else None
        call_id = db.execute("INSERT INTO hold_calls (bill_id, device_id, hospital_number, user_number, status, scheduled_for, facility_id, "
                             "purpose, allowance) VALUES (?, ?, ?, ?, 'queued', ?, ?, ?, ?)",
                             (bill_id, device_id, hospital, user, opening.strftime("%Y-%m-%d %H:%M:%S"),
                              match["facility_id"] if match else None, purpose, allowance)).lastrowid
    if allowance == "purchased":
        _spend_credit(device_id)
    if opening <= now:
        dial(call_id)
    return {"call_id": call_id, "status": "dialing" if opening <= now else "queued", "starts_at": opening.isoformat(), "allowance": allowance,
            "purpose": purpose}


def _spend_credit(device_id: str) -> None:
    with get_db() as db:
        db.execute("UPDATE hold_call_credits SET used = 1 WHERE transaction_id = (SELECT transaction_id FROM hold_call_credits "
                   "WHERE device_id = ? AND used = 0 LIMIT 1)", (device_id,))


def refund_credit(device_id: str) -> None:
    """A missed or failed call gives a purchased credit back."""
    with get_db() as db:
        db.execute("UPDATE hold_call_credits SET used = 0 WHERE transaction_id = (SELECT transaction_id FROM hold_call_credits "
                   "WHERE device_id = ? AND used = 1 ORDER BY created_at DESC LIMIT 1)", (device_id,))


# ── The call ───────────────────────────────────────────────────────────────────

def webhook_url(call_id: int, kind: str) -> str:
    return f"{config.APP_URL.rstrip('/')}/api/hold/{kind}/{call_id}"


def dial(call_id: int) -> None:
    with get_db() as db:
        call = dict(db.execute("SELECT * FROM hold_calls WHERE id = ?", (call_id,)).fetchone())
    try:
        sid = twilio_client.create_call(call["hospital_number"], webhook_url(call_id, "twiml"), webhook_url(call_id, "status"),
                                        time_limit_seconds=config.HOLD_CALL_MAX_MINUTES * 60)
    except twilio_client.TwilioError:
        return finish(call_id, "failed", "dial_error")
    with get_db() as db:
        db.execute("UPDATE hold_calls SET hospital_call_sid = ?, started_at = CURRENT_TIMESTAMP WHERE id = ?", (sid, call_id))
    log_status(call_id, "dialing")


def dial_due(now: datetime | None = None) -> int:
    """Place the calls that were asked for while the billing office was closed. Runs every minute."""
    if not config.HOLD_CALLS_ENABLED or not twilio_client.configured():
        return 0
    now = now or datetime.now(timezone.utc)
    stamp = now.strftime("%Y-%m-%d %H:%M:%S")
    with get_db() as db:
        # A call for an open office is dialed by its own request, so anything a minute old and still queued is ours.
        due = [dict(row) for row in db.execute(
            "SELECT id, bill_id FROM hold_calls WHERE status = 'queued' AND hospital_call_sid IS NULL AND ended_at IS NULL "
            "AND scheduled_for <= ? AND created_at <= datetime(?, '-1 minute') ORDER BY scheduled_for", (stamp, stamp)).fetchall()]
    placed = 0
    for call in due:
        if todays_estimated_spend_cents() + config.HOLD_CALL_COST_ESTIMATE_CENTS > config.HOLD_CALL_DAILY_BUDGET_CENTS:
            break
        opening = next_opening(now, hospital_timezone(call["bill_id"]))
        with get_db() as db:
            if opening > now:  # we were down when the office opened: wait for the next opening
                db.execute("UPDATE hold_calls SET scheduled_for = ? WHERE id = ? AND status = 'queued'",
                           (opening.strftime("%Y-%m-%d %H:%M:%S"), call["id"]))
                continue
            claimed = db.execute("UPDATE hold_calls SET status = 'dialing' WHERE id = ? AND status = 'queued'", (call["id"],)).rowcount
        if claimed:
            dial(call["id"])
            placed += 1
    return placed


def listen_twiml(call_id: int) -> str:
    """What the hospital's line does when it connects: listen for speech (transcription events, no audio is kept)."""
    return ('<?xml version="1.0" encoding="UTF-8"?><Response><Start>'
            f'<Transcription statusCallbackUrl="{escape(webhook_url(call_id, "transcript"))}" track="inbound_track" partialResults="false"/>'
            '</Start><Pause length="3600"/></Response>')


def handle_utterance(call_id: int, text: str, classify_menu, classify_person) -> None:
    """One finished sentence from the hospital's line. Menus get a digit, hold audio is ignored, a person starts the connect.
    classify_menu(text) returns a digit or "WAIT"; classify_person(text) returns True for a live person starting a conversation."""
    with get_db() as db:
        call = db.execute("SELECT * FROM hold_calls WHERE id = ?", (call_id,)).fetchone()
    if not call or call["status"] not in ("dialing", "menu", "holding"):
        return  # after a person answers, nothing is read or stored
    digit = _known_digit(call) if _sounds_like_menu(text) else None
    digit = digit or classify_menu(text)
    if digit and digit != "WAIT" and re.fullmatch(r"[0-9*#]", digit) and call["status"] in ("dialing", "menu"):
        path = ((call["menu_path"] + ",") if call["menu_path"] else "") + digit
        with get_db() as db:
            db.execute("UPDATE hold_calls SET menu_path = ? WHERE id = ?", (path, call_id))
        log_status(call_id, "menu", f"pressed {digit}")
        twilio_client.update_call(call["hospital_call_sid"], f'<Response><Play digits="w{digit}"/><Redirect>{escape(webhook_url(call_id, "twiml"))}</Redirect></Response>')
        return
    if call["status"] != "holding":
        log_status(call_id, "holding")
    if classify_person(text):
        connect_user(call_id)


def _sounds_like_menu(text: str) -> bool:
    return "press" in text.lower()


def _known_digit(call) -> str | None:
    """The digit that reached a person at this hospital last time, for this step of the menu. Saves a guess and a model call."""
    if not call["facility_id"]:
        return None
    with get_db() as db:
        row = db.execute("SELECT menu_path FROM hospital_menu_paths WHERE facility_id = ?", (call["facility_id"],)).fetchone()
    if not row:
        return None
    learned = row["menu_path"].split(",")
    step = len(call["menu_path"].split(",")) if call["menu_path"] else 0
    return learned[step] if step < len(learned) else None


def connect_user(call_id: int) -> None:
    """A person answered: say the fixed disclosure, stop listening for good, and ring the patient into a conference.
    For an address call, ask the one question instead."""
    log_status(call_id, "human")
    with get_db() as db:
        db.execute("UPDATE hold_calls SET human_at = CURRENT_TIMESTAMP, hold_seconds = CAST((julianday('now') - julianday(started_at)) * 86400 AS INTEGER) "
                   "WHERE id = ?", (call_id,))
        call = dict(db.execute("SELECT * FROM hold_calls WHERE id = ?", (call_id,)).fetchone())
    if call["purpose"] == "address":
        log_status(call_id, "asking")
        twilio_client.update_call(call["hospital_call_sid"], "<Response><Stop><Transcription/></Stop>"
                                                           + _gather(call_id, "answer", config.ADDRESS_CALL_ASK)[len("<Response>"):])
        return
    _ring_patient(call, config.HOLD_DISCLOSURE)


def _conference(call_id: int, say: str) -> str:
    return f'<Response><Say>{escape(say)}</Say><Dial><Conference endConferenceOnExit="true">bk-hold-{call_id}</Conference></Dial></Response>'


def _ring_patient(call: dict, say: str) -> str:
    """Put the office into the conference (saying `say` first) and ring the patient in. Returns that TwiML too, for webhooks
    that answer with it rather than redirecting the live call."""
    call_id = call["id"]
    if call.get("purpose") == "address" and call.get("allowance") == "address":
        # Ringing the patient in makes this their hold call, so it needs an allowance now.
        allowance = entitlement(call["device_id"], call["bill_id"])
        if not allowance:
            finish(call_id, "failed", "needs_patient")
            return f"<Response><Say>{escape(config.ADDRESS_CALL_NO_HANDOFF)}</Say><Hangup/></Response>"
        if allowance == "purchased":
            _spend_credit(call["device_id"])
        with get_db() as db:
            db.execute("UPDATE hold_calls SET allowance = ? WHERE id = ?", (allowance, call_id))
        call = {**call, "allowance": allowance}
    twiml = _conference(call_id, say)
    if call["status"] not in ("asking", "confirming"):
        twilio_client.update_call(call["hospital_call_sid"], twiml.replace("<Response>", "<Response><Stop><Transcription/></Stop>", 1))
    log_status(call_id, "connecting")
    try:
        sid = twilio_client.create_call(call["user_number"], webhook_url(call_id, "user-twiml"), webhook_url(call_id, "user-status"),
                                        timeout_seconds=config.HOLD_CALL_USER_RING_SECONDS, events="answered completed")
    except twilio_client.TwilioError:
        user_missed(call_id)
        return f"<Response><Say>{escape(config.HOLD_USER_MISSED_MESSAGE)}</Say><Hangup/></Response>"
    with get_db() as db:
        db.execute("UPDATE hold_calls SET user_call_sid = ? WHERE id = ?", (sid, call_id))
    return twiml


# ── Address calls: one question, read back, then thanks or the patient ─────────

def _gather(call_id: int, step: str, say: str) -> str:
    """Say something, then listen for one spoken answer. Twilio posts what it heard (or nothing) to our step webhook."""
    action = escape(webhook_url(call_id, step))
    return (f'<Response><Gather input="speech" action="{action}" method="POST" speechTimeout="auto" timeout="8" '
            f'actionOnEmptyResult="true" language="en-US"><Say>{escape(say)}</Say></Gather></Response>')


def _spoken(address: dict) -> str:
    unit = f", {address['line2']}" if address.get("line2") else ""
    zip_digits = " ".join(address["zip"][:5])
    return f"{address['line1']}{unit}, {address['city']}, {address['state']}, {zip_digits}"


def _address_call(call_id: int, status: str):
    with get_db() as db:
        row = db.execute("SELECT * FROM hold_calls WHERE id = ? AND purpose = 'address'", (call_id,)).fetchone()
    return dict(row) if row and row["status"] == status else None


def _ask_again_or_hand_off(call: dict) -> str:
    asks = call["asks"] + 1
    with get_db() as db:
        db.execute("UPDATE hold_calls SET asks = ?, found_address = NULL WHERE id = ?", (asks, call["id"]))
    if asks < config.ADDRESS_CALL_MAX_ASKS:
        log_status(call["id"], "asking", "asked again")
        return _gather(call["id"], "answer", config.ADDRESS_CALL_ASK_AGAIN)
    return _ring_patient(call, config.ADDRESS_CALL_HANDOFF)


def handle_answer(call_id: int, speech: str, extract_address) -> str:
    """What the office said to our question. extract_address(text) returns address fields, "PATIENT" when they need the
    patient (to verify them, say), or None. The text itself is never stored."""
    call = _address_call(call_id, "asking")
    if not call:
        return "<Response/>"
    found = extract_address(speech) if speech.strip() else None
    if found == "PATIENT":
        return _ring_patient(call, config.ADDRESS_CALL_HANDOFF)
    address = billing_directory._clean(found) if isinstance(found, dict) else None
    if not address:
        return _ask_again_or_hand_off(call)
    with get_db() as db:
        db.execute("UPDATE hold_calls SET found_address = ? WHERE id = ?", (json.dumps(address), call_id))
    log_status(call_id, "confirming")
    return _gather(call_id, "confirm", f"Thank you. Let me read that back: {_spoken(address)}. Is that right?")


def handle_confirm(call_id: int, speech: str, is_yes) -> str:
    """Their answer to the read-back. Yes: thank them, hang up and keep the address. Otherwise ask once more, then hand off."""
    call = _address_call(call_id, "confirming")
    if not call:
        return "<Response/>"
    if is_yes(speech) is not True:
        with get_db() as db:
            db.execute("UPDATE hold_calls SET status = 'asking' WHERE id = ?", (call_id,))
        call["status"] = "asking"
        return _ask_again_or_hand_off(call)
    address = json.loads(call["found_address"])
    billing_directory.record(call["facility_id"], address, "call", f"call:{call_id}", call["bill_id"], call["device_id"])
    finish(call_id, "found", "address_found")
    return f"<Response><Say>{escape(config.ADDRESS_CALL_THANKS)}</Say><Hangup/></Response>"


def user_twiml(call_id: int) -> str:
    return ('<?xml version="1.0" encoding="UTF-8"?><Response><Say>Your billing office is on the line.</Say>'
            f'<Dial><Conference>bk-hold-{call_id}</Conference></Dial></Response>')


def user_answered(call_id: int) -> None:
    log_status(call_id, "connected")


def user_missed(call_id: int) -> None:
    """The patient didn't pick up in time: tell the person at the hospital, hang up, and keep the allowance."""
    with get_db() as db:
        call = dict(db.execute("SELECT * FROM hold_calls WHERE id = ?", (call_id,)).fetchone())
    try:
        twilio_client.update_call(call["hospital_call_sid"], f"<Response><Say>{escape(config.HOLD_USER_MISSED_MESSAGE)}</Say><Hangup/></Response>")
    except twilio_client.TwilioError:
        log.error("Could not play the missed-call message for hold call %s", call_id)
    finish(call_id, "missed", "user_no_answer")


def finish(call_id: int, status: str, reason: str) -> None:
    """End a call. Only a call that connected counts against an allowance; the numbers are then replaced by hashes."""
    with get_db() as db:
        call = dict(db.execute("SELECT * FROM hold_calls WHERE id = ?", (call_id,)).fetchone())
        db.execute("UPDATE hold_calls SET ended_at = CURRENT_TIMESTAMP, end_reason = ?, cost_cents = ? WHERE id = ?",
                   (reason, config.HOLD_CALL_COST_ESTIMATE_CENTS, call_id))
    log_status(call_id, status, reason)
    if status not in ("connected", "found") and call.get("allowance") == "purchased":
        refund_credit(call["device_id"])
    _save_learning(call)
    with get_db() as db:
        db.execute("UPDATE hold_calls SET user_number = ?, hospital_number = ? WHERE id = ?",
                   (phone_hash(call["user_number"]), phone_hash(call["hospital_number"]), call_id))


def _save_learning(call: dict) -> None:
    """A menu path that reached a person is kept for that hospital and tried first next time."""
    if not call["menu_path"] or not call.get("facility_id"):
        return
    with get_db() as db:
        if db.execute("SELECT status FROM hold_calls WHERE id = ?", (call["id"],)).fetchone()["status"] in ("connected", "missed", "found"):
            db.execute("INSERT OR REPLACE INTO hospital_menu_paths (facility_id, menu_path) VALUES (?, ?)", (call["facility_id"], call["menu_path"]))


def call_ended(call_id: int, call_status: str) -> None:
    """Twilio says the hospital's line ended. Before a person answered, that is a failure (or the hold limit)."""
    with get_db() as db:
        row = db.execute("SELECT status FROM hold_calls WHERE id = ?", (call_id,)).fetchone()
    if row and row["status"] == "connected":
        # The call happened: it keeps counting as the allowance it used, and the daily reaper must not fail it.
        with get_db() as db:
            ended = db.execute("SELECT ended_at FROM hold_calls WHERE id = ?", (call_id,)).fetchone()["ended_at"]
        if not ended:
            finish(call_id, "connected", "completed")
        return
    if not row or row["status"] in ("missed", "failed", "ended", "found"):
        return
    if row["status"] in ("dialing", "menu", "holding", "asking", "confirming"):
        finish(call_id, "failed", "hold_timeout" if call_status == "completed" else call_status)
    else:
        finish(call_id, "ended", "hospital_hung_up")


def cancel(call_id: int, device_id: str) -> bool:
    with get_db() as db:
        call = db.execute("SELECT * FROM hold_calls WHERE id = ? AND device_id = ?", (call_id, device_id)).fetchone()
    if not call or call["status"] not in ("queued", "dialing", "menu", "holding", "asking", "confirming"):
        return False
    if call["hospital_call_sid"]:
        try:
            twilio_client.hang_up(call["hospital_call_sid"])
        except twilio_client.TwilioError:
            log.error("Could not hang up hold call %s", call_id)
    finish(call_id, "ended", "cancelled")
    return True


def typical_hold(facility_id: str) -> dict | None:
    """Typical hold time at a hospital, once enough calls (from people who allowed data use) back it up."""
    with get_db() as db:
        rows = db.execute("SELECT hold_seconds FROM hold_calls c JOIN mobile_devices d ON d.device_id = c.device_id "
                          "WHERE c.facility_id = ? AND c.hold_seconds IS NOT NULL AND d.data_improvement = 1", (facility_id,)).fetchall()
    if len(rows) < config.OUTCOME_MIN_SAMPLE:
        return None
    seconds = sorted(r["hold_seconds"] for r in rows)
    return {"median_minutes": round(seconds[len(seconds) // 2] / 60), "calls": len(seconds)}


def reap_stale_calls() -> int:
    """A call that never reported an end (a dropped webhook) is failed and its numbers hashed once it outlives the hold limit."""
    limit = f"-{config.HOLD_CALL_MAX_MINUTES + 10} minutes"
    with get_db() as db:
        stale = [row["id"] for row in db.execute(
            f"SELECT id FROM hold_calls WHERE status IN ({_marks()}) AND ended_at IS NULL "
            "AND COALESCE(started_at, scheduled_for, created_at) < datetime('now', ?)",  # one queued for Monday isn't stale on Sunday
            (*ACTIVE_STATUSES, limit)).fetchall()]
    for call_id in stale:
        finish(call_id, "failed", "stale")
    return len(stale)
