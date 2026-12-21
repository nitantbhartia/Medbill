"""A financial assistance (charity care) application letter, ready to mail, and what to send with it.

Household income never reaches the server: the phone sends the poverty-level percentage and household size only.
Nonprofit hospitals must take applications for at least 240 days after the first bill sent after discharge, and must
pause extraordinary collection actions while an application is pending (26 CFR 1.501(r)-6)."""

from __future__ import annotations

from datetime import date

import assistance_policies
import debt_fighter
from analyzer import find_hospital_match
from db import get_db
from dispute_workflow import _readable_date

NONPROFIT_DEADLINE = ("Nonprofit hospitals must accept applications for at least 240 days after the first bill they "
                      "send after your care, and must pause collections while your application is reviewed.")
OTHER_DEADLINE = "Each hospital sets its own deadline, so send your application soon."


def _links(facility_id: str | None) -> dict:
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
    return found


def build(bill_id: int, percent: int, size: int, state: str | None, documents: list[str]) -> dict | None:
    with get_db() as db:
        bill = db.execute("SELECT provider_name, zip_code, account_number, total_patient_owes, total_charged, bill_date "
                          "FROM bills WHERE id = ?", (bill_id,)).fetchone()
    if not bill:
        return None
    provider = bill["provider_name"] or "Patient Financial Services"
    match = find_hospital_match(bill["provider_name"] or "", bill["zip_code"])
    nonprofit = bool(match and match.get("is_nonprofit"))
    links = _links(match["facility_id"] if match else None)
    # The balance is what the bill says is owed. The charges before insurance are not a balance.
    owed = bill["total_patient_owes"] if bill["total_patient_owes"] is not None else bill["total_charged"]
    balance = f"Balance: ${owed:,.2f}" if owed else "Balance: [the amount on your latest statement]"
    people = f"{size} {'person' if size == 1 else 'people'}"
    account = f"Account number: {bill['account_number']}\n" if bill["account_number"] else ""
    services = f" for care on {_readable_date(bill['bill_date']) or bill['bill_date']}" if bill["bill_date"] else ""
    enclosed = "\n".join(f"  - {doc}" for doc in documents)
    collections = ("2. Pause all collection activity on this account, including any report to a credit bureau, while my "
                   "application is reviewed." + (" I understand that federal rules for nonprofit hospitals require this."
                                                 if nonprofit else ""))
    letter = f"""[Your Name]
[Your Address]

{date.today():%B %d, %Y}

Financial Assistance Office
{provider}
[Hospital Address]

Re: Application for financial assistance
{account}{balance}{services}

Dear Financial Assistance Office:

Please accept this letter as my application for financial assistance (charity care) for the balance above.

My household has {people}, and our income is about {percent}% of the {debt_fighter.fpl_name(state)}. I believe I may qualify under your financial assistance policy.

Please:

1. Review this account under your financial assistance policy. If you need your own application form or more documents, please send them to me at the address above and tell me what is missing.
{collections}
3. If I qualify, reduce the balance, and refund anything I have paid above the amount I owe under the policy.
4. Send me your decision in writing.

I can send proof of income and household size. These are the documents I can provide:
{enclosed}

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
        **links,
    }
