"""What hospitals decided on financial assistance applications, as people told us. Shown per hospital only once
OUTCOME_MIN_SAMPLE decisions back it up (the same rule as the other hospital numbers), and never per person."""

from __future__ import annotations

import billing_directory
import config
import contributors
from db import get_db

DECISIONS = ("approved_full", "approved_partial", "denied", "more_info")


def record(bill_id: int, decision: str, fpl_percentage: int | None, device_id: str | None = None) -> None:
    """One decision per bill; telling us again replaces it. "more_info" means they asked for documents, not a decision."""
    if decision not in DECISIONS:
        raise ValueError(decision)
    percent = fpl_percentage if isinstance(fpl_percentage, int) and 0 <= fpl_percentage <= 2000 else None
    with get_db() as db:
        db.execute("INSERT OR REPLACE INTO assistance_decisions (bill_id, facility_id, decision, fpl_percentage, device_id, trusted) "
                   "VALUES (?, ?, ?, COALESCE(?, (SELECT fpl_percentage FROM assistance_decisions WHERE bill_id = ?)), ?, ?)",
                   (bill_id, billing_directory.facility_for_bill(bill_id), decision, percent, bill_id, device_id,
                                                int(contributors.has_paid(device_id))))


def for_bill(bill_id: int) -> str | None:
    with get_db() as db:
        row = db.execute("SELECT decision FROM assistance_decisions WHERE bill_id = ?", (bill_id,)).fetchone()
    return row["decision"] if row else None


def hospital_record(facility_id: str | None) -> dict | None:
    """{"decided": 14, "approved": 11, "full": 6}, or None with too few decisions to say anything."""
    if not facility_id:
        return None
    with get_db() as db:
        rows = [r["decision"] for r in db.execute("SELECT decision FROM assistance_decisions WHERE facility_id = ? AND decision != 'more_info' AND trusted = 1",
                                                  (facility_id,)).fetchall()]
    if len(rows) < config.OUTCOME_MIN_SAMPLE:
        return None
    return {"decided": len(rows), "approved": sum(d != "denied" for d in rows), "full": rows.count("approved_full")}
