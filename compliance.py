"""Compliance helpers: consent logs, audit logs, PHI minimization, export/delete controls."""

from __future__ import annotations

import json
from datetime import datetime, timedelta

import mail_orders
import config
from db import get_db


def scrub_extracted_data(extracted: dict) -> dict:
    """Remove or mask high-risk identifiers before persistence."""
    cleaned = dict(extracted)
    # Do not persist full patient name by default.
    cleaned["patient_name"] = None
    acct = cleaned.get("account_number")
    if acct and isinstance(acct, str):
        stripped = acct.strip()
        cleaned["account_number"] = f"***{stripped[-4:]}" if len(stripped) > 4 else "***"
    return cleaned


def record_consent(
    user_id: int | None,
    bill_id: int | None,
    consent_type: str,
    consent_version: str,
    ip_address: str = "",
    user_agent: str = "",
) -> int:
    with get_db() as db:
        cur = db.execute(
            "INSERT INTO consent_logs (user_id, bill_id, consent_type, consent_version, ip_address, user_agent) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (user_id, bill_id, consent_type, consent_version, ip_address, user_agent),
        )
        return cur.lastrowid


def log_audit(
    action: str,
    resource_type: str,
    resource_id: str = "",
    user_id: int | None = None,
    bill_id: int | None = None,
    metadata: dict | None = None,
) -> int:
    with get_db() as db:
        cur = db.execute(
            "INSERT INTO audit_logs (user_id, bill_id, action, resource_type, resource_id, metadata) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (user_id, bill_id, action, resource_type, resource_id, json.dumps(metadata or {})),
        )
        return cur.lastrowid


def export_bill_data(bill_id: int) -> dict | None:
    with get_db() as db:
        bill = db.execute("SELECT * FROM bills WHERE id = ?", (bill_id,)).fetchone()
        if not bill:
            return None
        line_items = db.execute("SELECT * FROM line_items WHERE bill_id = ?", (bill_id,)).fetchall()
        findings = db.execute("SELECT * FROM findings WHERE bill_id = ?", (bill_id,)).fetchall()
        outcomes = db.execute("SELECT * FROM dispute_outcomes WHERE bill_id = ?", (bill_id,)).fetchall()
        neg = db.execute("SELECT * FROM negotiations WHERE bill_id = ?", (bill_id,)).fetchall()
        consents = db.execute("SELECT * FROM consent_logs WHERE bill_id = ?", (bill_id,)).fetchall()

    return {
        "exported_at": datetime.utcnow().isoformat(),
        "bill": dict(bill),
        "line_items": [dict(x) for x in line_items],
        "findings": [dict(x) for x in findings],
        "outcomes": [dict(x) for x in outcomes],
        "negotiations": [dict(x) for x in neg],
        "consents": [dict(x) for x in consents],
    }


# Every row that points at a bill, children before parents. tests/test_bill_deletion.py fails if a new table is missing.
_CASES = "SELECT id FROM dispute_cases WHERE bill_id = ?"
DELETE_BILL_ROWS = (
    "DELETE FROM dispute_replies WHERE case_id IN (" + _CASES + ")",
    "DELETE FROM followup_queue WHERE case_id IN (" + _CASES + ")",
    "DELETE FROM dispute_cases WHERE bill_id = ?",
    "DELETE FROM dispute_payments WHERE bill_id = ?",
    "DELETE FROM esign_records WHERE bill_id = ?",
    "DELETE FROM dispute_claim_events WHERE claim_id IN (SELECT id FROM dispute_claims WHERE bill_id = ?)",
    "DELETE FROM dispute_claims WHERE bill_id = ?",
    "DELETE FROM negotiation_messages WHERE negotiation_id IN (SELECT id FROM negotiations WHERE bill_id = ?)",
    "DELETE FROM negotiations WHERE bill_id = ?",
    "DELETE FROM dispute_outcomes WHERE bill_id = ?",
    "DELETE FROM extraction_corrections WHERE bill_id = ?",
    "DELETE FROM hold_call_events WHERE call_id IN (SELECT id FROM hold_calls WHERE bill_id = ?)",
    "DELETE FROM hold_calls WHERE bill_id = ?",
    "DELETE FROM public_stories WHERE bill_id = ?",
    "DELETE FROM bill_notices WHERE bill_id = ?",
    "DELETE FROM shadow_findings WHERE bill_id = ?",
    "DELETE FROM findings WHERE bill_id = ?",
    "DELETE FROM line_items WHERE bill_id = ?",
    "DELETE FROM consent_logs WHERE bill_id = ?",
    "DELETE FROM audit_logs WHERE bill_id = ?",
    "DELETE FROM evidence_uploads WHERE bill_id = ?",
    "INSERT OR IGNORE INTO spent_purchases (purchase_key) SELECT stripe_session_id FROM report_unlocks "
    "WHERE bill_id = ? AND stripe_session_id LIKE 'iap:%'",
    "DELETE FROM report_unlocks WHERE bill_id = ?",
    "DELETE FROM report_links WHERE bill_id = ?",
    "DELETE FROM bill_access_sessions WHERE bill_id = ?",
    # An organization's case is its own record, so it stays without the bill.
    "UPDATE advocacy_cases SET bill_id = NULL WHERE bill_id = ?",
    "DELETE FROM bills WHERE id = ?",
)


def delete_bill_data(bill_id: int) -> bool:
    """Remove a bill and every row that points at it, including access and purchase records. All of it or none of it:
    if a step fails, the bill stays in the user's list so they can try again."""
    mail_orders.forget_bill(bill_id)  # talks to the printer, so it can't be part of the transaction
    with get_db() as db:
        if not db.execute("SELECT id FROM bills WHERE id = ?", (bill_id,)).fetchone():
            return False
        for statement in DELETE_BILL_ROWS:
            db.execute(statement, (bill_id,))
    return True


def purge_old_data(days: int = 365) -> int:
    cutoff = (datetime.utcnow() - timedelta(days=days)).strftime("%Y-%m-%d %H:%M:%S")
    with get_db() as db:
        old_ids = [
            row["id"]
            for row in db.execute(
                "SELECT id FROM bills WHERE created_at < ?",
                (cutoff,),
            ).fetchall()
        ]
    deleted = 0
    for bill_id in old_ids:
        if delete_bill_data(bill_id):
            deleted += 1
    import device_appeals
    return deleted + device_appeals.purge_old(max(days, config.APPEAL_KEEP_FILES_DAYS))
