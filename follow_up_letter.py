"""A short second letter when the hospital hasn't answered the first one."""

from __future__ import annotations

from datetime import date

import config
import dispute_timeline
from db import get_db

CHANNEL_WORDS = {"email": "by email", "mail": "by mail", "portal": "through your patient portal"}


def _readable(day: date) -> str:
    return f"{day:%B} {day.day}, {day.year}"


def first_letter(bill_id: int) -> dict | None:
    """The earliest letter sent for this bill: {"on", "how"}. A phone call isn't a letter."""
    found = dispute_timeline.state_of(bill_id)
    if not found["letters"]:
        return None
    letter = found["letters"][0]
    order = found["orders"].get(letter["mail_order_id"])
    how = "by USPS Certified Mail" if order else CHANNEL_WORDS.get(letter.get("channel"), "")
    if order and order["tracking_number"]:
        how += f" (tracking number {order['tracking_number']})"
    return {"on": dispute_timeline.us_day(letter["occurred_at"]), "how": how}


def _last_reply(bill_id: int) -> date | None:
    """When they answered the latest letter, if the person recorded an answer."""
    found = dispute_timeline.state_of(bill_id)
    since = found["events"][found["events"].index(found["letters"][-1]) + 1:]
    return next((dispute_timeline.us_day(e["occurred_at"]) for e in reversed(since) if e["kind"] == "reply"), None)


def build(bill_id: int, name: str, account: str) -> dict | None:
    """The same shape as the dispute letter. None when no letter has been sent yet."""
    first = first_letter(bill_id)
    if not first:
        return None
    with get_db() as db:
        bill = db.execute("SELECT provider_name FROM bills WHERE id = ?", (bill_id,)).fetchone()
    provider = bill["provider_name"] or "[Hospital/Provider Name]"
    sent = f"On {_readable(first['on'])} I sent you a letter {first['how']}".rstrip()
    replied_on = _last_reply(bill_id)
    answer = (f"I received your reply on {_readable(replied_on)}. It did not resolve my dispute." if replied_on
              else "I have no record of a response.")
    letter = (
        f"{_readable(dispute_timeline.today())}\n\n"
        f"{name}\n[Your Address]\n[Your Email / Phone]\n\n"
        f"Billing Department\n{provider}\n[Hospital Address]\n\n"
        f"Re: Second Request: Billing Dispute, Account: {account}\n\n"
        f"Dear {provider} Billing Department,\n\n"
        f"{sent} disputing charges on this account and asking for a written response within {config.REPLY_DAYS} days. "
        f"{answer}\n\n"
        f"Please send me, in writing:\n"
        f"  1. The status of your review.\n"
        f"  2. An explanation of each charge I disputed, with the documentation behind it.\n"
        f"  3. A corrected statement for any charge found to be in error.\n\n"
        f"Please keep collection activity on the disputed amounts on hold until you have answered.\n\n"
        f"Please respond in writing to [Your Email / Mailing Address]. If I do not hear from you, I may file a complaint "
        f"with the state and federal offices that oversee hospital billing.\n\n"
        f"Thank you for your attention to this.\n\n"
        f"Sincerely,\n\n{name}\n[Your Signature]"
    )
    disputed = dispute_timeline.build(bill_id)["disputed"]
    return {"letter": letter, "provider": provider, "service_date": None, "account_number": account,
            "total_disputed": disputed or 0, "finding_count": 0}
