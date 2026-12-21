"""Whose reports count toward a hospital's or collector's public numbers.

Registering a phone is free, so anyone could script many of them. Settlement and assistance results count only from a
phone that has paid us for something (a report, Plus, or a mailed letter): cheap to check, and costly to fake at scale."""

from __future__ import annotations

from db import get_db


def has_paid(device_id: str | None) -> bool:
    if not device_id:
        return False
    with get_db() as db:
        if db.execute("SELECT 1 FROM report_unlocks u JOIN bill_access_sessions s ON s.bill_id = u.bill_id "
                      "WHERE s.session_id = ? AND u.status = 'paid' LIMIT 1", (device_id,)).fetchone():
            return True
        if db.execute("SELECT 1 FROM mail_orders WHERE device_id = ? AND status NOT IN ('awaiting_payment', 'expired') LIMIT 1",
                      (device_id,)).fetchone():
            return True
    import mobile_purchases
    try:
        return mobile_purchases.plus_is_active(device_id)
    except Exception:
        return False
