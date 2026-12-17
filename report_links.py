"""A private link that opens one paid report on any device. Without it, a buyer who pays inside TikTok's or Instagram's
browser, or who clears cookies, could never get back to what they bought."""

from __future__ import annotations

import hashlib
import logging
import secrets

import config
import email_service
from db import get_db

log = logging.getLogger(__name__)


def _hash(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


def create(bill_id: int) -> str:
    """A new link to this bill. Only its hash is stored, so the database alone can't open anyone's report."""
    token = secrets.token_urlsafe(32)
    with get_db() as db:
        db.execute("INSERT INTO report_links (token_hash, bill_id) VALUES (?, ?)", (_hash(token), bill_id))
    return f"{config.APP_URL.rstrip('/')}/my-report/{token}"


def bill_for(token: str) -> int | None:
    with get_db() as db:
        row = db.execute("SELECT bill_id FROM report_links WHERE token_hash = ?", (_hash(token),)).fetchone()
    return row["bill_id"] if row else None


def email_buyer(bill_id: int) -> None:
    """Send the buyer their link. The email names no hospital, amount or treatment."""
    with get_db() as db:
        row = db.execute("SELECT patient_email FROM report_unlocks WHERE bill_id = ? AND status = 'paid' "
                         "AND patient_email IS NOT NULL ORDER BY id DESC LIMIT 1", (bill_id,)).fetchone()
    if not row:
        return
    link = create(bill_id)
    html = (
        "<p>Thanks for buying a BillKarma report.</p>"
        f"<p><a href=\"{link}\">Open your report</a></p>"
        "<p>It has every flagged charge, your dispute letter and the phone script. This link is private: anyone who has it can "
        "open your report, so keep this email to yourself.</p>"
        "<p>Questions? Reply to this email or write to support@billkarma.app.</p>"
    )
    text = f"Thanks for buying a BillKarma report.\n\nOpen your report: {link}\n\nThis link is private: anyone who has it can open your report."
    try:
        email_service.send_email(row["patient_email"], "Your BillKarma report", html, text)
    except Exception as exc:  # the payment went through; a failed email must never undo or hide that
        log.error("Could not email the report link for bill %s: %s", bill_id, exc)
