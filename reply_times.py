"""How long each hospital's billing office takes to answer a mailed dispute, from BillKarma's own letters.

Counted from the day USPS delivered a dispute letter we mailed to the first reply the person recorded after it. Worked
out once a day for every hospital (matching bills to hospitals is slow), and shown only when at least
OUTCOME_MIN_SAMPLE disputes back it up, the same rule as the hospital outcome numbers."""

from __future__ import annotations

import statistics
from datetime import datetime

import billing_directory
import config
from db import get_db


def _day(stamp: str):
    return datetime.strptime(stamp[:10], "%Y-%m-%d").date()


def measured_waits() -> dict[str, list[int]]:
    """Days from delivery to the first reply, per hospital. Replies we inferred ourselves ("verified") aren't the office's."""
    with get_db() as db:
        rows = db.execute(
            "SELECT d.bill_id, d.occurred_at AS delivered_at, MIN(r.occurred_at) AS replied_at FROM dispute_events d "
            "JOIN mail_orders o ON o.id = d.mail_order_id "
            "JOIN dispute_events r ON r.bill_id = d.bill_id AND r.kind = 'reply' AND r.source = 'user' AND r.occurred_at >= d.occurred_at "
            "WHERE d.kind = 'delivered' AND o.kind IN ('dispute', 'follow_up', 'own_price') "
            "GROUP BY d.id").fetchall()
    waits: dict[str, list[int]] = {}
    first_per_bill: dict[int, tuple[str, int]] = {}
    for row in rows:
        days = (_day(row["replied_at"]) - _day(row["delivered_at"])).days
        if 0 <= days <= config.REPLY_TIME_MAX_DAYS and row["bill_id"] not in first_per_bill:
            first_per_bill[row["bill_id"]] = (row["delivered_at"], days)
    for bill_id, (_, days) in first_per_bill.items():
        facility = billing_directory.facility_for_bill(bill_id)
        if facility:
            waits.setdefault(facility, []).append(days)
    return waits


def refresh() -> int:
    """Daily: replace the table with today's numbers. Returns how many hospitals have enough disputes to show."""
    shown = {facility: days for facility, days in measured_waits().items() if len(days) >= config.OUTCOME_MIN_SAMPLE}
    with get_db() as db:
        db.execute("DELETE FROM hospital_reply_times")
        for facility, days in shown.items():
            db.execute("INSERT INTO hospital_reply_times (facility_id, median_days, disputes) VALUES (?, ?, ?)",
                       (facility, round(statistics.median(days)), len(days)))
    return len(shown)


def for_bill(bill_id: int) -> dict | None:
    facility = billing_directory.facility_for_bill(bill_id)
    if not facility:
        return None
    with get_db() as db:
        row = db.execute("SELECT median_days, disputes FROM hospital_reply_times WHERE facility_id = ?", (facility,)).fetchone()
    return {"median_days": row["median_days"], "disputes": row["disputes"]} if row else None
