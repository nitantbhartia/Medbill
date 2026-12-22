"""One way to store a bill's dates and one way to say them, however the bill prints them."""

from __future__ import annotations

from datetime import date, datetime

PRINTED = ("%Y-%m-%d", "%m/%d/%Y", "%m/%d/%y", "%m-%d-%Y", "%m-%d-%y", "%m.%d.%Y", "%B %d, %Y", "%b %d, %Y", "%Y/%m/%d")


def parse(value) -> date | None:
    text = " ".join(str(value or "").split())
    for shape in PRINTED:
        for piece in (text, text[:10]):
            try:
                found = datetime.strptime(piece, shape).date()
            except ValueError:
                continue
            if 1990 <= found.year <= date.today().year + 1:
                return found
    return None


def normalise(extracted: dict) -> dict:
    """Dates a machine can compare, in place. One we can't read stays as printed. A bill with no date of its own takes the
    first day of care on its lines."""
    days = []
    for item in extracted.get("line_items") or []:
        found = parse(item.get("date_of_service"))
        if found:
            item["date_of_service"] = found.isoformat()
            days.append(found)
    bill = parse(extracted.get("bill_date"))
    if bill:
        extracted["bill_date"] = bill.isoformat()
    elif not extracted.get("bill_date") and days:
        extracted["bill_date"] = min(days).isoformat()
    return extracted


def say(value) -> str:
    """'2026-09-14' and '09/14/2026' both read 'September 14, 2026'."""
    found = parse(value)
    return f"{found:%B} {found.day}, {found.year}" if found else str(value or "").strip()
