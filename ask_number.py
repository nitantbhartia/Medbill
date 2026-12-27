"""The one number to ask the hospital for: what the bill asks for now, less what the hospital's own records don't support.

Two things bring it down, and each charge comes down once: a repeat of the same charge comes off, and any other charge above
the hospital's own posted cash price comes down to that price. Medicare comparisons are left out, because hospitals rarely
agree to them. It is a number to ask for, never a promise."""

from __future__ import annotations

import own_price
from analyzer import get_bill_results


def _repeats(results: dict) -> set[int]:
    """Lines that repeat an earlier one, where the bill check was sure enough to call it billed more than once."""
    sure = set()
    for finding in results.get("findings") or []:
        if finding.get("finding_type") == "duplicate_charge" and finding.get("severity") in ("high", "medium"):
            line = (finding.get("parsed_details") or {}).get("line_item") or {}
            sure.add((line.get("cpt_code"), line.get("date_of_service"), line.get("quantity"), line.get("charged_amount")))
    seen, repeats = set(), set()
    for item in results["line_items"]:
        key = (item.get("cpt_code"), item.get("date_of_service"), item.get("quantity"), item.get("charged_amount"))
        if key in sure and key in seen:
            repeats.add(item["id"])
        seen.add(key)
    return repeats


def build(bill_id: int) -> dict | None:
    """The number and where it comes from. None unless the hospital's own cash prices are part of the reason."""
    results = get_bill_results(bill_id)
    return work_out(results, own_price.compare(bill_id)) if results else None


def work_out(results: dict, prices: dict | None) -> dict | None:
    if not prices or not prices.get("over"):
        return None
    bill = results["bill"]
    now = own_price._money(bill.get("total_patient_owes")) or own_price._money(bill.get("total_charged"))
    asked = {item["id"]: own_price.asked_for(item, bill) for item in results["line_items"]}
    # When the lines add up to more than the total, something was misread and a number built on them can't be trusted.
    if not now or sum(amount or 0 for amount in asked.values()) > now * 1.01:
        return None
    repeats = {line_id for line_id in _repeats(results) if asked.get(line_id)}
    lower = [line for line in prices["lines"] if line["gap"] > 0 and line["line_id"] not in repeats]
    repeated = [item for item in results["line_items"] if item["id"] in repeats]
    cash_off = round(sum(line["gap"] for line in lower), 2)
    repeat_off = round(sum(asked[line_id] for line_id in repeats), 2)
    number = round(now - cash_off - repeat_off, 2)
    if not lower or number <= 0:
        return None
    return {"now": now, "number": number, "less": round(now - number, 2),
            "cash_off": cash_off, "cash_lines": lower, "repeat_off": repeat_off,
            "repeat_lines": [{"code": i.get("cpt_code"), "description": i.get("description"), "date": i.get("date_of_service"),
                              "asked": asked[i["id"]]} for i in repeated],
            "hospital": prices["hospital"], "source_url": prices["source_url"], "source_updated_on": prices["source_updated_on"]}


def letter(found: dict) -> str:
    """One letter that asks for the number and shows how it was reached."""
    from dispute_timeline import today
    from dispute_workflow import _readable_date

    def named(line: dict) -> str:
        when = f" on {_readable_date(line['date'])}" if line.get("date") else ""
        units = f" ({line['units']} units)" if line.get("units", 1) > 1 else ""
        return f"- {line['code'] or ''} {(line['description'] or '').strip()}".rstrip() + units + when

    text = [_readable_date(today().isoformat()), "", f"To: Patient Financial Services, {found['hospital']['name']}",
            "Re: Request for a corrected balance (account [Account Number])", "", "Dear Billing Department,", "",
            f"My balance is ${found['now']:,.2f}. I am asking you to correct it to ${found['number']:,.2f}, for the reasons below.", ""]
    if found["repeat_lines"]:
        text += ["These charges appear more than once for the same service on the same day. Please remove the repeat, or send me the record that shows it was done again:", "",
                 *[f"{named(line)}: ${line['asked']:,.2f}" for line in found["repeat_lines"]], ""]
    text += ["Federal price transparency rules (45 CFR Part 180) require your hospital to publish its standard charges, including a discounted cash price. "
             "Your published file lists a lower cash price than I am being asked to pay for these services:", "",
             *[f"{named(line)}: I am asked to pay ${line['asked']:,.2f}. Your posted cash price is ${line['cash_price']:,.2f}." for line in found["cash_lines"]], "",
             "If you cannot make this correction, please tell me in writing why. Please also send me your financial assistance policy and application, "
             "and hold this account from collections while you review this request.", "", "Thank you.", "", "Sincerely,", "[Your Name]"]
    return "\n".join(text)


def say(found: dict) -> str:
    """What to say on the phone, in the order the letter makes the same points."""
    said = [f"My balance is ${found['now']:,.2f}. I'm asking you to correct it to ${found['number']:,.2f}."]
    if found["repeat_lines"]:
        said.append("One charge appears more than once for the same day." if len(found["repeat_lines"]) == 1 else f"{len(found['repeat_lines'])} charges are repeats of others on the same day.")
    said.append("Your own price file lists a lower cash price for " + ("one of these services." if len(found["cash_lines"]) == 1 else f"{len(found['cash_lines'])} of these services."))
    said.append("Can you bill me at your posted cash price?")
    return f'"{" ".join(said)}"\n\nIf they say cash prices are only for people without insurance, ask: "Which price applies to me, and can you send me that in writing?"\nIf money is tight, ask: "Before I pay anything, can you send me your financial assistance application?"'


def view(bill_id: int, unlocked: bool) -> dict | None:
    """What the results page shows. The number and its reasons are free; the charges and the letter come with the report."""
    found = build(bill_id)
    if not found:
        return None
    found["cash_count"], found["repeat_count"] = len(found["cash_lines"]), len(found["repeat_lines"])
    if unlocked:
        found["letter"] = letter(found)
    else:
        found["cash_lines"], found["repeat_lines"] = [], []
    return found
