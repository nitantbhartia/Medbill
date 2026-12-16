"""The admin-only count of what failed deletes left behind."""

from fastapi.testclient import TestClient

import config
import main
from db import get_db
from leftover_data import count_leftovers
from tests.test_bill_deletion import _app, add_row, device, scan  # noqa: F401 (_app is an autouse fixture)

client = TestClient(main.app)
ADMIN = {"x-admin-token": "ops-secret"}


def strand(bill_id):
    """What the old delete did when it failed: access went, the rest stayed."""
    with get_db() as db:
        db.execute("DELETE FROM bill_access_sessions WHERE bill_id = ?", (bill_id,))


def test_only_bills_nobody_can_open_are_counted():
    _, headers = device()
    stranded, kept, deleted = scan(headers), scan(headers), scan(headers)
    strand(stranded)
    assert client.delete(f"/api/m/bills/{deleted}", headers=headers).status_code == 200
    with get_db() as db:
        db.execute("UPDATE bills SET created_at = '2026-11-20 08:00:00' WHERE id = ?", (stranded,))
    counts = count_leftovers()
    assert (counts["total_bills"], counts["app_bills"], counts["other_bills"]) == (2, 1, 0)
    assert counts["oldest"] == counts["newest"] == "2026-11-20"


def test_emailed_bills_count_as_app_bills_and_website_bills_stay_separate():
    with get_db() as db:
        add_row(db, "bills", input_kind="email")
        add_row(db, "bills", input_kind="photo")
    counts = count_leftovers()
    assert (counts["app_bills"], counts["other_bills"]) == (1, 1)


def test_records_of_devices_that_are_gone_are_counted():
    device_id, _ = device()
    with get_db() as db:
        for owner in (device_id, "gone"):
            add_row(db, "phone_verifications", device_id=owner)
            add_row(db, "hold_calls", device_id=owner, bill_id=1)
    assert count_leftovers()["device_rows"] == {"Phone number checks": 1, "Hold calls": 1, "Hold call credits": 0, "Forwarded email log": 0}


def test_page_needs_the_admin_token_and_changes_nothing(monkeypatch):
    monkeypatch.setattr(config, "ADMIN_API_TOKEN", "ops-secret")
    _, headers = device()
    strand(scan(headers))
    assert client.get("/ops/leftover-data").status_code == 403
    assert client.get("/ops/leftover-data", headers={"x-admin-token": "wrong"}).status_code == 403
    for _ in range(2):
        page = client.get("/ops/leftover-data", headers=ADMIN)
        assert page.status_code == 200 and "App bills nobody can open: 1" in page.text
    assert "noindex" in page.text
    with get_db() as db:
        provider = db.execute("SELECT provider_name FROM bills").fetchone()[0]
    assert provider and provider not in page.text
