"""Settlement offers: the letter, the results people report, and each hospital's and collector's record."""

import pytest

import billing_directory
import compliance
import config
import contributors
import mobile_accounts
import settlement
from db import get_db
from tests.test_hold_calls import client, paid_bill_for_new_device, setup  # noqa: F401


@pytest.fixture
def everyone_paid(monkeypatch):
    monkeypatch.setattr(contributors, "has_paid", lambda device_id: True)


def _balance(bill_id, owed):
    with get_db() as db:
        db.execute("UPDATE bills SET total_patient_owes = ?, provider_name = 'Harbor View', account_number = 'A-77' WHERE id = ?",
                   (owed, bill_id))


def test_the_letter_offers_one_payment_and_asks_for_the_agreement_first():
    _, bill_id, headers = paid_bill_for_new_device()
    _balance(bill_id, 4000)
    response = client.post(f"/api/m/bills/{bill_id}/settlement-letter", json={"offer": 1800}, headers=headers)
    assert response.status_code == 200
    data = response.json()["data"]
    assert "$1,800.00 in one payment as full and final settlement" in data["letter"]
    assert "written agreement before I pay" in data["letter"] and "Account number: A-77" in data["letter"]
    assert "Balance shown: $4,000.00" in data["letter"] and "[Your Name]" in data["letter"]
    assert data["balance"] == 4000 and data["hospital_record"] is None
    assert client.post(f"/api/m/bills/{bill_id}/settlement-letter", json={"offer": 4000}, headers=headers).status_code == 400
    assert client.post(f"/api/m/bills/{bill_id}/settlement-letter", json={"offer": "lots"}, headers=headers).status_code == 400
    _, _, stranger = paid_bill_for_new_device()
    assert client.post(f"/api/m/bills/{bill_id}/settlement-letter", json={"offer": 100}, headers=stranger).status_code in (403, 404)


def test_a_settlement_letter_mails_without_unlocking_the_report():
    assert "settlement" in config.MAIL_KINDS and "settlement" in config.NON_DISPUTE_MAIL_KINDS
    import mobile_mail_routes
    assert "settlement" in mobile_mail_routes.NO_UNLOCK_KINDS


def test_results_build_the_hospital_record_and_go_with_the_bill(monkeypatch, everyone_paid):
    monkeypatch.setattr(billing_directory, "facility_for_bill", lambda bill_id: "FS1")
    with get_db() as db:
        db.execute("DELETE FROM settlement_results WHERE subject_key = 'FS1'")
    _, bill_id, headers = paid_bill_for_new_device()
    assert client.post(f"/api/m/bills/{bill_id}/settlement-result", json={"outcome": "accepted", "balance": 1000, "settled": 2000},
                       headers=headers).status_code == 400  # settled for more than the balance is a typo
    assert client.post(f"/api/m/bills/{bill_id}/settlement-result", json={"outcome": "accepted", "balance": 1000, "settled": 500},
                       headers=headers).status_code == 200
    client.post(f"/api/m/bills/{bill_id}/settlement-result", json={"outcome": "accepted", "balance": 1000, "settled": 400}, headers=headers)
    assert settlement.for_bill(bill_id)["settled"] == 400  # telling us again replaces it
    for n in range(config.OUTCOME_MIN_SAMPLE - 2):
        settlement.record("FS1", "accepted", 1000, 600, bill_id=90000 + n)
    assert settlement.hospital_record("FS1") is None  # nine results
    settlement.record("FS1", "refused", 1000, bill_id=90100)
    record = client.get(f"/api/m/bills/{bill_id}/settlement", headers=headers).json()["data"]["hospital_record"]
    # Ten offers, but only nine accepted: the share settled waits for ten accepted ones.
    assert record == {"offers": config.OUTCOME_MIN_SAMPLE, "accepted": config.OUTCOME_MIN_SAMPLE - 1, "median_percent": None}
    settlement.record("FS1", "accepted", 1000, 600, bill_id=90101)
    assert settlement.hospital_record("FS1")["median_percent"] == 60
    with get_db() as db:
        for statement in compliance.DELETE_BILL_ROWS:
            if "settlement_results" in statement:
                db.execute(statement, (bill_id,))
    assert settlement.for_bill(bill_id) is None


def test_collector_results_count_once_per_phone_and_leave_with_it(everyone_paid):
    with get_db() as db:
        db.execute("DELETE FROM settlement_results WHERE subject_key = 'collector:ZENITH RECOVERY'")
    device, _, headers = paid_bill_for_new_device()
    for settled in (300, 350, 200):
        assert client.post("/api/m/collector/settlement-result", headers=headers,
                           json={"name": "Zenith Recovery, LLC", "outcome": "accepted", "balance": 1000, "settled": settled}).status_code == 200
    with get_db() as db:
        rows = db.execute("SELECT settled FROM settlement_results WHERE subject_key = 'collector:ZENITH RECOVERY'").fetchall()
    assert [r["settled"] for r in rows] == [200]
    for n in range(config.OUTCOME_MIN_SAMPLE - 1):
        settlement.record("collector:ZENITH RECOVERY", "accepted", 1000, 400, reporter=f"other-{n}")
    found = client.get("/api/m/collector/settlement-record", params={"name": "ZENITH RECOVERY"}, headers=headers).json()["data"]["record"]
    assert found == {"offers": config.OUTCOME_MIN_SAMPLE, "accepted": config.OUTCOME_MIN_SAMPLE, "median_percent": 40}
    mobile_accounts.forget_device(device)
    with get_db() as db:
        assert db.execute("SELECT COUNT(*) FROM settlement_results WHERE reporter = ?", (device,)).fetchone()[0] == 0


def test_results_from_phones_that_never_paid_dont_count():
    with get_db() as db:
        db.execute("DELETE FROM settlement_results WHERE subject_key = 'collector:FREEBIE'")
    for n in range(config.OUTCOME_MIN_SAMPLE + 2):  # a script registering free phones
        settlement.record("collector:FREEBIE", "accepted", 1000, 900, reporter=f"free-{n}")
    assert settlement.collector_record("Freebie") is None


def test_a_zero_balance_isnt_replaced_by_the_total_charged():
    _, bill_id, _ = paid_bill_for_new_device()
    with get_db() as db:
        db.execute("UPDATE bills SET total_patient_owes = 0, total_charged = 900 WHERE id = ?", (bill_id,))
    assert settlement.balance_for(bill_id) is None
