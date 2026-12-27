"""A bill's charges against the cash prices the same hospital posts in its standard charges file.

Federal price transparency rules (45 CFR Part 180) make hospitals publish a discounted cash price for each
service. When the patient is asked to pay more than that for a line, the hospital's own file is the evidence.
"""

from __future__ import annotations

from analyzer import find_hospital_match, get_bill_results
from db import get_db
from hospital_seo import _display_name

# A line has to be at least this far above the posted price to count: rounding and small fees aren't worth a letter.
MIN_GAP = 10.0
# Drug codes and lines with many units are priced per dose or per unit in ways a price file can't be matched on.
MAX_UNITS = 10


def _code(raw: str | None) -> str | None:
    code = (raw or "").strip().upper()[:5]
    if len(code) != 5 or not code[:4].isalnum() or code.startswith("J"):
        return None
    return code


def posted_price(facility_id: str, code: str) -> dict | None:
    """The newest posted price row for one code at one hospital, preferring rows with a cash price."""
    with get_db() as db:
        row = db.execute(
            "SELECT cash_price, gross_charge, min_negotiated_rate, data_year, source_url, source_updated_on, set_aside_gross "
            "FROM hospital_prices WHERE facility_id = ? AND cpt_code = ? "
            "ORDER BY (cash_price IS NULL OR cash_price <= 0), data_year DESC LIMIT 1",
            (facility_id, code),
        ).fetchone()
        if row and row["cash_price"]:
            return dict(row)
        other = db.execute(
            "SELECT cash_price, gross_charge, min_negotiated_rate, data_year, NULL AS source_url, NULL AS source_updated_on "
            "FROM procedure_prices WHERE facility_id = ? AND cpt_code = ? "
            "ORDER BY (cash_price IS NULL OR cash_price <= 0), data_year DESC LIMIT 1",
            (facility_id, code),
        ).fetchone()
        if other and other["cash_price"]:
            return dict(other)
        if row and row["set_aside_gross"]:  # we doubted this hospital's price for this code, and the full list repeats it
            return dict(row)
        listed = db.execute(
            "SELECT p.cash AS cash_price, COALESCE(p.gross_high, p.gross) AS gross_charge, p.insurer_low AS min_negotiated_rate, "
            "CAST(substr(f.updated_on, 1, 4) AS INTEGER) AS data_year, f.source_url, f.updated_on AS source_updated_on "
            "FROM price_list p JOIN price_list_files f ON f.facility_id = p.facility_id "
            "WHERE p.facility_id = ? AND p.cpt_code = ? AND p.cash > 0 AND f.updated_on <= date('now')", (facility_id, code)).fetchone()
        return dict(listed) if listed else dict(row) if row else None


def _money(value) -> float | None:
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    return round(number, 2) if number > 0 else None


def _has_share(item: dict) -> bool:
    """The patient's share when the bill shows one, even $0: a line insurance covered isn't theirs to pay.
    A share we worked out ourselves is not on the bill, so it can't be quoted back to the hospital."""
    return item.get("patient_responsibility") is not None and not item.get("patient_share_estimated")


def asked_for(item: dict, bill: dict) -> float | None:
    """What the patient is asked to pay for one line, or None when the bill doesn't say."""
    if _has_share(item):
        return _money(item.get("patient_responsibility"))
    owed_total, charged_total = _money(bill.get("total_patient_owes")), _money(bill.get("total_charged"))
    # An insured person isn't asked to pay the full charges, so without a balance the bill doesn't say what they're asked for.
    if not owed_total and (bill.get("insurer_name") or "").strip():
        return None
    # Someone who owes less than the charges isn't asked to pay any line in full, and the bill doesn't say how much of each.
    full_charge = not owed_total or not charged_total or owed_total >= charged_total * 0.99
    return _money(item.get("charged_amount")) if full_charge else None


def compare(bill_id: int) -> dict | None:
    """Every coded line the hospital posts a cash price for, with what the patient is asked to pay for it."""
    results = get_bill_results(bill_id)
    if not results:
        return None
    bill = results["bill"]
    return compare_lines(results, find_hospital_match(bill.get("provider_name") or "", bill.get("zip_code")))


def compare_lines(results: dict, match: dict | None) -> dict:
    """The same comparison for a bill that isn't saved: {"bill", "line_items"} and the hospital it came from."""
    bill = results["bill"]
    base = {"hospital": None, "lines": [], "matched": 0, "asked_total": 0.0, "cash_total": 0.0, "savings": 0.0,
            "data_year": None, "source_url": None, "source_updated_on": None}
    if not match:
        return base
    base["hospital"] = {"facility_id": match["facility_id"], "name": _display_name(match.get("name"), match["facility_id"]), "city": match.get("city"),
                        "state": match.get("state"), "phone": match.get("phone")}
    # Nothing left to pay means nothing to save, whatever the lines were charged at.
    if bill.get("total_patient_owes") is not None and float(bill["total_patient_owes"]) <= 0:
        return base
    lines = []
    owed_total = _money(bill.get("total_patient_owes"))
    for item in results["line_items"]:
        code = _code(item.get("cpt_code"))
        units = int(item.get("quantity") or 1)
        if not code or units < 1 or units > MAX_UNITS:
            continue
        charged = _money(item.get("charged_amount"))
        has_share = _has_share(item)
        asked = asked_for(item, bill)
        if not asked:
            continue
        posted = posted_price(match["facility_id"], code)
        if not posted or not _money(posted.get("cash_price")):
            continue
        cash = round(float(posted["cash_price"]) * units, 2)
        listed = _money(posted.get("gross_charge"))
        list_total = round(listed * units, 2) if listed else None
        gap = round(asked - cash, 2)
        lines.append({
            "line_id": item["id"], "code": code, "description": item.get("description"),
            "date": item.get("date_of_service"), "units": units,
            "charged": charged, "asked": asked, "asked_is_owed": has_share,
            "cash_price": cash, "list_price": list_total,
            "above_list": bool(charged and list_total and charged > list_total * 1.01),
            "gap": gap if gap >= MIN_GAP else 0.0,
            "data_year": posted.get("data_year"), "source_url": posted.get("source_url"),
            "source_updated_on": posted.get("source_updated_on"),
        })
    lines.sort(key=lambda line: line["gap"], reverse=True)
    over = [line for line in lines if line["gap"] > 0]
    sources = [line for line in lines if line["source_url"]]
    base.update({
        "lines": lines, "matched": len(lines), "over": len(over),
        "asked_total": round(sum(line["asked"] for line in over), 2),
        "cash_total": round(sum(line["cash_price"] for line in over), 2),
        "savings": round(min(sum(line["gap"] for line in over), owed_total or float("inf")), 2),  # never more than they owe
        "data_year": max((line["data_year"] for line in lines if line["data_year"]), default=None),
        "source_url": sources[0]["source_url"] if sources else None,
        "source_updated_on": sources[0]["source_updated_on"] if sources else None,
    })
    return base


def view(bill_id: int, unlocked: bool) -> dict | None:
    """What the app and the results page show. Locked, the totals and the biggest gap are free; the other lines stay hidden."""
    found = compare(bill_id)
    if found is None:
        return None
    for line in found["lines"]:
        line.pop("line_id", None)
    over = [line for line in found["lines"] if line["gap"] > 0]
    found["locked"] = not unlocked
    if unlocked:
        found["hidden"] = 0
    else:
        found["hidden"] = max(len(over) - 1, 0)
        found["lines"] = over[:1]
    return found


def letter(found: dict) -> str:
    """Asks the hospital to bill at its own cash prices. The iPhone app writes the same letter (OwnPrice.swift)."""
    from dispute_timeline import today
    from dispute_workflow import _readable_date
    over = [line for line in found["lines"] if line["gap"] > 0]
    charges = []
    for line in over:
        units = f" ({line['units']} units)" if line["units"] > 1 else ""
        when = f" on {_readable_date(line['date'])}" if line["date"] else ""
        charges.append(f"- {line['code']} {(line['description'] or '').strip()}".rstrip() + f"{units}{when}: I am asked to pay ${line['asked']:,.2f}. "
                       f"Your posted cash price is ${line['cash_price']:,.2f}.")
    return "\n".join([
        _readable_date(today().isoformat()), "", f"To: Patient Financial Services, {found['hospital']['name']}",
        "Re: Request to bill at your posted cash prices (account [Account Number])", "", "Dear Billing Department,", "",
        "Federal price transparency rules (45 CFR Part 180) require your hospital to publish its standard charges, including a discounted cash price "
        "for each service. Your published file lists a cash price lower than what I am being asked to pay for these services:", "", *charges, "",
        f"Please adjust my balance for these services to your posted cash prices, ${found['cash_total']:,.2f} in place of ${found['asked_total']:,.2f}, "
        "and send me a corrected statement.", "",
        "If you cannot, please tell me in writing why your posted price does not apply to my care. Please also hold this account from collections "
        "while you review this request.", "", "Thank you.", "", "Sincerely,", "[Your Name]"])
