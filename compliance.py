"""Compliance helpers: consent logs, audit logs, PHI minimization, export/delete controls."""

from __future__ import annotations

import json
import logging
import os
from datetime import datetime, timedelta

import mail_orders
import config
from db import get_db

log = logging.getLogger(__name__)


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
    "DELETE FROM assistance_decisions WHERE bill_id = ?",
    "DELETE FROM settlement_results WHERE bill_id = ?",
    # A billing office's phone confirmation is about the office, so it stays without the bill; the rest goes with it.
    "DELETE FROM billing_address_reports WHERE bill_id = ? AND source != 'call'",
    "UPDATE billing_address_reports SET bill_id = NULL WHERE bill_id = ?",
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
        owner = db.execute("SELECT user_id FROM bills WHERE id = ?", (bill_id,)).fetchone()
        for statement in DELETE_BILL_ROWS:
            db.execute(statement, (bill_id,))
        if owner and owner["user_id"]:  # the email address goes with the last bill, unless it is a login
            db.execute("UPDATE users SET email = NULL, zip_code = NULL, state = NULL WHERE id = ? AND password_hash IS NULL "
                       "AND NOT EXISTS (SELECT 1 FROM bills WHERE user_id = users.id)", (owner["user_id"],))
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
    deleted += device_appeals.purge_old(max(days, config.APPEAL_KEEP_FILES_DAYS))
    return deleted + _purge_other_records(cutoff)


def _unlink(path: str | None) -> None:
    if not path:
        return
    try:
        os.remove(path)
    except FileNotFoundError:
        pass
    except OSError as exc:
        log.error("Couldn't delete an old upload: %s", type(exc).__name__)


def _purge_other_records(cutoff: str) -> int:
    """Concierge appeals, household uploads and debt letters hold names, member IDs and addresses. They go after the same
    year as bills, and sooner when nothing came of them: an unpaid appeal case or a debt letter nobody mailed after 30 days."""
    unpaid_cutoff = (datetime.utcnow() - timedelta(days=config.UNPAID_RECORD_DAYS)).strftime("%Y-%m-%d %H:%M:%S")
    removed = 0
    with get_db() as db:
        cases = db.execute("SELECT id, denial_letter_path FROM appeal_cases WHERE created_at < ? "
                           "OR (status = 'awaiting_payment' AND created_at < ?)", (cutoff, unpaid_cutoff)).fetchall()
        documents = db.execute("SELECT id, file_path FROM household_documents WHERE created_at < ? ORDER BY eob_document_id IS NULL",
                               (cutoff,)).fetchall()
    for case in cases:
        with get_db() as db:
            db.execute("DELETE FROM appeal_cases WHERE id = ?", (case["id"],))
        _unlink(case["denial_letter_path"])
        removed += 1
    for document in documents:
        with get_db() as db:
            db.execute("UPDATE household_documents SET eob_document_id = NULL WHERE eob_document_id = ?", (document["id"],))
            db.execute("UPDATE concierge_requests SET document_id = NULL WHERE document_id = ?", (document["id"],))
            db.execute("DELETE FROM household_documents WHERE id = ?", (document["id"],))
        _unlink(document["file_path"])
        removed += 1
    with get_db() as db:
        removed += db.execute("DELETE FROM debt_letters WHERE created_at < ? OR (status = 'generated' AND created_at < ?)",
                              (cutoff, unpaid_cutoff)).rowcount
        for table in ("itemized_requests", "tool_leads"):  # an email address left for one reminder or one download
            removed += db.execute(f"DELETE FROM {table} WHERE created_at < ?", (cutoff,)).rowcount
        db.execute("DELETE FROM ops_sessions WHERE expires_at <= CURRENT_TIMESTAMP")
    return removed
