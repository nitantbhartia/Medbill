"""Counts what failed deletes left behind before PR 197. Read only: totals and dates, never a bill's details.

A failed delete removed the bill from its owner's list first, then kept everything else. So a leftover is a bill the app
made that nobody can open. App scans are logged with the bill, emailed bills are tagged, and both marks outlive a failed delete."""

from db import get_db

_NO_OWNER = "NOT EXISTS (SELECT 1 FROM bill_access_sessions s WHERE s.bill_id = b.id)"
_FROM_APP = ("(b.input_kind = 'email' OR EXISTS "
             "(SELECT 1 FROM audit_logs a WHERE a.bill_id = b.id AND a.action = 'mobile_scan'))")
DEVICE_TABLES = {
    "phone_verifications": "Phone number checks",
    "hold_calls": "Hold calls",
    "hold_call_credits": "Hold call credits",
    "inbound_mail_log": "Forwarded email log",
    "inbound_notes": "Notes about emailed bills",
}


def count_leftovers() -> dict:
    with get_db() as db:
        total = db.execute("SELECT COUNT(*) FROM bills").fetchone()[0]
        app = db.execute(f"SELECT COUNT(*), MIN(b.created_at), MAX(b.created_at) FROM bills b WHERE {_NO_OWNER} AND {_FROM_APP}").fetchone()
        other = db.execute(f"SELECT COUNT(*) FROM bills b WHERE {_NO_OWNER} AND NOT {_FROM_APP}").fetchone()[0]
        devices = {label: db.execute(f"SELECT COUNT(*) FROM {table} t WHERE NOT EXISTS "
                                     "(SELECT 1 FROM mobile_devices d WHERE d.device_id = t.device_id)").fetchone()[0]
                   for table, label in DEVICE_TABLES.items()}
    return {"total_bills": total, "app_bills": app[0], "oldest": str(app[1] or "")[:10], "newest": str(app[2] or "")[:10],
            "other_bills": other, "device_rows": devices}
