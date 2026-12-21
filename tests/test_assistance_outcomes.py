"""What hospitals decided on financial assistance: recorded per bill, shown per hospital only with enough decisions."""

import assistance_outcomes
import billing_directory
import compliance
import config
import contributors
from db import get_db
from tests.test_hold_calls import client, paid_bill_for_new_device, setup  # noqa: F401


def test_a_decision_is_recorded_and_the_hospital_record_appears_with_enough(monkeypatch):
    monkeypatch.setattr(billing_directory, "facility_for_bill", lambda bill_id: "FA1")
    monkeypatch.setattr(contributors, "has_paid", lambda device_id: True)
    with get_db() as db:
        db.execute("DELETE FROM assistance_decisions")
    _, bill_id, headers = paid_bill_for_new_device()
    response = client.post(f"/api/m/bills/{bill_id}/assistance-decision", json={"decision": "approved_full", "fpl_percentage": 180},
                           headers=headers)
    assert response.status_code == 200
    check = client.post(f"/api/m/bills/{bill_id}/assistance", json={"fpl_percentage": 180, "household_size": 2}, headers=headers).json()["data"]
    assert check["decision"] == "approved_full" and check["hospital_record"] is None  # one decision says nothing yet
    for n in range(config.OUTCOME_MIN_SAMPLE - 1):
        assistance_outcomes.record(80000 + n, "denied" if n < 3 else "approved_partial", None)
    record = assistance_outcomes.hospital_record("FA1")
    assert record == {"decided": config.OUTCOME_MIN_SAMPLE, "approved": config.OUTCOME_MIN_SAMPLE - 3, "full": 1}
    assistance_outcomes.record(80100, "more_info", None)
    assert assistance_outcomes.hospital_record("FA1")["decided"] == config.OUTCOME_MIN_SAMPLE  # asking for documents isn't a decision


def test_only_known_decisions_and_only_your_own_bill(monkeypatch):
    _, bill_id, headers = paid_bill_for_new_device()
    assert client.post(f"/api/m/bills/{bill_id}/assistance-decision", json={"decision": "maybe"}, headers=headers).status_code == 400
    _, _, stranger = paid_bill_for_new_device()
    assert client.post(f"/api/m/bills/{bill_id}/assistance-decision", json={"decision": "denied"}, headers=stranger).status_code in (403, 404)


def test_the_decision_goes_with_the_bill():
    assistance_outcomes.record(80200, "denied", None)
    with get_db() as db:
        for statement in compliance.DELETE_BILL_ROWS:
            if "assistance_decisions" in statement:
                db.execute(statement, (80200,))
    assert assistance_outcomes.for_bill(80200) is None
