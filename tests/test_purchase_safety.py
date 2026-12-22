"""Money: one payment opens one thing, is never lost, and nothing opens without one (mobile_purchases.py)."""

import threading

import pytest

import api
import config
import mobile_purchases
import report
import scan_pipeline
from db import get_db
from seed_data import seed_if_empty
from tests.conftest import SAMPLE_BILL
from tests.test_mobile_routes import client, new_device, scan


@pytest.fixture(autouse=True)
def setup(monkeypatch):
    monkeypatch.setattr(config, "SLIM_LAUNCH", True)
    monkeypatch.setattr(config, "REVENUECAT_SECRET_API_KEY", "")
    monkeypatch.setattr(scan_pipeline.scanner, "process_bill_with_verification", lambda *a: dict(SAMPLE_BILL))
    api._rate_buckets.clear()


def unlock(headers, bill_id, transaction):
    return client.post(f"/api/m/bills/{bill_id}/unlock", json={"transaction_id": transaction}, headers=headers)


def spent(transaction):
    with get_db() as db:
        return db.execute("SELECT 1 FROM spent_purchases WHERE purchase_key = ?", (f"iap:{transaction}",)).fetchone() is not None


def new_appeal(device_id):
    with get_db() as db:
        return db.execute("INSERT INTO device_appeals (device_id, insurer_name) VALUES (?, 'Aetna')", (device_id,)).lastrowid


def test_a_second_payment_for_an_open_bill_is_left_for_the_next_bill():
    _, headers = new_device()
    first, second = scan(headers)["bill_id"], scan(headers)["bill_id"]
    assert unlock(headers, first, "test_a").json()["data"]["purchase_unused"] is False
    again = unlock(headers, first, "test_b").json()["data"]
    assert again["locked"] is False and again["purchase_unused"] is True
    assert not spent("test_b")
    opened = unlock(headers, second, "test_b").json()["data"]
    assert opened["locked"] is False and opened["purchase_unused"] is False


def test_sending_the_same_payment_again_is_harmless():
    _, headers = new_device()
    bill_id = scan(headers)["bill_id"]
    for _ in range(3):
        view = unlock(headers, bill_id, "test_same").json()["data"]
        assert view["locked"] is False and view["purchase_unused"] is False
    with get_db() as db:
        assert db.execute("SELECT COUNT(*) FROM report_unlocks WHERE bill_id = ?", (bill_id,)).fetchone()[0] == 1


def test_a_mailed_purchase_on_an_open_bill_still_buys_its_mailing():
    device_id, headers = new_device()
    bill_id = scan(headers)["bill_id"]
    unlock(headers, bill_id, "test_report")
    assert unlock(headers, bill_id, "test_mailed_1").json()["data"]["purchase_unused"] is False
    assert mobile_purchases.mail_credit(device_id, bill_id)


def test_a_forged_payment_never_opens_or_counts_as_spare():
    device_id, headers = new_device()
    bill_id = scan(headers)["bill_id"]
    assert unlock(headers, bill_id, "forged").status_code == 402
    unlock(headers, bill_id, "test_ok")
    assert unlock(headers, bill_id, "forged").status_code == 402
    appeal_id = new_appeal(device_id)
    with pytest.raises(Exception) as refused:
        mobile_purchases.unlock_appeal(device_id, appeal_id, "forged")
    assert refused.value.status_code == 402


def test_the_same_payment_arriving_twice_at_once_opens_the_bill_for_both(monkeypatch, tmp_path):
    """The app retries on two paths (the paywall and coming back to the app). Neither may be told the money went elsewhere."""
    import db as database
    monkeypatch.setattr(config, "DB_PATH", str(tmp_path / "unlock.db"))
    database.init_db()
    seed_if_empty()
    device_id, headers = new_device()
    bill_id = scan(headers)["bill_id"]
    together = threading.Barrier(4)
    verify = mobile_purchases._transaction

    def meet(*args):
        together.wait(10)  # all four have checked and none has spent it yet
        return verify(*args)

    monkeypatch.setattr(mobile_purchases, "_transaction", meet)
    results = []

    def go():
        try:
            results.append(mobile_purchases.unlock_with_purchase(device_id, bill_id, "test_race"))
        except Exception as exc:
            results.append(exc)

    threads = [threading.Thread(target=go) for _ in range(4)]
    [t.start() for t in threads]
    [t.join(20) for t in threads]
    assert results == [True] * 4
    assert report.is_unlocked(bill_id)


def test_two_payments_racing_for_one_bill_spend_only_one(monkeypatch, tmp_path):
    import db as database
    monkeypatch.setattr(config, "DB_PATH", str(tmp_path / "two.db"))
    database.init_db()
    seed_if_empty()
    device_id, headers = new_device()
    bill_id = scan(headers)["bill_id"]
    together = threading.Barrier(2)
    is_paid = report.is_paid

    def meet(checked):
        answer = is_paid(checked)
        together.wait(10)
        return answer

    monkeypatch.setattr(report, "is_paid", meet)
    results = {}
    threads = [threading.Thread(target=lambda t=t: results.update({t: mobile_purchases.unlock_with_purchase(device_id, bill_id, t)}))
               for t in ("test_1", "test_2")]
    [t.start() for t in threads]
    [t.join(20) for t in threads]
    assert sorted(results.values()) == [False, True]
    assert [spent(t) for t in results] == list(results.values())


def test_an_appeal_spends_one_payment_and_leaves_a_second_alone():
    device_id, _ = new_device()
    appeal_id, other = new_appeal(device_id), new_appeal(device_id)
    assert mobile_purchases.unlock_appeal(device_id, appeal_id, "test_1") is True
    assert mobile_purchases.unlock_appeal(device_id, appeal_id, "test_1") is True
    assert mobile_purchases.unlock_appeal(device_id, appeal_id, "test_2") is False
    assert not spent("test_2")
    assert mobile_purchases.unlock_appeal(device_id, other, "test_2") is True
    with pytest.raises(Exception) as refused:
        mobile_purchases.unlock_appeal(device_id, new_appeal(device_id), "test_1")
    assert refused.value.status_code == 409


def test_a_payment_that_cant_be_checked_right_now_is_not_refused_for_good(monkeypatch):
    from fastapi import HTTPException
    _, headers = new_device()
    bill_id = scan(headers)["bill_id"]
    lookup = mobile_purchases._transaction

    def down(*args):
        raise HTTPException(503, "Could not verify your purchase right now. Please try again.")

    monkeypatch.setattr(mobile_purchases, "_transaction", down)
    assert unlock(headers, bill_id, "test_later").status_code == 503
    assert not spent("test_later")
    monkeypatch.setattr(mobile_purchases, "_transaction", lookup)
    assert unlock(headers, bill_id, "test_later").json()["data"]["locked"] is False
