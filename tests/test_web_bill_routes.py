"""What a visitor can do with their bill on the website after the results."""

import pytest

import config
import dispute_timeline
import report
import scan_limits
import scan_pipeline
from access_control import SESSION_COOKIE_NAME, grant_bill_access
from db import get_db
from tests.conftest import SAMPLE_BILL
from tests.test_mobile_routes import PAGE, client, mobile_setup  # noqa: F401
from tests.test_review_fixes import line, save

FILES = [("pages", PAGE[1])]


@pytest.fixture(autouse=True)
def signed_in(monkeypatch):
    """Like production: a bill opens only with the visitor's own cookie."""
    monkeypatch.setattr(config, "ENV", "production")
    monkeypatch.setattr(report, "is_unlocked", lambda _: True)
    client.cookies.clear()
    client.cookies.set(SESSION_COOKIE_NAME, "a" * 32)
    yield
    client.cookies.clear()


@pytest.fixture
def bill_id():
    bill = save([line("99285", 4500.0, patient_responsibility=1200.0)], owed=1200.0)
    grant_bill_access("a" * 32, bill)
    return bill


def post(bill_id, path, **body):
    return client.post(f"/api/bills/{bill_id}/{path}", json=body)


def page(bill_id):
    response = client.get(f"/results/{bill_id}")
    assert response.status_code == 200
    return response.text


def test_sent_letter_shows_up_with_a_reply_date(bill_id):
    assert 'id="dispute"' not in page(bill_id)
    assert post(bill_id, "sent", channel="mail", disputed=900).status_code == 200
    text = page(bill_id)
    assert "Waiting for a reply" in text and "You sent your letter by mail" in text and "not a legal deadline" in text
    assert "Waiting for a reply" in client.get("/my-bills").text


def test_a_lower_bill_is_saved_with_the_saving(bill_id):
    post(bill_id, "sent", channel="email")
    assert post(bill_id, "reply", kind="lowered", now_owed=1200).status_code == 400
    assert post(bill_id, "reply", kind="lowered").status_code == 400
    assert post(bill_id, "reply", kind="lowered", now_owed=300).status_code == 200
    assert "They lowered your bill" in page(bill_id) and "$900.00 less" in page(bill_id)


@pytest.mark.parametrize("kind", ["no_change", "needs_info", "payment_plan", "other"])
def test_other_replies(bill_id, kind):
    post(bill_id, "sent", channel="portal")
    assert post(bill_id, "reply", kind=kind).status_code == 200
    assert dispute_timeline.state_of(bill_id)["state"] in ("said_no", "needs_info", "plan_offered", "replied")
    page(bill_id)


def test_nonsense_is_refused(bill_id):
    assert post(bill_id, "reply", kind="other").status_code == 409  # nothing was sent yet
    assert post(bill_id, "follow-up-letter").status_code == 409
    assert client.get(f"/api/bills/{bill_id}/reminder.ics").status_code == 409
    assert post(bill_id, "sent", channel="pigeon").status_code == 400
    post(bill_id, "sent", channel="mail")
    assert post(bill_id, "reply", kind="shrug").status_code == 400
    assert post(bill_id, "reply", kind="other", received_on="2099-01-01").status_code == 400


def test_follow_up_and_reminder(bill_id):
    post(bill_id, "sent", channel="mail")
    assert "Second Request" in post(bill_id, "follow-up-letter", requestor_name="Pat").json()["data"]["letter"]
    calendar = client.get(f"/api/bills/{bill_id}/reminder.ics")
    assert calendar.headers["content-type"].startswith("text/calendar") and "BEGIN:VEVENT\r\n" in calendar.text
    assert "Memorial" not in calendar.text  # calendars are often shared


def test_the_insurance_statement_is_compared(bill_id, monkeypatch):
    monkeypatch.setattr(scan_pipeline, "extract_pages", lambda images: {**SAMPLE_BILL, "total_patient_owes": 200.0})
    assert client.post(f"/api/bills/{bill_id}/statement", files=FILES).status_code == 200
    assert "asks for more than your insurer says" in page(bill_id) and "$1,000.00 more" in page(bill_id)


def test_statements_for_one_bill_are_limited(bill_id, monkeypatch):
    reads = []
    monkeypatch.setattr(scan_pipeline, "extract_pages", lambda images: reads.append(1) or {**SAMPLE_BILL})
    monkeypatch.setattr("web_bill_routes._check_rate_limit", lambda _: True)
    codes = [client.post(f"/api/bills/{bill_id}/statement", files=FILES).status_code for _ in range(config.STATEMENTS_PER_BILL_PER_DAY + 1)]
    assert codes[-1] == 429 and len(reads) == config.STATEMENTS_PER_BILL_PER_DAY


def test_deleting_removes_the_bill(bill_id):
    post(bill_id, "sent", channel="mail")
    assert client.delete(f"/api/bills/{bill_id}").status_code == 200
    with get_db() as db:
        assert not db.execute("SELECT 1 FROM bills WHERE id = ?", (bill_id,)).fetchone()
    assert client.get(f"/results/{bill_id}").status_code == 403


def test_strangers_are_kept_out(bill_id):
    client.cookies.set(SESSION_COOKIE_NAME, "b" * 32)
    assert post(bill_id, "sent", channel="mail").status_code == 403
    assert post(bill_id, "reply", kind="other").status_code == 403
    assert post(bill_id, "follow-up-letter").status_code == 403
    assert client.post(f"/api/bills/{bill_id}/statement", files=FILES).status_code == 403
    assert client.get(f"/api/bills/{bill_id}/reminder.ics").status_code == 403
    assert client.delete(f"/api/bills/{bill_id}").status_code == 403


def test_the_letter_needs_a_bought_report(bill_id, monkeypatch):
    monkeypatch.setattr(report, "is_unlocked", lambda _: False)
    assert post(bill_id, "sent", channel="mail").status_code in (402, 403)
    assert post(bill_id, "follow-up-letter").status_code in (402, 403)
    assert 'id="insurance"' in page(bill_id)  # comparing with the insurer is free


def test_asking_for_the_cash_price_is_counted_apart_from_a_dispute(bill_id):
    import json

    from outcome_verification import CASH_PRICE_ASK
    assert post(bill_id, "sent", channel="call", about="cash_price", disputed=400).status_code == 200
    assert post(bill_id, "reply", kind="lowered", now_owed=800).status_code == 200
    with get_db() as db:
        row = db.execute("SELECT rule_ids, actual_savings FROM dispute_outcomes WHERE bill_id = ?", (bill_id,)).fetchone()
    assert CASH_PRICE_ASK in json.loads(row["rule_ids"]) and row["actual_savings"] == 400


def test_an_ordinary_dispute_is_not_counted_as_a_cash_price_request(bill_id):
    from outcome_verification import CASH_PRICE_ASK, bill_rule_ids
    post(bill_id, "sent", channel="mail", about="something-else")
    assert CASH_PRICE_ASK not in bill_rule_ids(bill_id)


def test_a_bill_with_nothing_flagged_still_shows_the_request_and_the_reply_form():
    bill = save([line("99285", 100.0, patient_responsibility=100.0)], owed=100.0)
    grant_bill_access("a" * 32, bill)
    with get_db() as db:
        db.execute("DELETE FROM findings WHERE bill_id = ?", (bill,))
    assert 'id="toolkit"' not in page(bill) and 'id="dispute"' not in page(bill)
    post(bill, "sent", channel="call", about="cash_price")
    text = page(bill)
    assert 'id="dispute"' in text and 'id="reply-form"' in text and "/reply'" in text and 'id="toolkit"' not in text


def test_without_the_report_people_can_say_they_asked_for_the_cash_price_but_not_dispute(bill_id, monkeypatch):
    monkeypatch.setattr(report, "is_unlocked", lambda _: False)
    assert post(bill_id, "sent", channel="mail").status_code == 402
    assert post(bill_id, "sent", channel="mail", about="cash_price").status_code == 200
    text = page(bill_id)
    assert 'id="dispute"' in text and 'id="toolkit"' not in text and 'id="follow-up-btn"' not in text
    assert post(bill_id, "reply", kind="no_change").status_code == 200


def test_a_no_to_the_cash_price_does_not_count_against_the_flagged_charges(bill_id):
    from outcome_verification import CASH_PRICE_ASK, bill_rule_ids
    with get_db() as db:
        db.execute("INSERT INTO findings (bill_id, rule_id, message) VALUES (?, 'RULE_MARKUP_VS_MEDICARE', 'x')", (bill_id,))
    post(bill_id, "sent", channel="call", about="cash_price")
    assert bill_rule_ids(bill_id) == [CASH_PRICE_ASK]
    post(bill_id, "sent", channel="mail")
    assert set(bill_rule_ids(bill_id)) >= {CASH_PRICE_ASK, "RULE_MARKUP_VS_MEDICARE"}
