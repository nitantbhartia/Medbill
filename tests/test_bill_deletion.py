"""Deleting a bill must work whatever is attached to it, and must never half-finish."""

import pytest
from fastapi.testclient import TestClient

import api
import compliance
import config
import main
import scan_pipeline
from db import get_db
from tests.test_security_hardening import PAGE, SAMPLE_BILL

client = TestClient(main.app)

# An organization's case is its own record: it stays, without the bill.
KEPT_WITHOUT_THE_BILL = {"advocacy_cases"}


@pytest.fixture(autouse=True)
def _app(monkeypatch):
    monkeypatch.setattr(config, "SLIM_LAUNCH", True)
    monkeypatch.setattr(scan_pipeline.scanner, "process_bill_with_verification", lambda *a: dict(SAMPLE_BILL))
    api._rate_buckets.clear()


def device():
    data = client.post("/api/m/device", json={"app_version": "1.0.0"}).json()["data"]
    return data["device_id"], {"Authorization": f"Bearer {data['token']}"}


def scan(headers):
    return client.post("/api/m/scan", files=[PAGE], data={"zip_code": "33021"}, headers=headers).json()["data"]["bill_id"]


def tables_pointing_at(db, target):
    tables = [r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type = 'table'").fetchall()]
    return {t: fk[3] for t in tables for fk in db.execute(f"PRAGMA foreign_key_list({t})").fetchall() if fk[2] == target and t != target}


def add_row(db, table, **known):
    """Insert a row with filler in every required column, creating the rows it points at."""
    parents = {fk[3]: fk[2] for fk in db.execute(f"PRAGMA foreign_key_list({table})").fetchall()}
    values = dict(known)
    for _, name, kind, required, default, primary in db.execute(f"PRAGMA table_info({table})").fetchall():
        if name in values or name == "id" or default is not None or not (required or primary):
            continue
        if name in parents:
            values[name] = add_row(db, parents[name])
        else:
            values[name] = 1 if kind.upper().startswith(("INT", "REAL")) else f"{table}-{name}"
    if not values:
        return db.execute(f"INSERT INTO {table} DEFAULT VALUES").lastrowid
    columns = ", ".join(values)
    return db.execute(f"INSERT INTO {table} ({columns}) VALUES ({', '.join('?' * len(values))})", tuple(values.values())).lastrowid


def attach_everything(bill_id):
    """One row in every table that points at the bill, and one in every table that points at those."""
    with get_db() as db:
        direct = tables_pointing_at(db, "bills")
        for table, column in direct.items():
            row_id = add_row(db, table, **{column: bill_id})
            for child, child_column in tables_pointing_at(db, table).items():
                if child not in direct:
                    add_row(db, child, **{child_column: row_id})
    return direct


def test_a_bill_with_something_in_every_linked_table_can_be_deleted():
    _, headers = device()
    bill_id = scan(headers)
    direct = attach_everything(bill_id)
    assert {"bill_notices", "shadow_findings", "dispute_claims", "dispute_cases", "advocacy_cases"} <= set(direct)
    assert client.delete(f"/api/m/bills/{bill_id}", headers=headers).status_code == 200
    with get_db() as db:
        assert db.execute("SELECT COUNT(*) FROM bills WHERE id = ?", (bill_id,)).fetchone()[0] == 0
        left = {t for t, column in direct.items() if db.execute(f"SELECT COUNT(*) FROM {t} WHERE {column} = ?", (bill_id,)).fetchone()[0]}
        kept = {t for t in KEPT_WITHOUT_THE_BILL if db.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]}
        orphans = [tuple(r) for r in db.execute("PRAGMA foreign_key_check").fetchall()]
    assert left == set() and kept == KEPT_WITHOUT_THE_BILL and orphans == []


def test_deleting_one_bill_leaves_another_alone():
    _, headers = device()
    first, second = scan(headers), scan(headers)
    direct = attach_everything(second)
    assert client.delete(f"/api/m/bills/{first}", headers=headers).status_code == 200
    with get_db() as db:
        assert all(db.execute(f"SELECT COUNT(*) FROM {t} WHERE {c} = ?", (second,)).fetchone()[0] for t, c in direct.items())


def test_old_bills_from_the_app_can_be_purged():
    _, headers = device()
    attach_everything(bill_id := scan(headers))
    with get_db() as db:
        db.execute("UPDATE bills SET created_at = '2020-01-01 00:00:00' WHERE id = ?", (bill_id,))
    assert compliance.purge_old_data(days=365) == 1


def test_a_failed_delete_leaves_the_bill_in_the_users_list():
    _, headers = device()
    bill_id = scan(headers)
    with get_db() as db:
        db.execute("CREATE TRIGGER no_delete BEFORE DELETE ON bills BEGIN SELECT RAISE(ABORT, 'no'); END")
    with pytest.raises(Exception, match="no"):
        client.delete(f"/api/m/bills/{bill_id}", headers=headers)
    with get_db() as db:
        db.execute("DROP TRIGGER no_delete")
    assert [b["bill_id"] for b in client.get("/api/m/bills", headers=headers).json()["data"]["bills"]] == [bill_id]


def test_deleting_an_account_removes_phone_numbers_and_calls():
    device_id, headers = device()
    bill_id = scan(headers)
    with get_db() as db:
        account_id = add_row(db, "mobile_accounts")
        db.execute("UPDATE mobile_devices SET account_id = ? WHERE device_id = ?", (account_id, device_id))
        call_id = add_row(db, "hold_calls", bill_id=bill_id + 999, device_id=device_id)  # its bill is already gone
        add_row(db, "hold_call_events", call_id=call_id)
        for table in ("phone_verifications", "hold_call_credits", "inbound_mail_log"):
            add_row(db, table, device_id=device_id)
    assert client.delete("/api/m/account", headers=headers).status_code == 200
    with get_db() as db:
        counts = {t: db.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0] for t in
                  ("bills", "hold_calls", "hold_call_events", "phone_verifications", "hold_call_credits", "inbound_mail_log", "mobile_devices", "mobile_accounts")}
    assert set(counts.values()) == {0}, counts
