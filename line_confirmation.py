"""The user confirms or fixes the few lines a scan couldn't read clearly. Every answer is saved as a labelled example."""

from __future__ import annotations

import json
import math
import re

import analyzer
import scan_pipeline
from code_lookup import CODE_SOURCE
from db import get_db

CODE = re.compile(r"[0-9A-Z]{5}")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
ZIP = re.compile(r"\d{5}")
NUMBER_FIELDS = {"charged_amount", "insurance_paid", "insurance_adjustment", "patient_responsibility"}
EDITABLE_FIELDS = NUMBER_FIELDS | {"quantity", "cpt_code", "date_of_service"}


class InvalidConfirmation(ValueError):
    """The request names a line or value we can't accept."""


def _clean(field: str, value):
    if field in NUMBER_FIELDS | {"quantity"}:
        if isinstance(value, bool) or not isinstance(value, (int, float)) or value < 0:
            raise InvalidConfirmation("enter a number, like 2." if field == "quantity" else "enter an amount, like 1,350 or 640.50.")
        return int(value) if field == "quantity" else float(value)
    pattern = CODE if field == "cpt_code" else DATE
    if not isinstance(value, str) or not pattern.fullmatch(value.strip().upper() if field == "cpt_code" else value.strip()):
        raise InvalidConfirmation("a code is 5 letters or numbers, like 99285." if field == "cpt_code" else "enter the date as year-month-day, like 2026-10-28.")
    return value.strip().upper() if field == "cpt_code" else value.strip()


def _validated(confirmations: list[dict]) -> list[tuple[int, str, object]]:
    if not isinstance(confirmations, list) or not confirmations:
        raise InvalidConfirmation("Check at least one line first.")
    checked = []
    for entry in confirmations:
        index, field = entry.get("line_index"), entry.get("field")
        if not isinstance(index, int) or isinstance(index, bool) or index < 0:
            raise InvalidConfirmation("line_index must be a whole number")
        if field not in EDITABLE_FIELDS:
            raise InvalidConfirmation(f"{field} can't be edited")
        try:
            checked.append((index, field, _clean(field, entry.get("value"))))
        except InvalidConfirmation as exc:
            raise InvalidConfirmation(f"Line {index + 1}: {exc}") from exc  # people count lines from 1
    return checked


def apply_confirmations(bill_id: int, confirmations: list[dict]) -> None:
    """Save the confirmed values and the corrections, then re-run the analysis on the corrected lines."""
    checked = _validated(confirmations)
    with get_db() as db:
        rows = db.execute("SELECT * FROM line_items WHERE bill_id = ? ORDER BY id", (bill_id,)).fetchall()
        for index, field, value in checked:
            if index >= len(rows) or not rows[index]["needs_confirm"]:
                raise InvalidConfirmation(f"Line {index + 1} was already checked. Go back and open the bill again.")
        for index, field, value in checked:
            row = rows[index]
            from_list = row["issue_kind"] == "code_lookup" and any(c["code"] == value for c in json.loads(row["issue_choices"] or "{}").get("choices", []))
            db.execute(f"UPDATE line_items SET {field} = ?, needs_confirm = 0, code_source = COALESCE(?, code_source) WHERE id = ?",
                       (value, CODE_SOURCE if from_list else None, row["id"]))
            db.execute(
                "INSERT INTO extraction_corrections (bill_id, line_index, field, extracted_value, confirmed_value, issue_kind) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (bill_id, index, field, str(row[field]), str(value), row["issue_kind"]),
            )
    bill, extracted = scan_pipeline.rebuild_extracted(bill_id)
    analysis = analyzer.analyze_bill(extracted, bill["zip_code"] or "")
    analyzer.replace_findings_and_insurance_fields(bill_id, extracted, analysis)


SUM_TOLERANCE = 0.02  # lines this close to the printed total were read right; the confirm page uses the same 2%


def needs_review(bill_id: int) -> bool:
    """True when the browser should stop at the confirm page: the ZIP code is missing or the lines need a look."""
    with get_db() as db:
        bill = db.execute("SELECT zip_code, document_type FROM bills WHERE id = ?", (bill_id,)).fetchone()
    return not bill or bill["document_type"] in ("insurance_statement", "collection_letter") or (bill["zip_code"] or "00000") == "00000" or lines_need_review(bill_id)


def lines_need_review(bill_id: int) -> bool:
    """True when a person should check the lines: something was unclear, missing or doesn't add up."""
    with get_db() as db:
        bill = db.execute("SELECT total_charged, total_patient_owes FROM bills WHERE id = ?", (bill_id,)).fetchone()
        rows = db.execute("SELECT cpt_code, charged_amount, patient_responsibility, extraction_confidence, needs_confirm "
                          "FROM line_items WHERE bill_id = ?", (bill_id,)).fetchall()
    if not bill or not rows or not any(row["cpt_code"] for row in rows):
        return True
    if any(row["needs_confirm"] or row["extraction_confidence"] != "high" or row["charged_amount"] is None for row in rows):
        return True
    shares = [row["patient_responsibility"] for row in rows if row["patient_responsibility"] is not None]
    if bill["total_patient_owes"] is not None and shares:
        total, lines = bill["total_patient_owes"], sum(shares)
    else:
        total, lines = bill["total_charged"], sum(row["charged_amount"] for row in rows)
    return not total or abs(lines - total) / total > SUM_TOLERANCE


WEB_FIELDS = (("cpt_code", "cpt_code"), ("description", "description"), ("charged_amount", "billed_amount"),
              ("quantity", "quantity"), ("patient_responsibility", "patient_responsibility"))


def _web_value(field: str, value):
    if field in ("cpt_code", "description"):
        text = str(value or "").strip()[:500]
        return (text.upper() if field == "cpt_code" else text) or None
    if value is None:
        return 1 if field == "quantity" else None
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise InvalidConfirmation("Amounts must be numbers.")
    return max(1, int(value)) if field == "quantity" else float(value)


MAX_WEB_LINES = 400  # far above any real bill; stops one request re-checking tens of thousands of lines


def _web_lines(edited) -> list[dict]:
    """The lines from the confirm page, by stored column. A field the page didn't send isn't there."""
    if not isinstance(edited, list) or not all(isinstance(item, dict) for item in edited):
        raise InvalidConfirmation("line_items must be a list")
    if len(edited) > MAX_WEB_LINES:
        raise InvalidConfirmation(f"A bill can have at most {MAX_WEB_LINES} lines.")
    lines = []
    for item in edited:
        line = {column: _web_value(column, item[key]) for column, key in WEB_FIELDS if key in item}
        if any(line.get(key) is not None for key in ("cpt_code", "description", "charged_amount", "patient_responsibility")):
            lines.append({"id": item.get("id"), **line})
    if not lines:
        raise InvalidConfirmation("Keep at least one line on the bill.")
    return lines


def apply_web_edits(bill_id: int, edited, zip_code: str) -> None:
    """Save the confirm page's edits onto the scanned lines, then check the bill again. Dates, quantities, modifiers and the
    insurer's amounts stay with their line, because the checks need them and the page doesn't show them."""
    lines = _web_lines(edited)
    with get_db() as db:
        rows = {row["id"]: dict(row) for row in db.execute("SELECT * FROM line_items WHERE bill_id = ? ORDER BY id", (bill_id,))}
        if not db.execute("SELECT 1 FROM bills WHERE id = ?", (bill_id,)).fetchone():
            raise scan_pipeline.CannotRebuild("no such bill")
        if ZIP.fullmatch(zip_code):
            db.execute("UPDATE bills SET zip_code = ? WHERE id = ?", (zip_code, bill_id))
        order, left = list(rows), dict(rows)
        matches = [left.pop(line["id"], None) if isinstance(line["id"], int) else None for line in lines]
        for position, line in enumerate(lines):
            row = matches[position]
            if row is None and line["id"] is None and line.get("cpt_code"):  # a caller that doesn't send ids
                row = next((r for r in left.values() if r["cpt_code"] == line["cpt_code"]), None)
                if row:
                    left.pop(row["id"])
            _save_web_line(db, bill_id, row, line, order.index(row["id"]) if row else None)
        for row_id in left:
            db.execute("DELETE FROM line_items WHERE id = ?", (row_id,))
    bill, extracted = scan_pipeline.rebuild_extracted(bill_id)
    analysis = analyzer.analyze_bill(extracted, bill["zip_code"] or "00000")
    analyzer.replace_findings_and_insurance_fields(bill_id, extracted, analysis)
    with get_db() as db:
        db.execute("UPDATE bills SET status = 'analyzed' WHERE id = ?", (bill_id,))


def _save_web_line(db, bill_id: int, row: dict | None, line: dict, index: int | None) -> None:
    values = {column: value for column, value in line.items() if column != "id"}
    if row is None:
        values = {"quantity": 1, **values}
        if values.get("charged_amount") is None:
            values["charged_amount"] = values.get("patient_responsibility")
        columns = ["bill_id", *values, "extraction_confidence"]
        db.execute(f"INSERT INTO line_items ({', '.join(columns)}) VALUES ({', '.join('?' * len(columns))})",
                   (bill_id, *values.values(), "high"))
        return
    changed = {column: value for column, value in values.items() if value != (row[column] or None if column in ("cpt_code", "description") else row[column])}
    for column in changed:
        if column != "description" and changed[column] is not None:
            db.execute("INSERT INTO extraction_corrections (bill_id, line_index, field, extracted_value, confirmed_value, issue_kind) "
                       "VALUES (?, ?, ?, ?, ?, 'web_edit')", (bill_id, index, column, str(row[column]), str(changed[column])))
    if "patient_responsibility" in changed:
        changed["patient_share_estimated"] = 0  # now it's the patient's own figure
    changed.update(needs_confirm=0, extraction_confidence="high")
    db.execute(f"UPDATE line_items SET {', '.join(f'{column} = ?' for column in changed)} WHERE id = ?", (*changed.values(), row["id"]))
