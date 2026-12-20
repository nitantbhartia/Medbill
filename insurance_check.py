"""Compare what the bill asks for with what the patient's insurance statement (EOB) says they owe."""

from __future__ import annotations

import appeal_rules
import config
from db import get_db


def eob_owed(eob_data: dict) -> float | None:
    """What the statement says the patient owes: its total, or the sum of the line shares."""
    if eob_data.get("total_patient_owes") is not None:
        return float(eob_data["total_patient_owes"])
    shares = [float(item["patient_responsibility"]) for item in eob_data.get("line_items") or []
              if item.get("patient_responsibility") is not None]
    return sum(shares) if shares else None


def record(bill_id: int, eob_data: dict, bill_owed: float | None) -> None:
    """Store the result on the bill. No status when the bill has no owed amount to compare."""
    owed = eob_owed(eob_data)
    if owed is None:
        status = "unreadable"
    elif bill_owed is None:
        status = None
    else:
        status = "mismatch" if bill_owed - owed > config.EOB_MATCH_TOLERANCE_DOLLARS else "match"
    with get_db() as db:
        db.execute("UPDATE bills SET eob_patient_owes = ?, eob_date = ?, eob_status = ? WHERE id = ?",
                   (owed, eob_data.get("bill_date"), status, bill_id))


def appealable_denial_code(*documents: dict | None) -> str | None:
    """The first code on a statement line that is a decision the plan made and the patient can appeal, like CO-50 or
    PR-204, as "CO-50". Cost sharing (PR-1), the network discount (CO-45) and claim paperwork the provider fixes don't count."""
    found = appealable_denial(*documents)
    return found[0] if found else None


def appealable_denial(*documents: dict | None) -> tuple[str, dict] | None:
    """The appealable code, as appealable_denial_code gives it, and the statement line it was printed on."""
    for document in documents:
        for line in (document or {}).get("line_items") or []:
            codes = line.get("adjustment_codes")
            for raw in codes if isinstance(codes, list) else []:
                match = appeal_rules.CODE.fullmatch("-".join(str(raw).upper().split()))
                if not match:
                    continue
                category = appeal_rules.CODE_CATEGORY.get(match[2])
                if category and appeal_rules.result_for(category, "post_service") == "appeal":
                    return (f"{match[1]}-{match[2]}" if match[1] else match[2]), line
    return None


def _amount(value) -> float | None:
    try:
        return round(float(value), 2) if value is not None and float(value) > 0 else None
    except (TypeError, ValueError):
        return None


def record_denial(bill_id: int, *documents: dict | None) -> None:
    """Keep the appealable denial code the bill or its statement shows, and the line it was on, so the results page
    can point to Appeals and an appeal started from the bill names the denied service."""
    found = appealable_denial(*documents)
    code, line = found if found else (None, {})
    amount = _amount(line.get("patient_responsibility")) or _amount(line.get("charged_amount"))
    description = str(line.get("description") or "").strip()[:160] or None
    with get_db() as db:
        db.execute("UPDATE bills SET eob_denial_code = ?, eob_denial_service = ?, eob_denial_cpt = ?, eob_denial_amount = ?, "
                   "eob_denial_date = ? WHERE id = ?",
                   (code, description, str(line.get("cpt_code") or "")[:12] or None, amount,
                    str(line.get("date_of_service") or "")[:10] or None, bill_id))


def view(bill: dict) -> dict | None:
    """The insurance_check object for BillView: null, match, mismatch or unreadable."""
    status = bill.get("eob_status")
    if not status:
        return None
    if status != "mismatch":
        return {"status": status}
    bill_owed = float(bill.get("total_patient_owes") or 0)
    eob_owed = float(bill["eob_patient_owes"])
    return {"status": "mismatch", "eob_owed": eob_owed, "bill_owed": bill_owed,
            "difference": round(bill_owed - eob_owed, 2), "eob_date": bill.get("eob_date")}
