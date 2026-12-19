"""Partner referral codes: validate them, and count scans per code for ops."""

import re

import config
from db import get_db

_REFERRAL_RE = re.compile(config.REFERRAL_CODE_PATTERN)
_PARTNER_RE = re.compile(config.PARTNER_REF_PATTERN)


def valid_referral(raw: str | None) -> str | None:
    if raw and _REFERRAL_RE.fullmatch(raw):
        return raw
    return None


def valid_partner_ref(raw: str | None) -> str | None:
    """A partner's code as typed or carried on a link, lowercased, or None when it isn't one."""
    code = (raw or "").strip().lower()
    return code if _PARTNER_RE.fullmatch(code) else None


def partner_appeal_counts() -> list[dict]:
    """Denial checks started on the website per partner code. The code is the only thing kept about where a case came from."""
    with get_db() as db:
        rows = db.execute(
            "SELECT referral_code, COUNT(*) AS appeals, SUM(unlocked_at IS NOT NULL) AS bought FROM device_appeals "
            "WHERE referral_code IS NOT NULL AND created_at >= datetime('now', ?) "
            "GROUP BY referral_code ORDER BY appeals DESC, referral_code",
            (f"-{config.PARTNER_REPORT_DAYS} days",),
        ).fetchall()
    return [dict(row) for row in rows]


def partner_scan_counts() -> list[dict]:
    with get_db() as db:
        rows = db.execute(
            "SELECT referral_code, COUNT(*) AS scans FROM bills "
            "WHERE referral_code IS NOT NULL AND created_at >= datetime('now', ?) "
            "GROUP BY referral_code ORDER BY scans DESC, referral_code",
            (f"-{config.PARTNER_REPORT_DAYS} days",),
        ).fetchall()
    return [dict(row) for row in rows]
