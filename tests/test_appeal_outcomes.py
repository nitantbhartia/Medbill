"""After the insurer answers an appeal: a partial yes, a request for information, a second appeal, outside review, and undoing
a wrong entry. The rules by kind of plan, the dates, the letters, and who may touch an appeal."""

import io
from datetime import date, timedelta

import pytest
from pypdf import PdfReader

import appeal_case_letter
import appeal_outcome_rules as outcome_rules
import appeal_outcomes as outcomes
import appeals
import device_appeals
import web_appeals
from db import get_db
from tests.test_appeals import add_pages, appeals_on, denial, device, event, scan_denial  # noqa: F401
from tests.test_mobile_routes import client, mobile_setup, new_device  # noqa: F401
from tests.test_web_appeals import browser, buy, case as row_of, upload, web  # noqa: F401

PLANS = ("employer", "individual", "medicare_advantage", "medicare", "medicaid", "unknown")


def ago(days: int) -> str:
    return (device_appeals._today() - timedelta(days=days)).isoformat()


def ahead(days: int) -> str:
    return ago(-days)


def started(headers, plan="employer", timing="post_service", **edits) -> int:
    """An appeal sent 40 days ago, waiting for the answer."""
    appeal_id = scan_denial(headers)["id"]
    assert client.patch(f"/api/m/appeals/{appeal_id}", json={"plan_type": plan, "timing": timing, **edits}, headers=headers).status_code == 200
    assert event(headers, appeal_id, kind="sent", channel="fax", on=ago(40)).status_code == 200
    return appeal_id


def say(headers, appeal_id, **payload) -> dict:
    response = event(headers, appeal_id, **payload)
    assert response.status_code == 200, response.text
    return response.json()["data"]


def text(headers, appeal_id, kind, **payload):
    return client.post(f"/api/m/appeals/{appeal_id}/texts/{kind}", json={"name": "Alex Rivera", **payload}, headers=headers)


def words(headers, appeal_id, kind, **payload) -> str:
    response = text(headers, appeal_id, kind, **payload)
    assert response.status_code == 200, response.text
    return response.json()["data"]["text"]


def undo(headers, appeal_id, event_id):
    return client.post(f"/api/m/appeals/{appeal_id}/undo", json={"event_id": event_id}, headers=headers)


PARTIAL = {"kind": "decision", "decision": "partial", "amount_paid": 1200, "approved_part": "The scan itself",
           "remaining_part": "The radiologist's reading fee", "amount_remaining": 640}


# ── A partial yes ──

@pytest.mark.parametrize("plan, phrase, days", [
    ("employer", "federal rules treat what it didn't pay as a denial", 120), ("individual", "as a denial", 120),
    ("medicare_advantage", "it must send that part to Medicare's independent reviewer itself", None),
    ("medicare", "reconsideration", 180), ("medicaid", "fair hearing", 90), ("unknown", "Usually, yes", 120)])
def test_a_partial_yes_says_the_rest_can_be_contested_and_by_when(device, plan, phrase, days):
    data = say(device[1], started(device[1], plan), on=ago(5), **PARTIAL)
    assert data["stage"] == "partial" and phrase in data["partial"]["can_contest"]
    assert data["partial"]["remaining"] == "The radiologist's reading fee" and data["partial"]["amount_remaining"] == 640
    assert data["next_level"]["deadline"] == ((date.fromisoformat(ago(5)) + timedelta(days=days)).isoformat() if days else None)
    assert data["route"] == ("automatic" if plan == "medicare_advantage" else "external")
    assert data["current_step"] == "next_level"
    assert data["steps"][-1]["on"] == data["next_level"]["deadline"]


def test_the_date_on_their_letter_beats_ours_even_when_it_is_later(device):
    appeal_id = started(device[1])
    data = say(device[1], appeal_id, on=ago(5), act_by=ahead(150), **PARTIAL)
    assert data["next_level"]["deadline"] == ahead(150) and data["next_deadline_why"] == "The date printed on your letter."
    row = next(item for item in client.get("/api/m/appeals", headers=device[1]).json()["data"]["appeals"] if item["id"] == appeal_id)
    assert row["step_due"] == ahead(150) and row["stage"] == "partial"  # the widget and the list follow it


def test_kentuckys_shorter_time_is_used_for_plans_the_state_oversees_only():
    decided = date(2026, 12, 1)
    due = outcome_rules.next_deadline
    assert due("individual", "external", decided, None, "KY")[0] == decided + timedelta(days=60)
    assert due("employer", "external", decided, None, "KY", "insured")[0] == decided + timedelta(days=60)
    assert due("employer", "external", decided, None, "KY", "self_funded")[0] == decided + timedelta(days=120)
    assert due("medicaid", "external", decided, None, "KY")[0] == decided + timedelta(days=90)


def test_a_second_appeal_to_the_plan_has_no_computed_date_only_the_printed_one(device):
    appeal_id = started(device[1])
    data = say(device[1], appeal_id, on=ago(5), another_appeal="yes", **PARTIAL)
    assert data["route"] == "internal" and data["next_level"]["deadline"] is None and "your letter" in data["next_deadline_why"].lower()
    data = say(device[1], appeal_id, on=ago(5), another_appeal="yes", act_by=ahead(25), **PARTIAL)
    assert data["next_level"]["deadline"] == ahead(25)
    # An individual plan has one level, whatever was tapped.
    assert outcome_rules.route("individual", "yes", 1) == "external" and outcome_rules.route("employer", "yes", 2) == "external"


def test_the_second_appeal_restarts_the_clock_about_the_rest_only(device):
    appeal_id = started(device[1])
    say(device[1], appeal_id, on=ago(20), another_appeal="yes", **PARTIAL)
    assert event(device[1], appeal_id, kind="second_appeal", channel="mail").status_code == 400
    assert event(device[1], appeal_id, kind="second_appeal", channel="fax", on=ago(30)).status_code == 400  # before their decision
    data = say(device[1], appeal_id, kind="second_appeal", channel="fax", on=ago(10))
    assert data["stage"] == "waiting" and data["level"] == 2 and data["decision"] is None
    assert data["decision_due"] == ahead(20) and data["decision_days"] == 30  # two-appeal plans get 30 days for each
    assert data["amount_at_stake"] == 640 and data["earlier_appeals"][0]["decision"] == "partial"
    assert [step["title"] for step in data["steps"]][1:4] == ["First appeal sent", "They're paying part of it", "Second appeal sent"]
    data = say(device[1], appeal_id, kind="decision", decision="no", on=ago(1))
    assert data["asks_another_appeal"] is False and data["route"] == "external" and data["next_level"]["deadline"]
    assert event(device[1], appeal_id, kind="second_appeal", channel="fax").status_code == 409  # two at most
    letter = words(device[1], appeal_id, "next_level")
    assert "The radiologist's reading fee ($640.00)" in letter and "again did not approve the rest" in letter


def test_letting_the_rest_go_and_changing_your_mind(device):
    appeal_id = started(device[1])
    say(device[1], appeal_id, on=ago(5), **PARTIAL)
    data = say(device[1], appeal_id, kind="remaining_closed")
    assert data["stage"] == "partial_closed" and data["current_step"] == "new_bill"
    data = undo(device[1], appeal_id, data["undo"]["event_id"]).json()["data"]
    assert data["stage"] == "partial"
    assert event(device[1], started(device[1]), kind="remaining_closed").status_code == 409


@pytest.mark.parametrize("plan, phrase", [
    ("employer", "independent external review"), ("medicaid", "State fair hearing"), ("medicare", "CMS-20033"),
    ("medicare_advantage", "Independent Review Entity automatically"), ("unknown", "independent external review")])
def test_the_letter_after_a_partial_yes_is_about_the_unpaid_part_only(device, plan, phrase):
    appeal_id = started(device[1], plan)
    say(device[1], appeal_id, on=ago(5), **PARTIAL)
    letter = words(device[1], appeal_id, "next_level", member_id="U1", claim_number="C9")
    assert phrase in letter and "Approved: The scan itself" in letter
    assert "Not approved or not paid: The radiologist's reading fee ($640.00)" in letter
    assert "only about the part" in letter and "medically necessary" not in letter
    assert "upholding the denial" not in letter and "Alex Rivera" in letter and "U1" in letter


def test_letters_name_no_part_or_amount_the_person_did_not_give(device):
    appeal_id = started(device[1])
    say(device[1], appeal_id, kind="decision", decision="partial", on=ago(5))
    for kind in ("next_level", "second_appeal"):
        letter = words(device[1], appeal_id, kind)
        assert "the rest of this claim" in letter and "Approved:" not in letter and "$" not in letter and "None" not in letter


def test_the_second_appeal_letter(device):
    appeal_id = started(device[1])
    say(device[1], appeal_id, on=ago(5), **PARTIAL)
    letter = words(device[1], appeal_id, "second_appeal")
    assert "second-level appeal" in letter and "29 CFR 2560.503-1" in letter and "only about the part" in letter
    say(device[1], appeal_id, kind="decision", decision="no", on=ago(5))
    letter = words(device[1], appeal_id, "second_appeal")
    assert "upholding the denial of MRI of the lower back" in letter and "only about the part" not in letter


# ── They asked for more ──

def test_what_they_asked_for_the_date_and_the_checklist(device):
    appeal_id = started(device[1])
    data = say(device[1], appeal_id, kind="decision", decision="more_info", on=ago(3), info_items=["records", "itemized_bill"],
               info_other=["The date my symptoms started"], info_due=ahead(12))
    info = data["info_request"]
    assert data["stage"] == "info_needed" and info["due"] == ahead(12) and info["days_left"] == 12
    assert [item["label"] for item in info["items"]] == ["Medical records or visit notes", "An itemized bill", "The date my symptoms started"]
    assert "They need your OK" in info["clock_note"]
    assert data["current_step"] == "decision"  # what an older app shows: "Did they answer?"
    data = say(device[1], appeal_id, kind="info_item", item="records")
    assert [item["done"] for item in data["info_request"]["items"]] == [True, False, False]
    assert add_pages(device[1], appeal_id, role="requested").status_code == 200
    data = say(device[1], appeal_id, kind="info_details", info_items=["records"], info_other=[], info_due=ahead(20))
    assert data["info_request"]["items"] == [{"key": "records", "label": "Medical records or visit notes", "role": "records", "done": True}]
    data = say(device[1], appeal_id, kind="info_sent", on=ago(1))
    assert data["stage"] == "info_sent" and data["decision_due"] == ahead(20)  # 60 days from sending: their question adds none
    data = say(device[1], appeal_id, kind="decision", decision="paid", on=ago(0), amount_paid=2840)
    assert data["stage"] == "paid" and data["info_request"] is None


def test_a_missing_date_is_asked_for_never_made_up(device):
    appeal_id = started(device[1])
    data = say(device[1], appeal_id, kind="decision", decision="more_info", on=ago(3))
    assert data["info_request"]["due"] is None and data["steps"][-2]["detail"] == "Add the date from their letter"
    row = client.get("/api/m/appeals", headers=device[1]).json()["data"]["appeals"][0]
    assert row["step_due"] is None
    assert "You asked for it by" not in words(device[1], appeal_id, "info_reply")


@pytest.mark.parametrize("plan, timing, extra", [("employer", "post_service", 0), ("medicaid", "post_service", 14),
                                                 ("medicare_advantage", "post_service", 0), ("medicare_advantage", "pre_service", 14)])
def test_only_some_plans_get_more_time_when_they_ask(device, plan, timing, extra):
    appeal_id = started(device[1], plan, timing)
    before = client.get(f"/api/m/appeals/{appeal_id}", headers=device[1]).json()["data"]["decision_due"]
    data = say(device[1], appeal_id, kind="decision", decision="more_info", on=ago(3))
    assert date.fromisoformat(data["decision_due"]) - date.fromisoformat(before) == timedelta(days=extra)


def test_the_cover_letter_says_what_is_there_and_what_is_not(device):
    appeal_id = started(device[1])
    say(device[1], appeal_id, kind="decision", decision="more_info", on=ago(3), info_items=["records", "form"], info_due=ahead(12))
    say(device[1], appeal_id, kind="info_item", item="records")
    page = add_pages(device[1], appeal_id, role="records").json()["data"]["files"][-1]["id"]
    letter = words(device[1], appeal_id, "info_reply", attachments=[page])
    here, missing = letter.split("Not included with this letter:")
    assert "- Medical records" in here and "- The form you sent me" in missing and "Medical records (1 page)" in missing
    due = date.fromisoformat(ahead(12))
    assert f"You asked for it by {due:%B} {due.day}, {due.year}." in letter


def test_the_answer_can_be_one_pdf_with_the_pages(device):
    appeal_id = started(device[1])
    say(device[1], appeal_id, kind="decision", decision="more_info", on=ago(3), info_items=["records"])
    page = add_pages(device[1], appeal_id, role="records").json()["data"]["files"][-1]["id"]
    url = f"/api/m/appeals/{appeal_id}/texts/info_reply/pdf"
    response = client.post(url, json={"name": "Alex Rivera", "attachments": [page]}, headers=device[1])
    assert response.status_code == 200 and len(PdfReader(io.BytesIO(response.content)).pages) == 2
    assert client.post(url, json={"name": " ", "attachments": []}, headers=device[1]).status_code == 400
    assert client.post(url, json={"name": "Alex", "attachments": [999999]}, headers=device[1]).status_code == 400
    assert client.post(f"/api/m/appeals/{appeal_id}/texts/representative/pdf", json={"name": "A"}, headers=device[1]).status_code == 404


def test_a_letter_with_no_office_named_is_not_printed(device):
    appeal_id = started(device[1], "medicaid")
    say(device[1], appeal_id, kind="decision", decision="no", on=ago(3))
    url = f"/api/m/appeals/{appeal_id}/texts/next_level/pdf"
    assert client.post(url, json={"name": "Alex Rivera"}, headers=device[1]).status_code == 400
    assert client.post(url, json={"name": "Alex Rivera", "recipient": "Texas HHSC Fair Hearings"}, headers=device[1]).status_code == 200


# ── Outside review ──

def at_review(headers, plan="employer", timing="post_service", **edits) -> int:
    appeal_id = started(headers, plan, timing, **edits)
    say(headers, appeal_id, kind="decision", decision="no", on=ago(20))
    say(headers, appeal_id, kind="next_level", on=ago(15))
    return appeal_id


def test_the_outside_review_is_followed_to_a_win(device):
    appeal_id = at_review(device[1], plan_funding="self_funded")
    data = client.get(f"/api/m/appeals/{appeal_id}", headers=device[1]).json()["data"]
    assert data["stage"] == "review_requested" and data["outside_review"]["due"] == ahead(30)
    assert data["outside_review"]["accept_by"] == outcome_rules.add_business_days(date.fromisoformat(ago(15)), 6).isoformat()
    data = say(device[1], appeal_id, kind="review", status="accepted", on=ago(10))
    assert data["stage"] == "review_accepted" and data["outside_review"]["due"] == ahead(35)
    assert "10 business days" in data["outside_review"]["meaning"]
    data = say(device[1], appeal_id, kind="review", status="won", on=ago(1), amount=2840)
    assert data["stage"] == "review_won" and data["outside_review"]["amount"] == 2840 and data["decision"] == "no"
    assert "without delay" in data["outside_review"]["meaning"] and data["current_step"] == "new_bill"
    assert data["outside_review"]["options"] == []


def test_a_request_turned_down_is_explained_and_can_be_made_again(device):
    appeal_id = at_review(device[1], plan_funding="self_funded")
    data = say(device[1], appeal_id, kind="review", status="refused", reason="incomplete", on=ago(8))
    outside = data["outside_review"]
    assert data["stage"] == "review_refused" and "48 hours" in outside["meaning"] and outside["can_ask_again"]
    assert data["next_level"]["deadline"] == ahead(100) and data["steps"][-1]["on"] == ahead(100)
    assert [option["key"] for option in outside["options"]] == ["labor"] and outside["options"][0]["phone"] == "1-866-444-3272"
    data = say(device[1], appeal_id, kind="next_level", on=ago(2))
    assert data["stage"] == "review_requested" and data["outside_review"]["refused_on"] is None


def test_after_the_deadline_a_refused_request_is_not_offered_again(device):
    appeal_id = started(device[1], "medicaid")
    client.patch(f"/api/m/appeals/{appeal_id}", json={}, headers=device[1])
    say(device[1], appeal_id, kind="decision", decision="no", on=ago(20), act_by=ago(2))
    say(device[1], appeal_id, kind="next_level", on=ago(10))
    data = say(device[1], appeal_id, kind="review", status="refused", reason="late", on=ago(1))
    assert data["outside_review"]["can_ask_again"] is False and data["steps"][-1]["on"] is None


@pytest.mark.parametrize("plan, funding, keys", [
    ("employer", "self_funded", ["labor", "lawyer", "bill"]), ("employer", "insured", ["complaint", "lawyer", "bill"]),
    ("employer", None, ["complaint", "labor", "lawyer", "bill"]), ("individual", None, ["complaint", "lawyer", "bill"]),
    ("medicare_advantage", None, ["hearing", "lawyer", "bill"]), ("medicare", None, ["hearing", "lawyer", "bill"]),
    ("medicaid", None, ["hearing", "lawyer", "bill"])])
def test_a_no_from_the_reviewer_leaves_honest_options_for_the_plan(device, plan, funding, keys):
    appeal_id = at_review(device[1], plan, **({"plan_funding": funding} if funding else {}))
    data = say(device[1], appeal_id, kind="review", status="lost", on=ago(4))
    options = data["outside_review"]["options"]
    assert data["stage"] == "review_lost" and [option["key"] for option in options] == keys
    if keys[0] == "complaint":
        assert "Texas" in options[0]["title"] and options[0]["url"]
    medicare = plan in ("medicare_advantage", "medicare")
    assert options[0]["by"] == (ahead(56) if medicare else None)
    assert data["outside_review"]["act_by"] == (ahead(56) if medicare else None)
    promises = " ".join(option["detail"] for option in options) + data["outside_review"]["meaning"]
    assert "you don't owe" not in promises.lower() and "%" not in promises


def test_a_printed_date_on_the_reviewers_letter_wins_and_a_partly_yes_keeps_options(device):
    appeal_id = at_review(device[1], "medicare_advantage")
    data = say(device[1], appeal_id, kind="review", status="partly", on=ago(4), amount=500, act_by=ahead(61))
    assert data["stage"] == "review_partly" and data["outside_review"]["act_by"] == ahead(61)
    assert data["outside_review"]["options"][0]["by"] == ahead(61) and "within 30 days" in data["outside_review"]["meaning"]


@pytest.mark.parametrize("plan, timing, days", [("employer", "post_service", 45), ("individual", "urgent", 45), ("medicare_advantage", "post_service", 60),
                                                ("medicare_advantage", "pre_service", 30), ("medicare", "post_service", 60), ("medicaid", "post_service", None)])
def test_when_the_outside_decision_is_due(plan, timing, days):
    start = date(2026, 12, 1)
    assert outcome_rules.review_due(plan, timing, start) == (start + timedelta(days=days) if days else None)


def test_who_runs_the_review_and_the_states_own_facts(device):
    data = say(device[1], started(device[1], "individual"), kind="decision", decision="no", on=ago(5))
    state = data["outside_review"]["state"]
    assert data["plan_kind"] == "individual" and state["name"] == "Texas" and state["page"] == "/external-review/texas/"
    data = say(device[1], started(device[1], "employer", plan_funding="self_funded"), kind="decision", decision="no", on=ago(5))
    assert data["outside_review"]["state"] is None and "your plan hires" in data["outside_review"]["who"]


def test_a_decision_about_enrollment_is_warned_about(device):
    appeal_id = started(device[1], "individual", category="coverage_ended")
    data = say(device[1], appeal_id, kind="decision", decision="no", on=ago(5))
    assert "may not qualify" in data["outside_review"]["eligibility"]


def test_a_scanned_final_no_goes_straight_to_outside_review(device, appeals_on):
    appeals_on["value"] = denial(is_final_decision=True)
    appeal_id = scan_denial(device[1])["id"]
    data = say(device[1], appeal_id, kind="sent", channel="fax", on=ago(3))
    assert data["stage"] == "review_requested" and data["steps"][-1]["title"] == "Independent review decision"
    assert event(device[1], appeal_id, kind="review", status="accepted", on=ago(2)).status_code == 200
    # An app from before this records the reviewer's answer as the decision: it reads the same.
    data = say(device[1], appeal_id, kind="decision", decision="paid", on=ago(1), amount_paid=2840)
    assert data["stage"] == "review_won" and data["outside_review"]["amount"] == 2840


def test_an_urgent_request_asks_for_a_fast_review(device):
    appeal_id = started(device[1], "individual", "urgent")
    say(device[1], appeal_id, kind="decision", decision="no", on=ago(5))
    assert "expedited review" in words(device[1], appeal_id, "next_level")


# ── Correcting, order and dates ──

def test_changing_the_answer_clears_what_no_longer_fits(device):
    appeal_id = at_review(device[1])
    say(device[1], appeal_id, kind="review", status="accepted", on=ago(10))
    data = say(device[1], appeal_id, kind="decision", decision="paid", on=ago(20))
    assert data["stage"] == "paid" and data["next_level"]["asked_on"] is None and data["outside_review"] is None
    # Fixing only the amount or the date keeps the rest.
    appeal_id = started(device[1])
    say(device[1], appeal_id, on=ago(20), **PARTIAL)
    say(device[1], appeal_id, kind="next_level", on=ago(15))
    data = say(device[1], appeal_id, kind="decision", decision="partial", amount_paid=1300, on=ago(19))
    assert data["stage"] == "review_requested" and data["partial"]["remaining"] == "The radiologist's reading fee"
    assert data["amount_paid"] == 1300


def test_undo_goes_back_one_entry_at_a_time(device):
    appeal_id = started(device[1])
    first = say(device[1], appeal_id, on=ago(20), another_appeal="yes", **PARTIAL)
    second = say(device[1], appeal_id, kind="second_appeal", channel="fax", on=ago(10))
    third = say(device[1], appeal_id, kind="decision", decision="no", on=ago(1))
    assert undo(device[1], appeal_id, second["undo"]["event_id"]).status_code == 409  # only the latest
    data = undo(device[1], appeal_id, third["undo"]["event_id"]).json()["data"]
    assert data["stage"] == "waiting" and data["level"] == 2
    assert undo(device[1], appeal_id, third["undo"]["event_id"]).status_code == 409  # a second tap does nothing
    data = undo(device[1], appeal_id, second["undo"]["event_id"]).json()["data"]
    assert data["stage"] == "partial" and data["partial"] == first["partial"] and data["sent_on"] == ago(40) and data["level"] == 1
    data = undo(device[1], appeal_id, first["undo"]["event_id"]).json()["data"]
    assert data["stage"] == "waiting" and data["undo"]["label"] == "I sent it"
    data = undo(device[1], appeal_id, data["undo"]["event_id"]).json()["data"]
    assert data["stage"] == "preparing" and data["undo"] is None
    assert undo(device[1], appeal_id, None).status_code == 409


def test_entries_from_before_undo_existed_are_left_alone(device):
    appeal_id = scan_denial(device[1])["id"]
    device_appeals.update(appeal_id, {"sent_on": ago(40), "sent_channel": "fax", "decision": "partial", "decision_on": ago(5), "amount_paid": 100})
    device_appeals.add_event(appeal_id, "decision", date.fromisoformat(ago(5)), decision="partial")
    data = client.get(f"/api/m/appeals/{appeal_id}", headers=device[1]).json()["data"]
    assert data["undo"] is None and data["stage"] == "partial" and data["partial"]["remaining"] is None


@pytest.mark.parametrize("payload", [
    {"kind": "decision", "decision": "no", "on": ago(50)},  # before it was sent
    {"kind": "decision", "decision": "partial", "on": ago(5), "act_by": ago(6)},
    {"kind": "decision", "decision": "partial", "on": ago(5), "act_by": "soon"},
    {"kind": "decision", "decision": "partial", "on": ago(5), "act_by": ahead(2000)},
    {"kind": "decision", "decision": "partial", "on": ago(5), "amount_remaining": "lots"},
    {"kind": "decision", "decision": "partial", "on": ago(5), "amount_remaining": -4},
    {"kind": "decision", "decision": "more_info", "on": ago(5), "info_items": ["my_password"]},
    {"kind": "decision", "decision": "more_info", "on": ago(5), "info_items": {"a": 1}},
])
def test_bad_dates_and_amounts_are_refused_and_change_nothing(device, payload):
    appeal_id = started(device[1])
    assert event(device[1], appeal_id, **payload).status_code == 400
    assert client.get(f"/api/m/appeals/{appeal_id}", headers=device[1]).json()["data"]["stage"] == "waiting"


def test_steps_out_of_order_are_refused(device):
    appeal_id = started(device[1])
    for payload in ({"kind": "review", "status": "won"}, {"kind": "info_sent"}, {"kind": "info_item", "item": "records"},
                    {"kind": "info_details", "info_due": ahead(3)}, {"kind": "second_appeal", "channel": "fax"}, {"kind": "next_level"}):
        assert event(device[1], appeal_id, **payload).status_code == 409, payload
    for kind in ("next_level", "second_appeal", "info_reply"):
        assert text(device[1], appeal_id, kind).status_code == 409
    appeal_id = at_review(device[1])
    assert event(device[1], appeal_id, kind="review", status="maybe").status_code == 400
    assert event(device[1], appeal_id, kind="review", status="won", on=ago(16)).status_code == 400  # before it was asked for


def test_two_people_saving_at_once_do_not_overwrite_each_other(device):
    appeal_id = started(device[1])
    stale = device_appeals.get(device[0], appeal_id)
    say(device[1], appeal_id, kind="decision", decision="no", on=ago(5))
    assert outcomes.record(stale, "decision", date.fromisoformat(ago(5)), {"decision": "paid", "decision_on": ago(5)}) is False
    assert device_appeals.get(device[0], appeal_id)["decision"] == "no"


# ── Who may touch it ──

def test_another_device_is_refused_and_a_helper_sees_and_changes_the_same_state(device):
    appeal_id = started(device[1])
    say(device[1], appeal_id, on=ago(5), **PARTIAL)
    code = client.post(f"/api/m/appeals/{appeal_id}/invite", headers=device[1]).json()["data"]["code"]
    _, helper = new_device()
    _, stranger = new_device()
    client.post("/api/m/appeals/join", json={"code": code}, headers=helper)
    owner_view = client.get(f"/api/m/appeals/{appeal_id}", headers=device[1]).json()["data"]
    helper_view = client.get(f"/api/m/appeals/{appeal_id}", headers=helper).json()["data"]
    assert {**owner_view, "is_owner": None} == {**helper_view, "is_owner": None}
    event_id = owner_view["undo"]["event_id"]
    for response in (event(stranger, appeal_id, kind="next_level"), undo(stranger, appeal_id, event_id), text(stranger, appeal_id, "next_level"),
                     client.post(f"/api/m/appeals/{appeal_id}/texts/next_level/pdf", json={"name": "X"}, headers=stranger)):
        assert response.status_code == 404
    data = say(helper, appeal_id, kind="next_level", on=ago(2))
    assert data["stage"] == "review_requested"
    assert client.get(f"/api/m/appeals/{appeal_id}", headers=device[1]).json()["data"]["stage"] == "review_requested"
    assert undo(helper, appeal_id, data["undo"]["event_id"]).status_code == 200


def test_an_event_from_another_appeal_cannot_be_undone(device):
    first, second = started(device[1]), started(device[1])
    other = client.get(f"/api/m/appeals/{second}", headers=device[1]).json()["data"]["undo"]["event_id"]
    assert undo(device[1], first, other).status_code == 409


def test_deleting_the_appeal_deletes_what_was_said_about_it(device):
    appeal_id = started(device[1])
    say(device[1], appeal_id, on=ago(5), **PARTIAL)
    assert client.delete(f"/api/m/appeals/{appeal_id}", headers=device[1]).status_code == 200
    with get_db() as db:
        assert db.execute("SELECT COUNT(*) FROM appeal_events WHERE appeal_id = ?", (appeal_id,)).fetchone()[0] == 0


# ── Old apps, the website and the concierge service ──

def test_older_apps_still_get_a_current_step_they_know(device):
    known = {"provider", "send", "mailing", "decision", "next_level", "new_bill"}
    for plan in PLANS:
        appeal_id = started(device[1], plan)
        seen = [say(device[1], appeal_id, kind="decision", decision="more_info", on=ago(30)), say(device[1], appeal_id, kind="info_sent", on=ago(29)),
                say(device[1], appeal_id, on=ago(20), **PARTIAL), say(device[1], appeal_id, kind="next_level", on=ago(15))]
        seen += [say(device[1], appeal_id, kind="review", status=status, on=ago(5)) for status in outcome_rules.REVIEW_STATUSES]
        assert {data["current_step"] for data in seen} <= known, plan
        assert all(data["stage"] in outcomes.STAGES for data in seen)


def test_the_website_shows_and_records_the_same_stages(web):
    page = browser()
    appeal_id = upload(page)
    device_appeals.update(appeal_id, {"plan_type": "employer"})
    buy(page, web["stripe"], appeal_id, "all_in")
    url = f"/appeals/case/{appeal_id}"

    def record(**data):
        response = page.post(f"{url}/event", data=data, follow_redirects=True)
        assert response.status_code == 200, response.text
        return response.text
    record(kind="sent", channel="fax", on=ago(40))
    assert page.post(f"{url}/event", data={"kind": "decision", "decision": "no"}).status_code == 400  # no date, no guess
    shown = record(kind="decision", decision="more_info", on=ago(20), details="My visit notes", act_by=ahead(9))
    assert "Send what they asked for" in shown and "My visit notes" in shown
    assert "My visit notes" in page.get(f"{url}/text/info_reply").text
    assert "You sent what they asked for" in record(kind="info_sent", on=ago(18))
    shown = record(kind="decision", decision="partial", on=ago(10), details="<b>The reading fee</b>")
    assert "still contest the rest" in shown and "&lt;b&gt;The reading fee" in shown and "<b>The reading" not in shown
    assert "The reading fee" in page.get(f"{url}/text/next_level").text
    assert "Independent review: requested" in record(kind="next_level", on=ago(8))
    shown = record(kind="review", status="lost", on=ago(1))
    assert "The reviewer agreed with your plan" in shown and "Talk to a lawyer" in shown
    event_id = outcomes.last_undoable(appeal_id)["event_id"]
    assert browser().post(f"{url}/undo", data={"event_id": event_id}).status_code == 404  # another browser
    assert "Taken back." in page.post(f"{url}/undo", data={"event_id": event_id}, follow_redirects=True).text
    assert outcomes.stage(row_of(appeal_id)) == "review_requested"


def test_website_reminders_follow_the_new_dates(web, monkeypatch):
    sent = []
    monkeypatch.setattr(web_appeals.email_service, "send_email", lambda to, subject, html, text=None: sent.append((subject, text)) or True)
    page = browser()
    appeal_id = upload(page)
    device_appeals.update(appeal_id, {"plan_type": "employer", "sent_on": ago(40), "sent_channel": "fax", "web_email": "a@example.com",
                                      "web_email_token": "t", "decision": "more_info", "decision_on": ago(3), "info_due": ahead(10)})
    today = device_appeals._today()
    assert web_appeals.send_due_emails(today) == 1 and web_appeals.send_due_emails(today) == 0
    assert sent[0][0] == "Your insurer is waiting for something" and "Ambetter" not in sent[0][1]
    assert web_appeals.send_due_emails(today + timedelta(days=8)) == 1  # and again close to the day
    device_appeals.update(appeal_id, {"info_sent_on": ago(0)})
    assert web_appeals.send_due_emails(today + timedelta(days=9)) == 0  # answered: nothing more
    device_appeals.update(appeal_id, {"decision": "partial", "next_level_printed": ahead(12)})
    assert web_appeals.send_due_emails(today) == 1 and "next step" in sent[-1][1]
    device_appeals.update(appeal_id, {"next_level_on": ago(0)})
    assert web_appeals.send_due_emails(today + timedelta(days=10)) == 0


def test_a_concierge_partial_also_has_an_outside_review_date():
    case = {"denial_date": "2026-05-01", "plan_type": "employer", "service_timing": "post_service", "sent_at": None}
    for outcome, expected in (("upheld", date(2026, 9, 29)), ("partial", date(2026, 9, 29)), ("overturned", None)):
        assert appeals.deadlines({**case, "outcome": outcome, "decided_at": "2026-06-01"})["external_review_by"] == expected


def test_no_letter_or_screen_text_promises_or_represents(device):
    for plan in PLANS:
        appeal_id = started(device[1], plan)
        say(device[1], appeal_id, on=ago(5), **PARTIAL)
        everything = words(device[1], appeal_id, "next_level") + words(device[1], appeal_id, "second_appeal") + str(outcome_rules.review_facts(plan))
        for phrase in ("on behalf of", "my client", "you will win", "guarantee", "don't owe"):
            assert phrase not in everything.lower(), (plan, phrase)
