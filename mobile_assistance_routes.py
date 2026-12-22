"""iOS app API: financial assistance check + letter and the itemized-bill request (free, work on locked bills), and the user's wins.

Household income is financial data, so it never reaches the server: the phone computes the poverty-level
percentage from /assistance/guidelines and sends only that percentage and the household size."""

from __future__ import annotations

import logging
from datetime import date

from fastapi import APIRouter, Depends, HTTPException

import assistance_application
import assistance_outcomes
import assistance_policies
import billing_directory
import settlement
import config
import debt_fighter
import dispute_timeline
import itemized_request
import mail_letters
import mobile_auth
from api import _check_rate_limit
from compliance import log_audit
from db import get_db
from dispute_workflow import _readable_date
from hospital_seo import _display_name
from mobile_routes import ok

router = APIRouter(prefix="/api/m")
log = logging.getLogger(__name__)

CALIFORNIA_RULE = (
    "Under California law, if you are uninsured or your medical costs are high and your income is at or below "
    "400% of the federal poverty level, you're eligible for help under the hospital's charity care or discount payment policy. Apply to get it."
)
CALIFORNIA_LIMIT = 400
NO_ZIP = "00000"  # what a scan stores when the patient gave no ZIP code
OTHER_STATES_NOTE = "Each hospital sets its own limits."
RURAL_CA_NOTE = "Rural California hospitals may set lower income limits."

if date.today().year > config.FPL_YEAR:
    log.warning("Federal poverty guidelines in config.py are for %s. Update FPL_* from HHS ASPE.", config.FPL_YEAR)


def _bill_state(bill_id: int) -> str | None:
    """The hospital's state, matched by name first and then by the bill's zip code."""
    with get_db() as db:
        row = db.execute(
            "SELECT h.state FROM bills b JOIN hospitals h ON lower(h.name) = lower(b.provider_name) "
            "WHERE b.id = ? LIMIT 1", (bill_id,)).fetchone()
        if not row:
            row = db.execute(
                "SELECT h.state FROM bills b JOIN hospitals h ON h.zip = b.zip_code WHERE b.id = ? LIMIT 1",
                (bill_id,)).fetchone()
    return row["state"] if row else None


def _household(payload: dict) -> tuple[int, int]:
    percent, size = payload.get("fpl_percentage"), payload.get("household_size")
    if not isinstance(percent, int) or isinstance(percent, bool) or not 0 <= percent <= config.MAX_FPL_PERCENT:
        raise HTTPException(400, f"fpl_percentage must be a whole number from 0 to {config.MAX_FPL_PERCENT}")
    if not isinstance(size, int) or isinstance(size, bool) or not 1 <= size <= config.MAX_HOUSEHOLD_SIZE:
        raise HTTPException(400, f"household_size must be between 1 and {config.MAX_HOUSEHOLD_SIZE}")
    return percent, size


def _fpl_state(bill_id: int) -> str | None:
    """Whose poverty guideline applies: where the patient lives by ZIP code, else the hospital's state."""
    with get_db() as db:
        row = db.execute("SELECT zip_code FROM bills WHERE id = ?", (bill_id,)).fetchone()
    zip_code = (row["zip_code"] if row else None) or NO_ZIP
    return _bill_state(bill_id) if zip_code == NO_ZIP else debt_fighter.fpl_state_from_zip(zip_code)


def _percent_for_state(percent: int, size: int, state: str | None) -> int:
    """The phone works out its percentage from the mainland guideline; restate it for Alaska or Hawaii."""
    return round(percent * debt_fighter.get_fpl(size) / debt_fighter.get_fpl(size, state))


@router.get("/assistance/guidelines")
async def guidelines(device_id: str = Depends(mobile_auth.device_from_request)):
    return ok({"year": config.FPL_YEAR, "one_person": config.FPL_ONE_PERSON,
               "each_additional": config.FPL_EACH_ADDITIONAL_PERSON})


@router.post("/bills/{bill_id}/assistance")
async def assistance_check(bill_id: int, payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    mobile_auth.require_device_bill_access(device_id, bill_id)
    percent, size = _household(payload)
    state = _fpl_state(bill_id)
    percent = _percent_for_state(percent, size, state)
    result = debt_fighter.charity_care_for_percent(percent, size, state)
    in_california = _bill_state(bill_id) == "CA"
    state_rule = CALIFORNIA_RULE if in_california and percent <= CALIFORNIA_LIMIT else None
    note = f"{OTHER_STATES_NOTE} {RURAL_CA_NOTE}" if in_california else OTHER_STATES_NOTE
    return ok({"fpl_percentage": percent, "eligibility": result["eligibility"], "message": result["message"],
               "state_rule": state_rule, "note": note, "documents_needed": debt_fighter.documents_to_gather(),
               "hospital_record": assistance_outcomes.hospital_record(billing_directory.facility_for_bill(bill_id)),
               "decision": assistance_outcomes.for_bill(bill_id)})


@router.post("/bills/{bill_id}/assistance-decision")
async def assistance_decision(bill_id: int, payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    """What the hospital decided on the person's application. It feeds the hospital's record for the next person."""
    mobile_auth.require_device_bill_access(device_id, bill_id)
    decision = str(payload.get("decision") or "")
    if decision not in assistance_outcomes.DECISIONS:
        raise HTTPException(400, "decision must be approved_full, approved_partial, denied or more_info")
    percent = payload.get("fpl_percentage")
    assistance_outcomes.record(bill_id, decision, percent if isinstance(percent, int) else None, device_id)
    log_audit(action="mobile_assistance_decision", resource_type="bill", resource_id=str(bill_id), metadata={"decision": decision})
    return ok({"decision": decision})


@router.post("/bills/{bill_id}/assistance-letter")
async def assistance_letter(bill_id: int, payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    mobile_auth.require_device_bill_access(device_id, bill_id)
    percent, size = _household(payload)
    state = _fpl_state(bill_id)
    percent = _percent_for_state(percent, size, state)
    name = str(payload.get("name") or "[Your Name]")[: config.MAX_NAME_LEN]
    address = str(payload.get("address") or "[Your Address]")[: config.MAX_ADDRESS_LEN]
    account = str(payload.get("account_number") or "[Account Number]")[: config.MAX_ACCOUNT_NUMBER_LEN]
    with get_db() as db:
        bill = db.execute("SELECT provider_name, total_patient_owes, bill_date FROM bills WHERE id = ?",
                          (bill_id,)).fetchone()
    if not bill:
        raise HTTPException(404, "Bill not found")
    balance = f"the balance of ${bill['total_patient_owes']:,.2f}" if bill["total_patient_owes"] else "the balance"
    household = "I am a household of one, and my income is" if size == 1 else f"My household has {size} people, and our income is"
    letter = f"""{name}
{address}

{dispute_timeline.today():%B %-d, %Y}

{bill["provider_name"] or "[Hospital]"}
Financial Assistance / Patient Financial Services

Re: Financial Assistance Application, Account #{account}

Dear Financial Assistance Department:

I am requesting consideration under your hospital's Financial Assistance Program for {balance} on the account above{f", on the statement dated {_readable_date(bill['bill_date'])}" if bill["bill_date"] else ""}.

{household} approximately {percent}% of the {debt_fighter.fpl_name(state)}. I can provide proof of income on request.

Please send me your Financial Assistance Application and a list of the documents you require. I ask that collection activity on this account be paused while my application is under review.

Sincerely,
{name}"""
    log_audit(action="mobile_assistance_letter", resource_type="bill", resource_id=str(bill_id))
    return ok({"letter": letter, "bill_id": bill_id})


@router.post("/bills/{bill_id}/assistance-application")
async def assistance_application_letter(bill_id: int, payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    """The application as a letter ready to mail, the hospital's own form and policy if we have them, and the deadline."""
    mobile_auth.require_device_bill_access(device_id, bill_id)
    percent, size = _household(payload)
    state = _fpl_state(bill_id)
    percent = _percent_for_state(percent, size, state)
    built = assistance_application.build(bill_id, percent, size, state, debt_fighter.documents_to_gather())
    if not built:
        raise HTTPException(404, "Bill not found")
    log_audit(action="mobile_assistance_application", resource_type="bill", resource_id=str(bill_id))
    return ok({**built, "bill_id": bill_id, "fpl_percentage": percent})


@router.post("/bills/{bill_id}/itemized-request")
async def itemized_request_letter(bill_id: int, device_id: str = Depends(mobile_auth.device_from_request)):
    """A request for the itemized bill, filled in from the scan and ready to mail. Free, and works on locked bills:
    without the itemized bill there is nothing to check."""
    mobile_auth.require_device_bill_access(device_id, bill_id)
    built = itemized_request.for_bill(bill_id)
    if not built:
        raise HTTPException(404, "Bill not found")
    log_audit(action="mobile_itemized_request", resource_type="bill", resource_id=str(bill_id))
    return ok({**built, "bill_id": bill_id})


def _amount(value, label: str) -> float:
    if not isinstance(value, (int, float)) or isinstance(value, bool) or not 0 < value <= config.SETTLEMENT_MAX_BALANCE:
        raise HTTPException(400, f"{label} must be a dollar amount")
    return round(float(value), 2)


@router.post("/bills/{bill_id}/settlement-letter")
async def settlement_letter(bill_id: int, payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    """An offer to pay part of the balance in one payment, ready to mail. Free, like the itemized-bill request."""
    mobile_auth.require_device_bill_access(device_id, bill_id)
    offer = _amount(payload.get("offer"), "offer")
    balance = settlement.balance_for(bill_id)
    if balance and offer >= balance:
        raise HTTPException(400, "Offer less than the balance the hospital billed.")
    built = settlement.letter_for_bill(bill_id, offer)
    if not built:
        raise HTTPException(404, "Bill not found")
    log_audit(action="mobile_settlement_letter", resource_type="bill", resource_id=str(bill_id))
    return ok({**built, "bill_id": bill_id, "result": settlement.for_bill(bill_id)})


@router.get("/bills/{bill_id}/settlement")
async def settlement_info(bill_id: int, device_id: str = Depends(mobile_auth.device_from_request)):
    mobile_auth.require_device_bill_access(device_id, bill_id)
    return ok({"balance": settlement.balance_for(bill_id), "result": settlement.for_bill(bill_id),
               "hospital_record": settlement.hospital_record(billing_directory.facility_for_bill(bill_id))})


@router.post("/bills/{bill_id}/settlement-result")
async def settlement_result(bill_id: int, payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    """Whether the hospital took the offer. It feeds the hospital's record for the next person."""
    mobile_auth.require_device_bill_access(device_id, bill_id)
    try:
        settlement.record_for_bill(bill_id, str(payload.get("outcome") or ""), payload.get("balance"), payload.get("settled"), device_id)
    except ValueError as exc:
        raise HTTPException(400, f"Check the {exc}.") from exc
    log_audit(action="mobile_settlement_result", resource_type="bill", resource_id=str(bill_id), metadata={"outcome": payload.get("outcome")})
    return ok({"result": settlement.for_bill(bill_id)})


@router.get("/collector/settlement-record")
async def collector_settlement_record(name: str = "", device_id: str = Depends(mobile_auth.device_from_request)):
    """Only the collector's name is sent, and only when the person asks."""
    if len(name.strip()) < 3:
        raise HTTPException(400, "name is too short")
    if not _check_rate_limit(f"m-collector-lookup:{device_id}", config.COLLECTOR_LOOKUPS_PER_HOUR):
        raise HTTPException(429, "Too many lookups. Try again later.")
    return ok({"record": settlement.collector_record(name[:120])})


@router.post("/collector/settlement-result")
async def collector_settlement_result(payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    """Whether a collector took the offer: just the name, the outcome and two amounts. Nothing else about the debt."""
    name = str(payload.get("name") or "")[:120]
    if len(name.strip()) < 3:
        raise HTTPException(400, "name is too short")
    if not _check_rate_limit(f"m-collector-settlement:{device_id}", config.COLLECTOR_LOOKUPS_PER_HOUR):
        raise HTTPException(429, "Too many tries. Try again later.")
    try:
        key = billing_directory.collector_key(name)
        settlement.record(key, str(payload.get("outcome") or ""), payload.get("balance"), payload.get("settled"),
                          reporter=device_id, mail_order_id=mail_letters.offer_to(device_id, key))  # the letter's own page shows it too
    except ValueError as exc:
        raise HTTPException(400, f"Check the {exc}.") from exc
    log_audit(action="mobile_collector_settlement_result", resource_type="device", resource_id="", metadata={"outcome": payload.get("outcome")})
    return ok({"saved": True})


@router.get("/wins")
async def wins(device_id: str = Depends(mobile_auth.device_from_request)):
    """Verified savings only: the best verified result per bill, and only when money came off."""
    with get_db() as db:
        row = db.execute(
            "SELECT COUNT(*) AS reports, COALESCE(SUM(saved), 0) AS total FROM ("
            "SELECT MAX(o.actual_savings) AS saved FROM dispute_outcomes o "
            "JOIN bill_access_sessions bas ON bas.bill_id = o.bill_id WHERE bas.session_id = ? AND o.verified = 1 "
            "GROUP BY o.bill_id HAVING MAX(o.actual_savings) > 0)", (device_id,),
        ).fetchone()
    return ok({"reports": row["reports"], "total_saved": round(row["total"], 2)})


POLICY_FIELDS = ("free_care_max_fpl", "discount_max_fpl", "discount_rule", "asset_test", "presumptive_programs",
                 "required_documents", "application_deadline", "contact_phone")


@router.get("/assistance/policy/{facility_id}")
async def hospital_policy(facility_id: str, device_id: str = Depends(mobile_auth.device_from_request)):
    """One hospital's own charity care terms, each with the sentence it came from. No income is sent or stored."""
    policy = assistance_policies.get_policy(facility_id)
    if not policy:
        raise HTTPException(404, "No policy on file for this hospital")
    reviewed = policy["review_status"] == "reviewed"
    name = _display_name(policy["hospital_name"], policy["facility_id"])  # HCAI files names in capitals
    return ok({
        "hospital_name": name, "source_url": policy["source_url"],
        "effective_date": policy["effective_date"], "review_status": policy["review_status"],
        "label": f"From {name}'s policy" + ("" if reviewed else " (not yet checked by BillKarma)"),
        "application_form_url": policy["application_form_url"],
        "terms": {field: {"value": policy[field], "quote": policy["evidence"].get(field)}
                  for field in POLICY_FIELDS if policy[field] not in (None, [], "")},
        "floor_note": policy["evidence"].get("discount_max_fpl_floor"),
    })
