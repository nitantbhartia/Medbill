"""The dispute timeline: reply dates, next steps, and reminders' dates, for letters people send themselves."""

from datetime import date, timedelta

import pytest

import config
import dispute_timeline
from db import get_db
from tests.test_mobile_routes import client, mobile_setup, new_device, scan  # noqa: F401


@pytest.fixture
def bill(monkeypatch):
    """An unlocked bill and its owner's headers."""
    _, headers = new_device()
    bill_id = scan(headers)["bill_id"]
    monkeypatch.setattr("report.is_unlocked", lambda _: True)
    return bill_id, headers


def send(bill, channel="mail", **extra):
    response = client.post(f"/api/m/bills/{bill[0]}/sent", json={"channel": channel, **extra}, headers=bill[1])
    assert response.status_code == 200, response.text


def timeline(bill):
    response = client.get(f"/api/m/bills/{bill[0]}/timeline", headers=bill[1])
    assert response.status_code == 200, response.text
    return response.json()["data"]


def age(bill, days):
    """Move everything recorded so far into the past."""
    with get_db() as db:
        db.execute("UPDATE dispute_events SET occurred_at = datetime(occurred_at, ?) WHERE bill_id = ?", (f"-{days} days", bill[0]))


def steps(data):
    return [(s["kind"], s["status"]) for s in data["steps"]]


def test_nothing_sent_yet_has_an_empty_timeline(bill):
    assert timeline(bill)["state"] == "none"
    assert client.get("/api/m/bills", headers=bill[1]).json()["data"]["bills"][0]["timeline"] is None


@pytest.mark.parametrize("channel,days,basis", [("mail", 35, "mail"), ("email", 30, "message"), ("portal", 30, "message"), ("call", 14, "call")])
def test_reply_date_depends_on_how_it_was_sent(bill, channel, days, basis):
    send(bill, channel, disputed=912.0)
    data = timeline(bill)
    assert (data["state"], data["next_action"], data["reply_due_basis"]) == ("waiting", "record_reply", basis)
    assert date.fromisoformat(data["reply_due"]) == dispute_timeline.today() + timedelta(days=days)
    assert data["disputed"] == (912.0 if channel != "call" else None)


def test_due_date_itself_is_not_late_but_the_next_day_is(bill):
    send(bill)
    age(bill, 35)
    assert timeline(bill)["state"] == "waiting"
    age(bill, 1)
    data = timeline(bill)
    assert (data["state"], data["next_action"]) == ("overdue", "follow_up")
    assert steps(data) == [("sent", "done"), ("reply_late", "late"), ("follow_up", "now"), ("resolved", "todo")]


def test_a_second_unanswered_letter_leads_to_a_complaint(bill):
    send(bill)
    age(bill, 40)
    send(bill, "email")
    assert timeline(bill)["state"] == "waiting"
    age(bill, 31)
    assert timeline(bill)["next_action"] == "complaint"


def test_a_call_after_a_letter_does_not_move_the_reply_date(bill):
    send(bill)
    age(bill, 10)
    due = timeline(bill)["reply_due"]
    send(bill, "call")
    send(bill, "call")
    data = timeline(bill)
    assert data["reply_due"] == due
    assert steps(data).count(("called", "done")) == 1


@pytest.mark.parametrize("kind,state,action", [("needs_info", "needs_info", "call"), ("payment_plan", "plan_offered", "payment_plan"), ("other", "replied", "options")])
def test_replies_lead_to_a_next_step(bill, kind, state, action):
    send(bill)
    data = client.post(f"/api/m/bills/{bill[0]}/reply", json={"kind": kind}, headers=bill[1]).json()["data"]
    assert (data["state"], data["next_action"]) == (state, action)


def test_bad_replies_are_refused(bill):
    tomorrow = (date.today() + timedelta(days=2)).isoformat()
    for payload in ({"kind": "lowered"}, {"kind": "other", "received_on": "soon"}, {"kind": "other", "received_on": tomorrow}):
        assert client.post(f"/api/m/bills/{bill[0]}/reply", json=payload, headers=bill[1]).status_code == 400


def test_no_change_then_a_new_letter_waits_again(bill):
    send(bill)
    outcome = {"outcome": "no_change", "final_patient_owes": 4215, "received_on": dispute_timeline.today().isoformat()}
    assert client.post(f"/api/m/bills/{bill[0]}/outcome", json=outcome, headers=bill[1]).status_code == 200
    assert timeline(bill)["state"] == "said_no"
    send(bill, "email")
    assert timeline(bill)["state"] == "waiting"


def test_lowered_asks_for_the_statement_then_resolves(bill, monkeypatch):
    send(bill)
    client.post(f"/api/m/bills/{bill[0]}/outcome", json={"outcome": "reduced", "final_patient_owes": 3595}, headers=bill[1])
    data = timeline(bill)
    assert (data["state"], data["next_action"]) == ("lowered", "confirm")
    assert (data["savings"]["saved"], data["savings"]["verified"]) == (620, False)
    monkeypatch.setattr("scan_pipeline.extract_pages", lambda _: {"provider_name": "Memorial Regional Hospital", "total_patient_owes": 3595})
    page = ("pages", ("new.jpg", b"image", "image/jpeg"))
    assert client.post(f"/api/m/bills/{bill[0]}/outcome/verify", files=[page], headers=bill[1]).json()["data"]["verified"]
    data = timeline(bill)
    assert data["state"] == "resolved" and data["savings"]["verified"]
    assert data["steps"][-1] == {**data["steps"][-1], "kind": "resolved", "status": "done"}


def test_bills_sent_before_the_timeline_existed_get_one(bill):
    with get_db() as db:
        db.execute("UPDATE bills SET sent_at = datetime('now', '-40 days'), sent_channel = 'mail' WHERE id = ?", (bill[0],))
    assert timeline(bill)["state"] == "overdue"
    summary = client.get("/api/m/bills", headers=bill[1]).json()["data"]["bills"][0]["timeline"]
    assert summary["state"] == "overdue" and summary["reply_due_basis"] == "mail"


def test_another_device_cannot_see_the_timeline(bill):
    _, other = new_device()
    assert client.get(f"/api/m/bills/{bill[0]}/timeline", headers=other).status_code == 403


def test_follow_up_letter_names_the_first_letter(bill):
    url = f"/api/m/bills/{bill[0]}/follow-up-letter"
    assert client.post(url, json={}, headers=bill[1]).status_code == 409
    send(bill, "email", disputed=912.0)
    data = client.post(url, json={"requestor_name": "Jordan Lee", "account_number": "40921"}, headers=bill[1]).json()["data"]
    today = dispute_timeline.today()
    assert f"On {today:%B} {today.day}, {today.year} I sent you a letter by email disputing" in data["letter"]
    assert "40921" in data["letter"] and data["total_disputed"] == 912.0
    assert config.REPLY_DAYS == 30 and "within 30 days" in data["letter"]


def test_follow_up_after_a_no_does_not_claim_silence(bill):
    send(bill)
    client.post(f"/api/m/bills/{bill[0]}/outcome", json={"outcome": "no_change", "final_patient_owes": 100}, headers=bill[1])
    letter = client.post(f"/api/m/bills/{bill[0]}/follow-up-letter", json={}, headers=bill[1]).json()["data"]
    assert "I received your reply on" in letter["letter"] and "no record of a response" not in letter["letter"]
    assert letter["total_disputed"] == 0 and letter["finding_count"] == 0


def test_an_answer_with_no_letter_on_record_starts_a_timeline_with_the_call(bill):
    """Someone who called, and whose bill went down, can still confirm the saving."""
    said = (dispute_timeline.today() - timedelta(days=3)).isoformat()
    outcome = {"outcome": "reduced", "final_patient_owes": 3595, "received_on": said}
    assert client.post(f"/api/m/bills/{bill[0]}/outcome", json=outcome, headers=bill[1]).status_code == 200
    data = timeline(bill)
    assert (data["state"], data["next_action"]) == ("lowered", "confirm")
    assert steps(data) == [("called", "done"), ("reply", "done"), ("confirm", "now"), ("resolved", "todo")]
    assert data["steps"][0]["on"] == said and data["savings"]["saved"] == 620
    assert client.get("/api/m/bills", headers=bill[1]).json()["data"]["bills"][0]["timeline"]["state"] == "lowered"
    assert client.get(f"/api/m/bills/{bill[0]}", headers=bill[1]).json()["data"]["timeline"]["state"] == "lowered"
    send(bill, "email")
    assert timeline(bill)["state"] == "waiting"  # a letter after the call starts its own wait
    assert steps(timeline(bill)).count(("called", "done")) == 1


def test_an_answer_to_a_letter_adds_no_call(bill):
    send(bill)
    client.post(f"/api/m/bills/{bill[0]}/outcome", json={"outcome": "no_change", "final_patient_owes": 4215}, headers=bill[1])
    assert "called" not in [step["kind"] for step in timeline(bill)["steps"]]


def test_still_waiting_records_no_call(bill):
    client.post(f"/api/m/bills/{bill[0]}/outcome", json={"outcome": "pending", "final_patient_owes": 4215}, headers=bill[1])
    assert timeline(bill)["state"] == "none"  # we don't know the day they called
