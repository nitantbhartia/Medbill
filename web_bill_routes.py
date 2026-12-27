"""What people do with a bill on the website after the results: say they sent the letter, record the reply, add an insurance
statement, write a follow-up, save a reminder, delete the bill. The rules are the app's; only the way in is different."""

from __future__ import annotations

from datetime import date, timedelta

from fastapi import APIRouter, File, HTTPException, Request, UploadFile
from fastapi.responses import Response

import ask_number
import bill_contact
import config
import dispute_timeline
import follow_up_letter
import free_care
import insurance_check
import outcome_verification
import own_price
import report
import scan_limits
import scan_pipeline
import scanner
from access_control import require_bill_access
from api import _check_rate_limit, _request_client_key
from compliance import log_audit
from debt_fighter import get_fpl
from mobile_bill_routes import _bill_row, _read_error, _read_pages
from mobile_routes import delete_bill_everywhere, ok

router = APIRouter(prefix="/api/bills")

TITLES = {"waiting": "Waiting for a reply", "overdue": "Time to follow up", "lowered": "They lowered your bill",
          "resolved": "Your bill is resolved", "said_no": "They said no. You still have options.",
          "needs_info": "They need more information", "plan_offered": "They offered a payment plan", "replied": "They replied",
          "printing": "Your letter is being printed", "in_transit": "Your letter is on its way", "returned": "Your letter came back"}
HOW_SENT = {"mail": "by mail", "email": "by email", "portal": "through their website"}
WHAT_THEY_SAID = {"lowered": "They lowered the bill", "verified": "They lowered the bill", "no_change": "They said no change",
                  "needs_info": "They asked for more information", "payment_plan": "They offered a payment plan", "other": "They replied"}
DUE_NOTES = {"call": "Two weeks after your call. This is our suggestion, not a legal deadline.",
             "mail": "Your letter asks for a reply within 30 days. We added 5 for the mail. It's not a legal deadline."}


def _day(iso: str | None) -> str | None:
    if not iso:
        return None
    day = date.fromisoformat(iso)
    return f"{day:%B} {day.day}, {day.year}"


def _step_title(step: dict) -> str | None:
    if step["kind"] == "called":
        return "You called the billing office"
    if step["kind"] in ("sent", "approved"):
        return f"You sent your letter {HOW_SENT.get(step['channel'], '')}".strip()
    if step["kind"] == "reply":
        return WHAT_THEY_SAID.get(step["reply"])
    return None  # printing and delivery steps belong to letters we mail, which the website doesn't offer


def timeline_for_page(bill_id: int) -> dict | None:
    """The dispute so far in plain words. None when nothing was sent yet."""
    found = dispute_timeline.build(bill_id)
    if found["state"] == "none":
        return None
    done = [{"title": _step_title(s), "on": _day(s["on"])} for s in found["steps"] if s["status"] == "done" and _step_title(s)]
    title = "Time to take it further" if found["next_action"] == "complaint" else TITLES.get(found["state"], "Your dispute")
    is_open = found["state"] in ("waiting", "overdue", "printing", "in_transit")
    return {"title": title, "done": done, "state": found["state"], "next_action": found["next_action"], "savings": found["savings"],
            "reply_due": _day(found["reply_due"]) if is_open else None,
            "due_note": DUE_NOTES.get(found["reply_due_basis"], "Your letter asks for a reply within 30 days. It's not a legal deadline."),
            "letters": sum(1 for s in found["steps"] if s["kind"] in ("sent", "approved"))}


def free_care_card(bill: dict) -> dict | None:
    """This hospital's reported income limits for free or discounted care, in dollars a year. Money, not errors: it's never behind the report."""
    match = own_price.find_hospital_match(bill.get("provider_name") or "", bill.get("zip_code"))
    limits = free_care.reported_limits(match["facility_id"]) if match else None
    if not limits:
        return None
    dollars = lambda size, percent: get_fpl(size, match.get("state")) * percent // 100 if percent else None
    return {**limits, "rows": [{"size": size, "free": dollars(size, limits["free_percent"]), "discount": dollars(size, limits["discount_percent"])} for size in (1, 2, 4)]}


def page_context(bill_id: int, unlocked: bool) -> dict:
    bill = _bill_row(bill_id)
    prices = own_price.view(bill_id, unlocked)
    if prices and prices.get("over") and unlocked:
        prices["letter"] = own_price.letter(prices)
    if prices and prices["source_updated_on"]:
        dated = date.fromisoformat(prices["source_updated_on"][:10])
        prices["source_updated_on"] = f"{dated:%B} {dated.day}, {dated.year}"
    ask = ask_number.view(bill_id, unlocked)
    if ask and prices:
        ask["source_updated_on"] = prices["source_updated_on"]
    return {"dispute": timeline_for_page(bill_id),
            "contact": bill_contact.contact_for(bill) if unlocked else None,
            "insurance": insurance_check.view(bill),
            "own_price": prices,
            "ask": ask,
            "free_care": free_care_card(bill),
            "denial_code": bill.get("eob_denial_code")}


def _owned(request: Request, bill_id: int) -> dict:
    require_bill_access(request, bill_id)
    return _bill_row(bill_id)


def _number(value) -> float | None:
    return float(value) if isinstance(value, (int, float)) and not isinstance(value, bool) and 0 <= value < 10_000_000 else None


@router.delete("/{bill_id}")
def delete_bill(request: Request, bill_id: int):
    _owned(request, bill_id)
    letter_on_its_way = delete_bill_everywhere(bill_id)
    log_audit(action="delete_bill", resource_type="bill", resource_id=str(bill_id))
    return ok({"deleted": True, "letter_on_its_way": letter_on_its_way})


@router.post("/{bill_id}/sent")
def sent(request: Request, bill_id: int, payload: dict):
    _owned(request, bill_id)
    about = "cash_price" if payload.get("about") == "cash_price" else None
    if not about:  # what to say about the cash price is free, so telling us you said it is too
        report.require_unlocked(bill_id)
    if payload.get("channel") not in config.SENT_CHANNELS:
        raise HTTPException(400, f"channel must be one of: {', '.join(sorted(config.SENT_CHANNELS))}")
    bill_contact.mark_sent(bill_id, payload["channel"])
    dispute_timeline.record_sent(bill_id, payload["channel"], _number(payload.get("disputed")), about)
    return ok({"saved": True})


@router.post("/{bill_id}/reply")
def reply(request: Request, bill_id: int, payload: dict):
    """What the hospital said. "lowered" and "no_change" are also kept as outcomes, as in the app."""
    bill = _owned(request, bill_id)
    kind, received_on = payload.get("kind"), dispute_timeline.valid_reply_date(payload.get("received_on"))
    if dispute_timeline.state_of(bill_id)["state"] == "none":
        raise HTTPException(409, "Tell us first that you sent your letter or called.")
    if kind in config.REPLY_KINDS:
        dispute_timeline.record_reply(bill_id, kind, received_on)
    elif kind in ("lowered", "no_change"):
        owed = _number(payload.get("now_owed")) if kind == "lowered" else float(bill["total_patient_owes"] or 0)
        if owed is None:
            raise HTTPException(400, "Enter what you owe now, as a number.")
        if kind == "lowered" and bill["total_patient_owes"] and owed >= bill["total_patient_owes"]:
            raise HTTPException(400, f"That isn't lower than the ${bill['total_patient_owes']:,.2f} on this bill.")
        outcome = "reduced" if kind == "lowered" else "no_change"
        outcome_verification.record_reported(bill_id, bill, outcome, owed)
        dispute_timeline.record_outcome(bill_id, outcome, received_on)
    else:
        raise HTTPException(400, "Pick what they said.")
    return ok({"saved": True})


@router.post("/{bill_id}/follow-up-letter")
def follow_up(request: Request, bill_id: int, payload: dict):
    _owned(request, bill_id)
    report.require_unlocked(bill_id)
    letter = follow_up_letter.build(bill_id, str(payload.get("requestor_name") or "[Your Name]")[:config.MAX_NAME_LEN],
                                    str(payload.get("account_number") or "[Account Number]")[:config.MAX_ACCOUNT_NUMBER_LEN])
    if not letter:
        raise HTTPException(409, "Send your first letter before a follow-up.")
    return ok(letter)


@router.post("/{bill_id}/statement")
async def add_statement(request: Request, bill_id: int, pages: list[UploadFile] = File(...)):
    """Compare the bill with the insurance statement. Reading costs us money, so each bill and each address has a daily limit."""
    _owned(request, bill_id)
    if len(pages) > config.SCAN_MAX_PAGES:
        raise HTTPException(400, f"Upload at most {config.SCAN_MAX_PAGES} pages at a time.")
    client = _request_client_key(request)
    if not _check_rate_limit(client):
        raise HTTPException(429, "Too many uploads in a short time. Please wait a few minutes and try again.")
    images = await _read_pages(pages)
    scan_limits.check_and_count(f"statement:{bill_id}", f"ip:{client}", config.STATEMENTS_PER_BILL_PER_DAY, config.SCAN_DAILY_LIMIT_PER_IP)
    scan_limits.count_success(f"statement:{bill_id}")  # a failed read costs the same, so it counts too
    try:
        await scan_pipeline.in_background(scan_pipeline.add_eob, bill_id, images)
    except scan_pipeline.CannotRebuild as exc:
        raise HTTPException(409, "Scan the bill again together with the statement.") from exc
    except scanner.ScannerNotConfigured as exc:
        raise HTTPException(503, "Bill reading is unavailable right now. Please try again later.") from exc
    except ValueError as exc:
        raise HTTPException(400, _read_error("statement", exc)) from exc
    except scan_pipeline.AnalysisFailed as exc:
        raise HTTPException(500, "We couldn't check that statement.") from exc
    log_audit(action="add_eob", resource_type="bill", resource_id=str(bill_id), bill_id=bill_id)
    return ok({"saved": True})


@router.get("/{bill_id}/reminder.ics")
def reminder(request: Request, bill_id: int):
    """An all-day calendar entry for the day after a reply is due. It names no hospital, because calendars are often shared."""
    _owned(request, bill_id)
    found = dispute_timeline.state_of(bill_id)
    if not found["due"]:
        raise HTTPException(409, "Tell us first that you sent your letter or called.")
    day = max(found["due"], dispute_timeline.today()) + timedelta(days=1)
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//BillKarma//Reminder//EN", "BEGIN:VEVENT", f"UID:bill-{bill_id}-{day:%Y%m%d}@billkarma.app",
             f"DTSTAMP:{dispute_timeline.today():%Y%m%d}T000000Z", f"DTSTART;VALUE=DATE:{day:%Y%m%d}", "SUMMARY:Check for a reply to your billing dispute",
             f"DESCRIPTION:No reply yet? Write a follow-up: {config.APP_URL.rstrip('/')}/my-bills", "BEGIN:VALARM", "ACTION:DISPLAY",
             "DESCRIPTION:Check for a reply to your billing dispute", "TRIGGER:PT9H", "END:VALARM", "END:VEVENT", "END:VCALENDAR", ""]
    return Response("\r\n".join(lines), media_type="text/calendar", headers={"Content-Disposition": 'attachment; filename="billkarma-reminder.ics"'})
