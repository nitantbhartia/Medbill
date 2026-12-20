"""Hospital reply times: from a delivered dispute letter to the reply the person recorded, shown only with enough disputes."""

import config
import reply_times
from db import get_db


def dispute(bill_id: int, delivered: str, replied: str | None, kind: str = "dispute", reply_source: str = "user") -> None:
    with get_db() as db:
        db.execute("INSERT OR IGNORE INTO bills (id, provider_name) VALUES (?, 'Harbor View')", (bill_id,))
        order_id = db.execute("INSERT INTO mail_orders (public_id, bill_id, kind, status, consent_version, approved_at, amount_cents) "
                              "VALUES (?, ?, ?, 'delivered', 'v1', ?, 1499)", (f"rt-{bill_id}-{kind}", bill_id, kind, delivered)).lastrowid
        db.execute("INSERT INTO dispute_events (bill_id, mail_order_id, kind, occurred_at, source) VALUES (?, ?, 'delivered', ?, 'lob')",
                   (bill_id, order_id, delivered))
        if replied:
            db.execute("INSERT INTO dispute_events (bill_id, kind, occurred_at, source) VALUES (?, 'reply', ?, ?)", (bill_id, replied, reply_source))


def setup_function():
    with get_db() as db:
        db.execute("DELETE FROM hospital_reply_times")
        db.execute("DELETE FROM dispute_events WHERE bill_id >= 90000")
        db.execute("DELETE FROM mail_orders WHERE public_id LIKE 'rt-%'")


def test_a_hospital_shows_its_typical_reply_only_with_enough_disputes(monkeypatch):
    monkeypatch.setattr(reply_times.billing_directory, "facility_for_bill", lambda bill_id: "F1" if bill_id < 90100 else "F2")
    for n in range(config.OUTCOME_MIN_SAMPLE):
        dispute(90000 + n, "2026-10-01 15:00:00", f"2026-10-{20 + n % 5} 20:00:00")
    for n in range(3):
        dispute(90100 + n, "2026-10-01 15:00:00", "2026-10-11 20:00:00")
    assert reply_times.refresh() == 1
    assert reply_times.for_bill(90000) == {"median_days": 21, "disputes": config.OUTCOME_MIN_SAMPLE}
    assert reply_times.for_bill(90100) is None  # three disputes aren't enough to say anything


def test_only_dispute_letters_and_the_persons_own_replies_count(monkeypatch):
    monkeypatch.setattr(reply_times.billing_directory, "facility_for_bill", lambda bill_id: "F1")
    dispute(90200, "2026-10-01 15:00:00", "2026-10-05 20:00:00", kind="itemized")
    dispute(90201, "2026-10-01 15:00:00", "2026-10-05 20:00:00", reply_source="server")
    dispute(90202, "2026-10-01 15:00:00", None)
    dispute(90203, "2026-10-01 15:00:00", "2026-09-20 20:00:00")  # a reply before delivery answers something else
    assert reply_times.measured_waits() == {}
