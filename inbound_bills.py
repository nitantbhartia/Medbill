"""B14.8: email a bill to your private BillKarma address and it appears in My bills."""

import logging
import re
import secrets

from fastapi import HTTPException

import config
import contributors
import dispute_timeline
import mobile_accounts
import reply_reader
import scan_limits
import scan_pipeline
from access_control import grant_bill_access
from db import get_db

log = logging.getLogger(__name__)
TOKEN_IN_ADDRESS = re.compile(r"bills\+([a-z0-9]{8,32})@", re.IGNORECASE)
# Words on insurer letters and statements, not hospital bills. Only a hint: the reader decides what the pages are.
INSURER_WORDS = re.compile(r"\b(denied|denial|not covered|adverse (?:benefit )?determination|explanation of benefits|\beob\b|"
                           r"claim (?:was )?(?:denied|rejected)|appeal rights|prior authori[sz]ation)\b", re.IGNORECASE)


def address_for(device_id: str) -> str:
    with get_db() as db:
        row = db.execute("SELECT inbound_token FROM mobile_devices WHERE device_id = ?", (device_id,)).fetchone()
        token = row["inbound_token"] if row else None
        if not token:
            token = secrets.token_hex(6)
            db.execute("UPDATE mobile_devices SET inbound_token = ? WHERE device_id = ?", (token, device_id))
    return f"bills+{token}@{config.INBOUND_DOMAIN}"


def token_from(addresses: list[str]) -> str | None:
    for address in addresses:
        match = TOKEN_IN_ADDRESS.search(address or "")
        if match:
            return match.group(1).lower()
    return None


def _over_daily_limit(device_id: str) -> bool:
    with get_db() as db:
        count = db.execute("SELECT COUNT(*) AS n FROM inbound_mail_log WHERE device_id = ? AND created_at >= datetime('now', '-1 day')",
                           (device_id,)).fetchone()["n"]
        if count < config.INBOUND_MAX_PER_DAY:
            db.execute("INSERT INTO inbound_mail_log (device_id) VALUES (?)", (device_id,))
    return count >= config.INBOUND_MAX_PER_DAY


def _note(device_id: str, reason: str, appeal_id: int | None = None) -> None:
    """Remember, for the app, that an email didn't become a bill. The same reason twice in a day is one note, so a flood of mail can't fill the list."""
    with get_db() as db:
        db.execute("DELETE FROM inbound_notes WHERE created_at < datetime('now', ?)", (f"-{config.INBOUND_NOTE_DAYS} days",))
        if appeal_id is None and db.execute("SELECT 1 FROM inbound_notes WHERE device_id = ? AND reason = ? AND created_at >= datetime('now', '-1 day')",
                                            (device_id, reason)).fetchone():
            return
        db.execute("INSERT INTO inbound_notes (device_id, reason, appeal_id) VALUES (?, ?, ?)", (device_id, reason, appeal_id))


def notes_for(device_id: str) -> list[dict]:
    """Newest first: what the app tells the person about emails that aren't in My bills."""
    with get_db() as db:
        rows = db.execute("SELECT id, reason, appeal_id, created_at FROM inbound_notes WHERE device_id = ? AND created_at >= datetime('now', ?) "
                          "ORDER BY id DESC", (device_id, f"-{config.INBOUND_NOTE_DAYS} days")).fetchall()
    return [{"id": row["id"], "reason": row["reason"], "appeal_id": row["appeal_id"],
             "received_on": dispute_timeline.us_day(row["created_at"]).isoformat()} for row in rows]


def dismiss_note(device_id: str, note_id: int) -> None:
    with get_db() as db:
        db.execute("DELETE FROM inbound_notes WHERE id = ? AND device_id = ?", (note_id, device_id))


def _mime(attachment: dict) -> str | None:
    """Mail programs often send a PDF as a plain file. Its name says what it is."""
    kind = attachment.get("content_type")
    if kind not in config.UPLOAD_MIME_TYPES and str(attachment.get("filename") or "").lower().endswith(".pdf"):
        return "application/pdf"
    return kind


def process(email_id: str, to_addresses: list[str]) -> str:
    """Make a bill from an email's attachments. Returns 'created', 'duplicate' (already handled), 'dropped' (unknown address), 'rate_limited' or 'no_attachment'."""
    token = token_from(to_addresses)
    with get_db() as db:
        device = db.execute("SELECT device_id, zip_code FROM mobile_devices WHERE inbound_token = ?", (token,)).fetchone() if token else None
    if not device:
        log.warning("Dropped inbound email %s: no device has that address", email_id)
        return "dropped"
    with get_db() as db:
        if not db.execute("INSERT OR IGNORE INTO inbound_emails_seen (email_id) VALUES (?)", (email_id,)).rowcount:
            return "duplicate"
    if _over_daily_limit(device["device_id"]):
        log.warning("Dropped inbound email %s: device is over %d bills a day", email_id, config.INBOUND_MAX_PER_DAY)
        _note(device["device_id"], "daily_limit")
        return "rate_limited"
    try:
        scan_limits.count_extra_read(paid=contributors.has_paid(device["device_id"]))
    except HTTPException:
        log.warning("Dropped inbound email %s: the site-wide scan ceiling is reached", email_id)
        _note(device["device_id"], "busy")
        return "rate_limited"
    try:
        email = reply_reader.fetch_inbound_email(email_id)
        wanted = [a for a in email["attachments"] if _mime(a) in config.UPLOAD_MIME_TYPES][:config.MOBILE_SCAN_MAX_PAGES]
        images = [(reply_reader.fetch_attachment(email_id, a["id"]), _mime(a)) for a in wanted]
    except RuntimeError:  # nothing was read yet, so the webhook's next try may work
        with get_db() as db:
            db.execute("DELETE FROM inbound_emails_seen WHERE email_id = ?", (email_id,))
        raise
    max_bytes = config.MAX_UPLOAD_SIZE_MB * 1024 * 1024
    images = [(data, mime) for data, mime in images if len(data) <= max_bytes]
    if not images:
        _note(device["device_id"], "too_big" if wanted else "wrong_file" if email["attachments"] else "no_attachment")
        return "no_attachment"
    appeal_id = _make_appeal(device["device_id"], images) if _looks_like_denial(email) else None
    if appeal_id:
        _note(device["device_id"], "in_appeals", appeal_id)
        return "appeal_created"
    try:
        bill_id, _, _ = scan_pipeline.run_scan(images, device["zip_code"] or "", None, None, input_kind="email")
    except ValueError:  # nothing in the attachment reads as a bill; a retry would read the same
        _note(device["device_id"], "unreadable")
        return "not_a_bill"
    except Exception:  # the email counts as seen, so it isn't read (and paid for) again: the person has to know to send it again
        _note(device["device_id"], "failed")
        raise
    grant_bill_access(device["device_id"], bill_id)
    mobile_accounts.share_bill_with_account(device["device_id"], bill_id)
    return "created"


def _looks_like_denial(email: dict) -> bool:
    return bool(INSURER_WORDS.search(f"{email.get('subject') or ''}\n{(email.get('body') or '')[:4000]}"))


def _make_appeal(device_id: str, images: list[tuple[bytes, str]]) -> int | None:
    """An insurer's denial or statement starts an appeal, when appeals are open for this device. None means read it as a bill."""
    import appeal_reader
    import device_appeals
    import feature_flags
    import mobile_appeal_routes
    import scanner
    if not feature_flags.is_on("appeals", device_id):
        return None
    try:
        found = appeal_reader.read(images, "denial_letter")
    except appeal_reader.NotInsurance:
        return None
    except (ValueError, scanner.ScannerNotConfigured):
        log.warning("Inbound denial couldn't be read; trying it as a bill")
        return None
    if found.get("document_kind") == "eob" and not found.get("denial_codes") and not found.get("amount_denied"):
        return None  # a statement with nothing denied is better read as a bill
    appeal_id = device_appeals.create(device_id, found, source="email")
    mobile_appeal_routes._keep(appeal_id, "denial", images)
    return appeal_id
