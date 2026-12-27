"""Insurance denial appeals from the app's Appeals tab: saving a case, what the person sees, and deleting it."""

from __future__ import annotations

import json
import logging
import os
from datetime import date, datetime, timedelta, timezone

import appeal_outcome_rules as outcome_rules
import appeal_outcomes as outcomes
import appeal_rules as rules
import config
import insurer_policies
import insurer_stats
from db import get_db

log = logging.getLogger(__name__)

ROLES = ("denial", "doctor_letter", "records", "plan_page", "coverage_policy", "requested", "other")
MAX_HELPERS = 3
INVITE_DAYS = 7
INVITE_ALPHABET = "ABCDEFGHJKMNPQRSTUVWXYZ23456789"  # no 0/O or 1/I/L to misread
DECISIONS = {
    "paid": "They're paying it",
    "partial": "They're paying part of it",
    "no": "They said no again",
    "more_info": "They asked for more information",
}
CHANNELS = {"mail": "By certified mail", "fax": "By fax", "portal": "On their website", "mail_self": "By mail", "email": "By email",
            "phone": "By phone"}
MAIL_STATUS = {"awaiting_payment": "Waiting for payment", "paid": "Paid. Sending it to the printer", "submitting": "Sending it to the printer",
               "printing": "Printing", "in_transit": "On its way by USPS Certified Mail", "delivered": "Delivered",
               "faxing": "Sending the fax"}
EDITABLE = {
    "insurer_name": 120, "insurer_state": 2, "plan_type": None, "timing": None, "provider_name": 120, "service_description": 160,
    "service_date": None, "letter_date": None, "amount_denied": None, "printed_deadline": None, "appeal_address": 200,
    "appeal_fax": 30, "appeal_phone": 30, "category": None, "own_words": 1200, "member_id_last4": 4, "claim_number_last4": 4,
    "plan_funding": None,
}


def last4(value: str | None) -> str | None:
    text = "".join(str(value or "").split())
    return text[-4:] if text else None


def _today() -> date:
    """The US calendar day, so an evening in California isn't already tomorrow (the server runs on UTC)."""
    return (datetime.now(timezone.utc) - timedelta(hours=config.US_DAY_OFFSET_HOURS)).date()


def _date(value) -> date | None:
    try:
        return date.fromisoformat(str(value)[:10]) if value else None
    except ValueError:
        return None


def printed_deadline(found: dict) -> str | None:
    """The last day the letter itself gives: a printed date, or its number of days counted from the letter's date."""
    start = _date(found.get("letter_date"))
    if found.get("printed_appeal_deadline") or not (start and found.get("printed_appeal_days")):
        return found.get("printed_appeal_deadline")
    return (start + timedelta(days=found["printed_appeal_days"])).isoformat()


def create(device_id: str, found: dict, source: str = "scan", referral_code: str | None = None, from_bill_id: int | None = None) -> int:
    """A new case from what the reader found. Names and full IDs are not stored; `referral_code` is a partner's code."""
    timing = "pre_service" if found.get("is_prior_authorization") and not found.get("service_date") else "post_service"
    category, confidence, basis = rules.classify(found.get("denial_codes") or [], found.get("denial_reason_text") or "",
                                                 found.get("plan_paid"), found.get("amount_denied"))
    printed = printed_deadline(found)
    with get_db() as db:
        cursor = db.execute(
            "INSERT INTO device_appeals (device_id, document_kind, insurer_name, insurer_state, plan_name, plan_type, plan_type_hint, "
            "timing, provider_name, service_description, service_codes_json, service_date, letter_date, amount_billed, amount_denied, "
            "plan_paid, patient_owes, is_prior_authorization, is_final_decision, denial_codes_json, denial_reason_text, category, "
            "category_confidence, category_basis, printed_deadline, appeal_address, appeal_fax, appeal_phone, member_id_last4, "
            "claim_number_last4) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (device_id, found.get("document_kind"), found.get("insurer_name"), found.get("insurer_state"), found.get("plan_name"),
             found.get("plan_type_hint") or "unknown", found.get("plan_type_hint"), timing, found.get("provider_name"),
             found.get("service_description"), json.dumps(found.get("service_codes") or []), found.get("service_date"),
             found.get("letter_date"), found.get("amount_billed"), found.get("amount_denied"), found.get("plan_paid"),
             found.get("patient_owes"), int(bool(found.get("is_prior_authorization"))), int(bool(found.get("is_final_decision"))),
             json.dumps(found.get("denial_codes") or []), found.get("denial_reason_text"), category, confidence, basis, printed,
             found.get("appeal_address"), found.get("appeal_fax"), found.get("appeal_phone"), last4(found.get("member_id")),
             last4(found.get("claim_number"))))
        appeal_id = cursor.lastrowid
        db.execute("UPDATE device_appeals SET source = ?, referral_code = ?, from_bill_id = ? WHERE id = ?",
                   (source, referral_code, from_bill_id, appeal_id))
    add_event(appeal_id, "scanned" if source == "scan" else source)
    return appeal_id


def same_person(device_id: str) -> list[str]:
    """This phone and the others signed in to the same Apple account: an appeal started on one opens on all of them."""
    with get_db() as db:
        rows = db.execute("SELECT d.device_id FROM mobile_devices d JOIN mobile_devices me ON me.account_id = d.account_id "
                          "WHERE me.device_id = ? AND me.account_id IS NOT NULL", (device_id,)).fetchall()
    return list({device_id, *(row["device_id"] for row in rows)})


def get(device_id: str, appeal_id: int) -> dict | None:
    """The case if this device owns it or helps with it. `is_owner` says which."""
    mine = same_person(device_id)
    marks = ",".join("?" * len(mine))
    with get_db() as db:
        row = db.execute(f"SELECT a.*, a.device_id IN ({marks}) AS is_owner FROM device_appeals a WHERE a.id = ? AND (a.device_id IN ({marks}) "
                         f"OR EXISTS (SELECT 1 FROM appeal_helpers h WHERE h.appeal_id = a.id AND h.device_id IN ({marks})))",
                         (*mine, appeal_id, *mine, *mine)).fetchone()
    return dict(row) if row else None


def from_bill(device_id: str, bill_id: int) -> int | None:
    """The appeal this device already started from this bill, so a second tap opens it instead of making another."""
    mine = same_person(device_id)
    with get_db() as db:
        row = db.execute(f"SELECT id FROM device_appeals WHERE device_id IN ({','.join('?' * len(mine))}) AND from_bill_id = ? ORDER BY id LIMIT 1",
                         (*mine, bill_id)).fetchone()
    return row["id"] if row else None


def for_device(device_id: str) -> list[dict]:
    """Cases this device owns, then ones it helps with."""
    mine = same_person(device_id)
    marks = ",".join("?" * len(mine))
    with get_db() as db:
        rows = db.execute(f"SELECT a.*, a.device_id IN ({marks}) AS is_owner FROM device_appeals a WHERE a.device_id IN ({marks}) OR a.id IN "
                          f"(SELECT appeal_id FROM appeal_helpers WHERE device_id IN ({marks})) ORDER BY a.id DESC",
                          (*mine, *mine, *mine)).fetchall()
    return [dict(row) for row in rows]


def owned_by(device_id: str) -> list[dict]:
    with get_db() as db:
        return [dict(row) for row in db.execute("SELECT * FROM device_appeals WHERE device_id = ? ORDER BY id DESC", (device_id,))]


def _code_hash(code: str) -> str:
    import hashlib
    return hashlib.sha256(("appeal-invite:" + code.upper().replace("-", "").strip()).encode()).hexdigest()


def invite(appeal_id: int) -> tuple[str, str]:
    """A new one-time code for a helper, and when it expires. Earlier unused codes for this case stop working."""
    import secrets
    if len(helpers(appeal_id)) >= MAX_HELPERS:
        raise ValueError(f"An appeal can have up to {MAX_HELPERS} helpers.")
    code = "".join(secrets.choice(INVITE_ALPHABET) for _ in range(8))
    expires = (datetime.utcnow() + timedelta(days=INVITE_DAYS)).strftime("%Y-%m-%d %H:%M:%S")
    with get_db() as db:
        db.execute("DELETE FROM appeal_invites WHERE appeal_id = ? OR expires_at <= CURRENT_TIMESTAMP", (appeal_id,))
        db.execute("INSERT INTO appeal_invites (code_hash, appeal_id, expires_at) VALUES (?, ?, ?)", (_code_hash(code), appeal_id, expires))
    return f"{code[:4]}-{code[4:]}", expires


def join(device_id: str, code: str) -> int | None:
    """Use a code: this device becomes a helper. The appeal id, or None for a wrong or expired code."""
    with get_db() as db:
        db.execute("BEGIN IMMEDIATE")
        row = db.execute("SELECT appeal_id FROM appeal_invites WHERE code_hash = ? AND expires_at > CURRENT_TIMESTAMP",
                         (_code_hash(code),)).fetchone()
        if not row:
            return None
        appeal_id = row["appeal_id"]
        owner = db.execute("SELECT device_id FROM device_appeals WHERE id = ?", (appeal_id,)).fetchone()
        count = db.execute("SELECT COUNT(*) FROM appeal_helpers WHERE appeal_id = ?", (appeal_id,)).fetchone()[0]
        if not owner or (owner["device_id"] != device_id and count >= MAX_HELPERS):
            return None
        db.execute("DELETE FROM appeal_invites WHERE code_hash = ?", (_code_hash(code),))  # one use
        if owner["device_id"] != device_id:
            db.execute("INSERT OR IGNORE INTO appeal_helpers (appeal_id, device_id) VALUES (?, ?)", (appeal_id, device_id))
    add_event(appeal_id, "helper_joined")
    return appeal_id


def helpers(appeal_id: int) -> list[dict]:
    with get_db() as db:
        return [dict(row) for row in db.execute("SELECT device_id, created_at FROM appeal_helpers WHERE appeal_id = ? ORDER BY created_at",
                                                (appeal_id,))]


def remove_helper(appeal_id: int, device_id: str) -> None:
    with get_db() as db:
        db.execute("DELETE FROM appeal_helpers WHERE appeal_id = ? AND device_id = ?", (appeal_id, device_id))


def remove_all_helpers(appeal_id: int) -> None:
    with get_db() as db:
        db.execute("DELETE FROM appeal_helpers WHERE appeal_id = ?", (appeal_id,))
        db.execute("DELETE FROM appeal_invites WHERE appeal_id = ?", (appeal_id,))


def update(appeal_id: int, fields: dict) -> None:
    if not fields:
        return
    fields = {**fields, "updated_at": datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")}
    with get_db() as db:
        db.execute(f"UPDATE device_appeals SET {', '.join(f'{key} = ?' for key in fields)} WHERE id = ?", (*fields.values(), appeal_id))


def clean_edits(payload: dict) -> dict:
    """Only fields the person may change, with sane values. Raises ValueError with a message for the person."""
    edits = {}
    for key, limit in EDITABLE.items():
        if key not in payload:
            continue
        value = payload[key]
        if key == "plan_type":
            if value not in rules.PLAN_TYPES:
                raise ValueError("Choose where your insurance comes from.")
        elif key == "plan_funding":  # None when they don't know who pays the claims
            value = value if value in outcome_rules.FUNDING else None
        elif key == "timing":
            if value not in rules.TIMINGS:
                raise ValueError("Tell us whether you already had this care.")
        elif key == "category":
            if value not in rules.CATEGORIES:
                raise ValueError("Choose the reason they gave.")
        elif key in ("service_date", "letter_date", "printed_deadline"):
            if value in (None, ""):
                value = None
            elif not _date(value):
                raise ValueError("Choose a date.")
            elif key != "printed_deadline" and _date(value) > _today():
                raise ValueError("That date is in the future.")
        elif key == "amount_denied":
            try:
                value = round(float(value), 2) if value not in (None, "") else None
            except (TypeError, ValueError):
                raise ValueError("Enter the amount as a number.") from None
            if value is not None and not 0 <= value < 10_000_000:
                raise ValueError("Enter the amount as a number.")
        else:
            value = " ".join(str(value or "").split())[:limit] or None
            if key == "insurer_state" and value:
                value = value.upper()
        edits[key] = value
    if "category" in edits:
        edits["category_chosen_by_person"] = 1
        edits["category_confidence"] = 1.0
    return edits


def add_event(appeal_id: int, kind: str, on: date | None = None, **detail) -> None:
    with get_db() as db:
        db.execute("INSERT INTO appeal_events (appeal_id, kind, occurred_on, detail_json) VALUES (?, ?, ?, ?)",
                   (appeal_id, kind, (on or _today()).isoformat(), json.dumps(detail)))


def events(appeal_id: int) -> list[dict]:
    with get_db() as db:
        return [dict(row) for row in db.execute("SELECT * FROM appeal_events WHERE appeal_id = ? ORDER BY occurred_on, id", (appeal_id,))]


def files(appeal_id: int) -> list[dict]:
    with get_db() as db:
        return [dict(row) for row in db.execute("SELECT id, role, mime_type, path, created_at FROM appeal_files WHERE appeal_id = ? ORDER BY id",
                                                (appeal_id,))]


def add_file(appeal_id: int, role: str, path: str, mime_type: str) -> int:
    with get_db() as db:
        return db.execute("INSERT INTO appeal_files (appeal_id, role, path, mime_type) VALUES (?, ?, ?, ?)",
                          (appeal_id, role, path, mime_type)).lastrowid


def remove_file(appeal_id: int, file_id: int) -> bool:
    with get_db() as db:
        row = db.execute("SELECT path FROM appeal_files WHERE id = ? AND appeal_id = ?", (file_id, appeal_id)).fetchone()
        if not row:
            return False
        db.execute("DELETE FROM appeal_files WHERE id = ?", (file_id,))
    _unlink(row["path"])
    return True


def remove_denial_pages(appeal_id: int) -> int:
    """The scanned denial shows the full name, member ID and claim number, so its photos go once the letter has gone out
    (mailed, or the PDF shared). Other pages the person added stay until they delete them or the appeal."""
    with get_db() as db:
        rows = db.execute("SELECT id, path FROM appeal_files WHERE appeal_id = ? AND role = 'denial'", (appeal_id,)).fetchall()
        db.execute("DELETE FROM appeal_files WHERE appeal_id = ? AND role = 'denial'", (appeal_id,))
        db.execute("UPDATE device_appeals SET denial_pages_removed_on = ? WHERE id = ? AND denial_pages_removed_on IS NULL",
                   (_today().isoformat(), appeal_id))
    for row in rows:
        _unlink(row["path"])
    return len(rows)


def _unlink(path: str) -> None:
    try:
        os.remove(path)
    except FileNotFoundError:
        pass
    except OSError as exc:
        log.error("Couldn't delete an appeal file: %s", type(exc).__name__)


def delete(appeal_id: int) -> None:
    """The case, its files and events. A letter waiting to be mailed loses its text, so it is refunded, not mailed."""
    for item in files(appeal_id):
        _unlink(item["path"])
    with get_db() as db:
        db.execute("UPDATE mail_orders SET letter_text = NULL, attachments_json = NULL, sender_json = NULL, recipient_json = NULL, "
                   "device_id = NULL, disputed = NULL WHERE appeal_id = ?", (appeal_id,))
        db.execute("DELETE FROM appeal_files WHERE appeal_id = ?", (appeal_id,))
        db.execute("DELETE FROM appeal_events WHERE appeal_id = ?", (appeal_id,))
        db.execute("DELETE FROM appeal_helpers WHERE appeal_id = ?", (appeal_id,))
        db.execute("DELETE FROM appeal_invites WHERE appeal_id = ?", (appeal_id,))
        db.execute("DELETE FROM device_appeals WHERE id = ?", (appeal_id,))


def delete_for_device(device_id: str) -> None:
    """Everything this device owns, and its place as a helper on other people's appeals. Letters not printed yet are stopped and
    refunded, as when one appeal is deleted."""
    import lob_client
    import mail_orders
    for case in owned_by(device_id):
        for order in mail_orders_for(case["id"]):
            mail_orders.move(order, ("awaiting_payment",), "expired")
            if order["status"] in mail_orders.IN_PROGRESS:
                mail_orders.move(order, ("submitting",), "submitting", cancel_requested_at=mail_orders.stamp())
                try:
                    mail_orders.cancel(order)
                except lob_client.LobUnavailable:
                    pass  # already with the printer: it goes out, but we keep nothing
        delete(case["id"])
    with get_db() as db:
        db.execute("DELETE FROM appeal_helpers WHERE device_id = ?", (device_id,))


def mail_orders_for(appeal_id: int) -> list[dict]:
    with get_db() as db:
        return [dict(row) for row in db.execute("SELECT * FROM mail_orders WHERE appeal_id = ? ORDER BY id DESC", (appeal_id,))]


# ---------------------------------------------------------------- what the person sees


def _days_left(day: date | None) -> int | None:
    return (day - _today()).days if day else None


def _iso(day: date | None) -> str | None:
    return day.isoformat() if day else None


def deadline(case: dict) -> tuple[date | None, str]:
    rule = rules.final_decision_deadline if case.get("is_final_decision") else rules.appeal_deadline
    return rule(case["plan_type"], _date(case.get("letter_date")), _date(case.get("printed_deadline")))


def _mail_state(case: dict) -> dict | None:
    import dispute_timeline  # the same public view of an order the bills timeline uses
    orders = [order for order in mail_orders_for(case["id"]) if order["status"] not in ("expired", "awaiting_payment")]
    return dispute_timeline.public_order(orders[0]) if orders else None


def delivery_problem(mail: dict | None, sent: bool) -> str | None:
    """What the person has to know when a letter or fax they paid for didn't reach the insurer. None when all is well."""
    if not mail or sent:
        return None
    if mail.get("status") == "returned":
        return "The post office returned your letter. Check the address and send it again, or fax it yourself."
    if mail.get("status") in ("refund_pending", "refunded"):
        what = "Your fax didn't go through" if mail.get("channel") == "fax" else "Your letter wasn't mailed"
        back = "Your included mailing is back." if mail.get("amount_cents") == 0 else "Your payment is being refunded." if mail.get("status") == "refund_pending" else "Your payment was refunded."
        return f"{what}. {back} Check the {'number' if mail.get('channel') == 'fax' else 'address'} and send it again."
    return None


def _send_title(case: dict) -> str:
    if not case.get("is_final_decision"):
        return "Send your appeal"
    return "Confirm your case was sent on" if case.get("plan_type") == "medicare_advantage" else "Ask for an independent review"


def _steps(case: dict, appeal_by: date | None, mail: dict | None) -> tuple[list[dict], dict]:
    """The timeline, and the one next step."""
    sent = _date(case.get("sent_on"))
    due = outcomes.decision_due(case)
    result = rules.result_for(case["category"], case["timing"])
    steps = [{"key": "denied", "title": "Denial received", "detail": f"Letter dated {_date(case['letter_date']).strftime('%b %-d')}"
              if case.get("letter_date") else "", "on": case.get("letter_date"), "state": "done"}]
    if case.get("is_final_decision") and outcomes.review(case):  # already the plan's final no: what was sent is the request for outside review
        steps += outcomes.steps(case)
        return steps, next((step for step in steps if step["state"] in ("now", "late")), steps[-1])
    if result == "provider_fix":
        called = _date(case.get("provider_called_on"))
        steps.append({"key": "provider", "title": "Ask the provider to fix the claim", "detail": "They send a corrected claim",
                      "on": _iso(called), "state": "done" if called or outcomes.stage(case) not in ("preparing", "waiting") else "now"})
    for number, earlier in enumerate(outcomes.rounds(case), 1):
        steps.append({"key": "sent", "title": "First appeal sent" if number == 1 else "Appeal sent", "detail": CHANNELS.get(earlier.get("sent_channel"), "Sent"),
                      "on": earlier.get("sent_on"), "state": "done"})
        steps.append({"key": "answered", "title": DECISIONS.get(earlier.get("decision"), "They decided"),
                      "detail": f"Paid ${earlier['amount_paid']:,.0f}" if earlier.get("amount_paid") else "", "on": earlier.get("decision_on"), "state": "done"})
    problem = delivery_problem(mail, bool(sent))
    if mail and mail.get("status") not in ("refunded", "refund_pending", "returned") and not sent:
        faxed = mail.get("channel") == "fax"
        steps.append({"key": "mailing", "title": "Your appeal is being faxed" if faxed else "Your appeal is being mailed",
                      "detail": MAIL_STATUS.get(mail["status"], ""), "on": None, "state": "now"})
    elif sent:
        steps.append({"key": "sent", "title": "Second appeal sent" if outcomes.level(case) > 1 else "Appeal sent",
                      "detail": CHANNELS.get(case.get("sent_channel"), "Sent"), "on": _iso(sent), "state": "done"})
    elif result != "not_a_denial":
        by = f"By {appeal_by.strftime('%b %-d, %Y')}" if appeal_by else ""
        # A letter that came back, or a fax that failed, was never received, and the deadline is still running.
        steps.append({"key": "send", "title": "Send your appeal again" if problem else _send_title(case),
                      "detail": " ".join(filter(None, [problem, by])),
                      "on": None, "state": "later" if result == "provider_fix" and not case.get("provider_called_on") else "now"})
    if sent and not case.get("decision"):
        late = due and due < _today()
        steps.append({"key": "decision", "title": "Their decision is late" if late else "Decision due",
                      "detail": f"By {due.strftime('%b %-d, %Y')}" if due else "", "on": _iso(due), "state": "late" if late else "now"})
    elif case.get("decision"):
        steps += outcomes.steps(case)
    elif result != "not_a_denial":
        steps.append({"key": "decision", "title": "They decide", "detail": "", "on": None, "state": "later"})
    current = next((step for step in steps if step["state"] in ("now", "late")), steps[-1])
    return steps, current


def view(case: dict) -> dict:
    """Everything the app shows for one case."""
    appeal_by, why = deadline(case)
    result = rules.result_for(case["category"], case["timing"])
    title, who, explanation = rules.CATEGORIES.get(case["category"], rules.CATEGORIES["other"])
    codes = json.loads(case.get("denial_codes_json") or "[]")
    attached = files(case["id"])
    have = {item["role"] for item in attached}
    mail = _mail_state(case)
    steps, current = _steps(case, appeal_by, mail)
    next_title, next_detail = outcomes.next_level_title(case)
    next_by, _ = outcomes.next_deadline(case)
    stats = insurer_stats.for_insurer(case.get("insurer_name"), case.get("insurer_state"))
    return {
        "id": case["id"],
        "created_at": case["created_at"],
        "document_kind": case.get("document_kind"),
        "insurer_name": case.get("insurer_name"),
        "insurer_state": case.get("insurer_state"),
        "plan_name": case.get("plan_name"),
        "plan_type": case["plan_type"],
        "plan_type_hint": case.get("plan_type_hint"),
        "plan_types": [{"key": key, "label": label} for key, label in rules.PLAN_TYPES.items()],
        "timing": case["timing"],
        "timings": [{"key": key, "label": label} for key, label in rules.TIMINGS.items()],
        "provider_name": case.get("provider_name"),
        "service_description": case.get("service_description"),
        "service_date": case.get("service_date"),
        "letter_date": case.get("letter_date"),
        "amount_denied": case.get("amount_denied"),
        "amount_billed": case.get("amount_billed"),
        "plan_paid": case.get("plan_paid"),
        "patient_owes": case.get("patient_owes"),
        "member_id_last4": case.get("member_id_last4"),
        "claim_number_last4": case.get("claim_number_last4"),
        "denial_codes": codes,
        "denial_reason_text": case.get("denial_reason_text"),
        "is_prior_authorization": bool(case.get("is_prior_authorization")),
        "category": case["category"],
        "categories": [{"key": key, "label": value[0]} for key, value in rules.CATEGORIES.items()],
        "category_title": title,
        "category_explanation": explanation,
        "who_acts": who,
        "needs_reason_pick": (case.get("category_confidence") or 0) < 0.7 and not case.get("category_chosen_by_person"),
        "result": result,
        "provider_responsible": rules.provider_is_responsible(codes),
        "deadline": {"date": _iso(appeal_by), "why": why, "days_left": _days_left(appeal_by),
                     "printed": case.get("printed_deadline")},
        "recipient": {"address": case.get("appeal_address"), "fax": case.get("appeal_fax"), "phone": case.get("appeal_phone")},
        "denial_pages_removed_on": case.get("denial_pages_removed_on"),
        "strong_case": [{**item, "have": item["key"] in have or item["key"] == "criteria"} for item in rules.strong_case(case["category"])],
        "files": [{"id": item["id"], "role": item["role"], "mime_type": item["mime_type"]} for item in attached],
        "own_words": case.get("own_words"),
        "unlocked": bool(case.get("unlocked_at")),
        "doctor_asked_on": case.get("doctor_asked_on"),
        "provider_called_on": case.get("provider_called_on"),
        "sent_on": case.get("sent_on"),
        "sent_channel": case.get("sent_channel"),
        "decision": case.get("decision"),
        "decision_on": case.get("decision_on"),
        "amount_paid": case.get("amount_paid"),
        "decision_days": outcomes.decision_days(case),
        "decision_due": _iso(outcomes.decision_due(case)),
        "next_level": {"title": next_title, "detail": next_detail,
                       "deadline": _iso(next_by) if case.get("decision") in ("no", "partial") else None,
                       "asked_on": case.get("next_level_on")},
        "mail_order": mail,
        "delivery_problem": delivery_problem(mail, bool(case.get("sent_on"))),
        "steps": steps,
        "current_step": outcomes.current_step(current["key"]),
        "insurer_stats": stats,
        "state_help": insurer_stats.state_help(case.get("insurer_state")),
        "is_final_decision": bool(case.get("is_final_decision")),
        "is_owner": bool(case.get("is_owner", True)),
        "helpers": len(helpers(case["id"])),
        "source": case.get("source") or "scan",
        "coverage_policy": insurer_policies.page_for(case.get("insurer_name"), case.get("plan_type"), case.get("insurer_state")),
        "billing_hold_asked_on": case.get("billing_hold_asked_on"),
        **outcomes.view(case),
    }


def summary(case: dict) -> dict:
    """One row in the list."""
    appeal_by, _ = deadline(case)
    mail = _mail_state(case)
    _, step = _steps(case, appeal_by, mail)
    return {
        "id": case["id"], "insurer_name": case.get("insurer_name"), "service_description": case.get("service_description"),
        "amount_denied": case.get("amount_denied"), "result": rules.result_for(case["category"], case["timing"]),
        "decision": case.get("decision"), "deadline": _iso(appeal_by), "days_left": _days_left(appeal_by),
        "step_title": step["title"], "step_detail": step["detail"], "step_state": step["state"], "timing": case["timing"],
        "created_at": case["created_at"], "is_owner": bool(case.get("is_owner", True)), "source": case.get("source") or "scan",
        "step_due": step_due(step, appeal_by), "stage": outcomes.stage(case),
    }


def step_due(step: dict, appeal_by) -> str | None:
    """The date the current step is due, for reminders and the Home Screen widget: the appeal deadline while it still
    has to be sent, then when the decision or what they asked for is due, then the next level's deadline. None when nothing is waiting."""
    if step["state"] not in ("now", "late"):
        return None
    if step["key"] == "send":
        return _iso(appeal_by)
    if step["key"] in ("decision", "next_level", "info", "review", "options"):
        return step.get("on")
    return None


def remove_old_denial_pages() -> int:
    """Daily: the denial photos of appeals sent a while ago. For letters whose tracking never told us they left."""
    with get_db() as db:
        sent = [row["id"] for row in db.execute(
            "SELECT a.id FROM device_appeals a WHERE a.sent_on < date('now', ?) AND EXISTS "
            "(SELECT 1 FROM appeal_files f WHERE f.appeal_id = a.id AND f.role = 'denial')", (f"-{config.APPEAL_KEEP_DENIAL_PAGES_DAYS} days",))]
    for appeal_id in sent:
        remove_denial_pages(appeal_id)
    return len(sent)


def purge_old(days: int) -> int:
    """Appeals nobody has touched in this many days go, pages and all."""
    with get_db() as db:
        old = [row["id"] for row in db.execute("SELECT id FROM device_appeals WHERE updated_at < datetime('now', ?)", (f"-{days} days",))]
    for appeal_id in old:
        delete(appeal_id)
    return len(old)
