"""A financial assistance (charity care) application letter, ready to mail, and what to send with it.

Household income never reaches the server: the phone sends the poverty-level percentage and household size only.
Nonprofit hospitals must take applications for at least 240 days after the first bill sent after discharge, and must
pause extraordinary collection actions while an application is pending (26 CFR 1.501(r)-6)."""

from __future__ import annotations

import assistance_policies
import debt_fighter
import dispute_timeline
import free_care
from analyzer import find_hospital_match
from db import get_db
from dispute_workflow import _readable_date

NONPROFIT_DEADLINE = ("Nonprofit hospitals must accept applications for at least 240 days after the first bill they "
                      "send after your care, and must pause collections while your application is reviewed.")
OTHER_DEADLINE = "Each hospital sets its own deadline, so send your application soon."


def links(facility_id: str | None) -> dict:
    """The hospital's own application form, policy page and billing phone, from whichever source has them."""
    found = {"application_form_url": None, "policy_url": None, "phone": None}
    if not facility_id:
        return found
    policy = assistance_policies.get_policy(facility_id)
    if policy:
        found["application_form_url"] = policy.get("application_form_url")
        found["policy_url"] = policy.get("source_url")
        found["phone"] = policy.get("contact_phone")
    with get_db() as db:
        contacts = db.execute("SELECT financial_assistance_url, billing_phone FROM hospital_billing_contacts WHERE facility_id = ?",
                              (facility_id,)).fetchone()
        financials = db.execute("SELECT fa_application_url FROM hospital_financials WHERE facility_id = ?",
                                (facility_id,)).fetchone()
    if contacts:
        found["policy_url"] = found["policy_url"] or contacts["financial_assistance_url"]
        found["phone"] = found["phone"] or contacts["billing_phone"]
    if financials:
        found["application_form_url"] = found["application_form_url"] or financials["fa_application_url"]
    filing = free_care.filing(facility_id)
    if filing:
        found["application_form_url"] = found["application_form_url"] or filing["application_url"]
        found["policy_url"] = found["policy_url"] or filing["policy_url"]
    return found


def _care_dates(first: str | None, last: str | None, statement: str | None) -> str:
    """The days of care come from the charges. The bill's own date is only the day the statement was printed."""
    if first and last and first != last:
        return f" for care from {_readable_date(first)} to {_readable_date(last)}"
    if first:
        return f" for care on {_readable_date(first)}"
    return f" on the statement dated {_readable_date(statement)}" if statement else ""


def build(bill_id: int, percent: int, size: int, state: str | None, documents: list[str]) -> dict | None:
    with get_db() as db:
        bill = db.execute("SELECT provider_name, zip_code, account_number, total_patient_owes, total_charged, bill_date "
                          "FROM bills WHERE id = ?", (bill_id,)).fetchone()
        care = db.execute("SELECT MIN(date_of_service) AS first, MAX(date_of_service) AS last FROM line_items "
                          "WHERE bill_id = ? AND date_of_service IS NOT NULL AND date_of_service != ''", (bill_id,)).fetchone()
    if not bill:
        return None
    provider = bill["provider_name"] or "Patient Financial Services"
    match = find_hospital_match(bill["provider_name"] or "", bill["zip_code"])
    nonprofit = bool(match and match.get("is_nonprofit"))
    found_links = links(match["facility_id"] if match else None)
    # The balance is what the bill says is owed. The charges before insurance are not a balance.
    owed = bill["total_patient_owes"]
    balance = f"Balance: ${owed:,.2f}" if owed else "Balance: [the amount on your latest statement]"
    household = "I am a household of one, and my income is about" if size == 1 else f"My household has {size} people, and our income is about"
    account = f"Account number: {bill['account_number']}\n" if bill["account_number"] else ""
    services = _care_dates(care["first"], care["last"], bill["bill_date"])
    office = f"Financial Assistance Office\n{bill['provider_name']}" if bill["provider_name"] else "Financial Assistance Office"
    collections = ("2. Pause all collection activity on this account, including any report to a credit bureau, while my "
                   "application is reviewed." + (" I understand that federal rules for nonprofit hospitals require this."
                                                 if nonprofit else ""))
    letter = f"""[Your Name]
[Your Address]

{dispute_timeline.today():%B %-d, %Y}

{office}
[Hospital Address]

Re: Application for financial assistance
{account}{balance}{services}

Dear Financial Assistance Office:

Please accept this letter as my application for financial assistance (charity care) for the balance above.

{household} {percent}% of the {debt_fighter.fpl_name(state)}. I believe I may qualify under your financial assistance policy.

Please:

1. Review this account under your financial assistance policy. If you need your own application form or more documents, please send them to me at the address above and tell me what is missing.
{collections}
3. If I qualify, reduce the balance, and refund anything I have paid above the amount I owe under the policy.
4. Send me your decision in writing.

I can send proof of income and household size. Please tell me which documents you need.

Thank you for your help.

Sincerely,

[Your Signature]
[Your Name]"""
    return {
        "letter": letter,
        "provider": provider,
        "nonprofit": nonprofit,
        "deadline_note": NONPROFIT_DEADLINE if nonprofit else OTHER_DEADLINE,
        "documents_needed": documents,
        **found_links,
    }
