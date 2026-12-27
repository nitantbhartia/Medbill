"""Ceilings on what a stranger can make us pay for: Lob address lookups, AI calls and emails.
Devices are free to register and network addresses can be faked, so each kind has a site-wide ceiling for any 24 hours.

Address lookups are charged before the person has paid us, so they are counted in the database and a restart doesn't reset them.
AI calls and emails already have limits where they start; here they are counted in memory, as a backstop."""

from __future__ import annotations

import logging
import threading
import time
from collections import deque

from fastapi import HTTPException

import config
import email_service
from db import get_db

log = logging.getLogger(__name__)
TOTAL_KEY = "lob-total"
DAY_SECONDS = 86_400
_lock = threading.Lock()
_recent: dict[str, deque] = {}


def count_lookup(device_id: str, address: str, paid: bool = True) -> None:
    """Count one Lob address lookup, or refuse it before Lob is called. Someone who hasn't paid for anything shares a
    smaller ceiling, so part of the day's lookups is always left for paying customers."""
    limits = {f"lob-device:{device_id}": config.MAIL_LOOKUPS_PER_DEVICE, f"lob-ip:{address}": config.MAIL_LOOKUPS_PER_IP}
    if not paid:
        limits["lob-unpaid-total"] = config.MAIL_LOOKUPS_UNPAID_TOTAL
    with get_db() as db:
        db.execute("BEGIN IMMEDIATE")  # requests at the same moment must not slip past a limit together
        for key, limit in limits.items():
            if _count(db, key) >= limit:
                if key == "lob-unpaid-total":
                    raise HTTPException(503, "We can't check addresses right now. Please try again later.")
                raise HTTPException(429, "Too many address checks today. Please try again tomorrow.")
        total = _count(db, TOTAL_KEY)
        if total >= config.MAIL_LOOKUPS_TOTAL:
            raise HTTPException(503, "We can't check addresses right now. Please try again later.")
        db.executemany("INSERT INTO scan_attempts (key) VALUES (?)", [(key,) for key in (*limits, TOTAL_KEY)])
    if total + 1 == config.MAIL_LOOKUPS_TOTAL:
        _tell_the_team("address lookups", "MAIL_LOOKUPS_TOTAL", config.MAIL_LOOKUPS_TOTAL)


def count_sms_code() -> None:
    """Twilio charges for each verification code. Devices and addresses are free to fake, so all of them share a ceiling."""
    with get_db() as db:
        db.execute("BEGIN IMMEDIATE")
        total = _count(db, "sms-total")
        if total >= config.SMS_CODES_TOTAL_PER_DAY:
            raise HTTPException(503, "We can't send codes right now. Please try again later.")
        db.execute("INSERT INTO scan_attempts (key) VALUES ('sms-total')")
    if total + 1 == config.SMS_CODES_TOTAL_PER_DAY:
        _tell_the_team("SMS codes", "SMS_CODES_TOTAL_PER_DAY", config.SMS_CODES_TOTAL_PER_DAY)


def _count(db, key: str) -> int:
    return db.execute("SELECT COUNT(*) FROM scan_attempts WHERE key = ? AND created_at >= datetime('now', '-1 day')", (key,)).fetchone()[0]


def _take(kind: str, limit: int) -> int:
    """Count one use. Returns how many there have been in 24 hours, or 0 when the ceiling was already reached."""
    now = time.monotonic()
    with _lock:
        uses = _recent.setdefault(kind, deque())
        while uses and now - uses[0] > DAY_SECONDS:
            uses.popleft()
        if len(uses) >= limit:
            return 0
        uses.append(now)
        return len(uses)


def count_ai_read() -> None:
    """One AI call that reads a document."""
    _count_ai("AI document reads", "AI_READS_PER_DAY", config.AI_READS_PER_DAY)


def count_ai_text() -> None:
    """One AI call that writes text. Counted apart, so a busy chat can't stop people's bills from being read."""
    _count_ai("AI text calls", "AI_TEXTS_PER_DAY", config.AI_TEXTS_PER_DAY)


def _count_ai(kind: str, setting: str, limit: int) -> None:
    used = _take(kind, limit)
    if not used:
        raise HTTPException(503, "We're very busy right now. Please try again in a few hours.")
    if used == limit:
        _tell_the_team(kind, setting, limit)


def count_email() -> None:
    """send_email promises a RuntimeError when an email can't go out."""
    if not _take("emails", config.EMAILS_PER_DAY):
        log.error("Email ceiling reached (%s in 24h); raise EMAILS_PER_DAY if these are real", config.EMAILS_PER_DAY)
        raise RuntimeError("Daily email limit reached")


def free_report_email_allowed() -> bool:
    """Reports nobody paid for can't use up the emails that receipts and paid links need."""
    return bool(_take("free report emails", config.FREE_REPORT_EMAILS_PER_DAY))


def _tell_the_team(what: str, setting: str, limit: int) -> None:
    log.error("Spending ceiling reached: %s %s in 24h", limit, what)
    if not config.OPS_NOTIFY_EMAIL:
        return
    try:
        email_service.send_email(config.OPS_NOTIFY_EMAIL, f"[BillKarma] Daily limit reached: {what}",
                                 f"<p>{limit} {what} in 24 hours. More are refused until this clears. "
                                 f"If these are real customers, raise {setting}.</p>")
    except Exception:  # the call being counted is fine
        log.exception("Could not send the spending alert")
