"""The billing-office directory learned from use, and the address call that asks a billing office for its dispute address."""

import json

import pytest

import bill_contact
import billing_directory
import compliance
import config
import contributors
import hold_call_ai
import hold_calls
import mail_orders
import mobile_purchases
from db import get_db
from tests.test_hold_calls import HOSPITAL, RECORDED_CALL, USER, WEEKDAY_NOON_UTC, client, paid_bill_for_new_device, sent, setup, status_of  # noqa: F401

PO_BOX = {"line1": "P.O. Box 4410", "line2": "", "city": "Hollywood", "state": "FL", "zip": "33021"}
STREET = {"line1": "3501 Johnson Street", "line2": "", "city": "Hollywood", "state": "FL", "zip": "33021"}


@pytest.fixture(autouse=True)
def one_hospital(monkeypatch):
    """Every bill in these tests is from facility F1."""
    match = lambda *a, **k: {"facility_id": "F1", "name": "Memorial Regional Hospital"}  # noqa: E731
    for module in (bill_contact, billing_directory, hold_calls):
        monkeypatch.setattr(module, "find_hospital_match", match)
    monkeypatch.setattr(contributors, "has_paid", lambda who: True)  # who may vouch has its own tests below
    monkeypatch.setattr(config, "DIRECTORY_MIN_BILLS", 2)
    monkeypatch.setattr(config, "ADDRESS_CALLS_ENABLED", True)
    monkeypatch.setattr(hold_calls, "known_billing_number", lambda bill_id: HOSPITAL)  # the number on the bill or in the directory
    monkeypatch.setattr(hold_call_ai, "_ask", lambda *a, **k: (_ for _ in ()).throw(RuntimeError("offline")))  # the rules alone
    with get_db() as db:
        db.execute("DELETE FROM billing_address_reports")
        db.execute("DELETE FROM hospital_menu_paths")


# ── The directory ──────────────────────────────────────────────────────────────

def test_one_bill_isnt_enough_but_two_are():
    billing_directory.record("F1", PO_BOX, "bill", "bill:1", 1)
    assert billing_directory.best_address("F1") is None
    billing_directory.record("F1", {**PO_BOX, "line1": "PO BOX 4410"}, "bill", "bill:2", 2)  # same box, written differently
    found = billing_directory.best_address("F1")
    assert found["source"] == "bill" and "2 BillKarma users" in found["label"]


def test_one_persons_bills_count_once():
    billing_directory.record("F1", PO_BOX, "bill", "bill:1", 1, "phone-a")
    billing_directory.record("F1", PO_BOX, "bill", "bill:2", 2, "phone-a")
    assert billing_directory.best_address("F1") is None  # two statements, one person
    billing_directory.record("F1", PO_BOX, "bill", "bill:3", 3, "phone-b")
    assert billing_directory.best_address("F1")["source"] == "bill"


def test_a_typed_address_needs_letters_from_two_people_unless_bills_print_it():
    billing_directory.record("F1", PO_BOX, "delivered", "order:1", 1, "phone-a")
    billing_directory.record("F1", PO_BOX, "delivered", "order:2", 2, "phone-a")
    assert billing_directory.best_address("F1") is None  # one person's letters, to an address they typed
    billing_directory.record("F1", PO_BOX, "delivered", "order:3", 3, "phone-b")
    assert billing_directory.best_address("F1")["source"] == "delivered"
    with get_db() as db:
        db.execute("DELETE FROM billing_address_reports")
    billing_directory.record("F1", STREET, "bill", "bill:4", 4, "phone-c")
    billing_directory.record("F1", STREET, "delivered", "order:5", 5, "phone-a")
    assert billing_directory.best_address("F1")["source"] == "delivered"  # the bill printed it too


def test_delete_my_data_takes_what_a_phone_taught_but_keeps_the_office_answer():
    billing_directory.record("F1", PO_BOX, "delivered", "order:1", 1, "phone-a")
    billing_directory.record("F1", STREET, "call", "call:1", 1, "phone-a")
    billing_directory.forget_reporter("phone-a")
    with get_db() as db:
        rows = db.execute("SELECT source, reporter FROM billing_address_reports").fetchall()
    assert [(r["source"], r["reporter"]) for r in rows] == [("call", None)]


def test_the_same_bill_counts_once():
    billing_directory.record("F1", PO_BOX, "bill", "bill:1", 1)
    billing_directory.record("F1", PO_BOX, "bill", "bill:1", 1)
    assert billing_directory.best_address("F1") is None


def test_a_delivered_letter_beats_bills_and_a_returned_one_rules_the_address_out():
    for n in (1, 2, 3):
        billing_directory.record("F1", STREET, "bill", f"bill:{n}", n)
    billing_directory.record("F1", PO_BOX, "delivered", "order:9", 4)
    billing_directory.record("F1", PO_BOX, "delivered", "order:11", 6)
    assert billing_directory.best_address("F1")["address"]["line1"] == "P.O. Box 4410"
    billing_directory.record("F1", PO_BOX, "returned", "order:10", 5)
    assert billing_directory.best_address("F1")["address"]["line1"] == "3501 Johnson Street"


def test_a_phone_confirmation_beats_everything_and_outlives_the_bill():
    billing_directory.record("F1", STREET, "delivered", "order:1", 1)
    billing_directory.record("F1", PO_BOX, "call", "call:1", 2)
    billing_directory.record("F1", PO_BOX, "bill", "bill:2", 2)
    assert billing_directory.best_address("F1")["source"] == "call"
    with get_db() as db:
        for statement in compliance.DELETE_BILL_ROWS:
            if "billing_address_reports" in statement:
                db.execute(statement, (2,))
        rows = db.execute("SELECT source, bill_id FROM billing_address_reports WHERE facility_id = 'F1' ORDER BY source").fetchall()
    assert [(r["source"], r["bill_id"]) for r in rows] == [("call", None), ("delivered", 1)]


def test_a_delivered_hospital_letter_is_learned_but_an_insurer_letter_isnt(monkeypatch):
    monkeypatch.setattr(billing_directory, "facility_for_bill", lambda bill_id: "F1")
    order = {"id": 5, "bill_id": 7, "kind": "dispute", "appeal_id": None, "recipient_json": json.dumps({"name": "Billing", **PO_BOX})}
    assert billing_directory.record_mail_result(order, "delivered")
    assert billing_directory.record_mail_result({**order, "id": 8, "bill_id": 9}, "delivered")  # a second person's letter
    assert not billing_directory.record_mail_result({**order, "id": 6, "appeal_id": 3}, "delivered")
    billing_directory.record_mail_result({**order, "id": 7, "kind": "collector", "recipient_json": json.dumps({"name": "Acme", **STREET})}, "delivered")
    assert billing_directory.best_address("F1")["address"]["line1"] == "P.O. Box 4410"  # a collector's letter isn't the hospital's


def test_mail_options_suggests_the_learned_address_when_the_bill_prints_none(monkeypatch):
    monkeypatch.setattr(mail_orders, "is_enabled", lambda: True)
    device_id, bill_id, headers = paid_bill_for_new_device()
    with get_db() as db:
        db.execute("UPDATE bills SET billing_address = NULL WHERE id = ?", (bill_id,))
    billing_directory.record("F1", PO_BOX, "delivered", "order:1", None, "phone-a")
    billing_directory.record("F1", PO_BOX, "delivered", "order:2", None, "phone-b")
    config_enabled = client.get(f"/api/m/bills/{bill_id}/mail-options", headers=headers).json()["data"]
    assert config_enabled["recipient_source"] == "verified"
    assert config_enabled["recipient"]["line1"] == "P.O. Box 4410" and "delivered" in config_enabled["recipient_note"]


# ── The address call ───────────────────────────────────────────────────────────

def feed(call_id, lines):
    for text in lines:
        hold_calls.handle_utterance(call_id, text, lambda t: "2" if "press" in t.lower() else "WAIT", lambda t: "this is maria" in t.lower())


def start_address_call(device_id, bill_id):
    return hold_calls.request_call(device_id, bill_id, HOSPITAL, USER, now=WEEKDAY_NOON_UTC, purpose="address")


def test_the_office_says_the_address_confirms_it_and_everyone_gets_it(sent):
    device_id, bill_id, _ = paid_bill_for_new_device()
    call_id = start_address_call(device_id, bill_id)["call_id"]
    feed(call_id, RECORDED_CALL)
    assert status_of(call_id)["status"] == "asking"
    ask = [item for item in sent if item[0] == "update"][-1][2]
    assert "transcribed" in ask and "<Gather" in ask and "/api/hold/answer/" in ask
    assert not [item for item in sent if item[0] == "call" and item[1] == "+16195550100"]  # the patient isn't rung

    read_back = hold_calls.handle_answer(call_id, "Sure, it's PO Box 4410, Hollywood, FL 33021.", hold_call_ai.extract_address)
    assert "Is that right" in read_back and "3 3 0 2 1" in read_back and status_of(call_id)["status"] == "confirming"
    goodbye = hold_calls.handle_confirm(call_id, "Yes, that's right.", hold_call_ai.is_yes)
    assert "<Hangup/>" in goodbye
    row = status_of(call_id)
    assert row["status"] == "found" and json.loads(row["found_address"])["line1"] == "P.O. Box 4410"
    assert billing_directory.best_address("F1")["source"] == "call"
    assert hold_calls.entitlement(device_id, bill_id) == "included"  # the hold call is still there
    second_device, second_bill, _ = paid_bill_for_new_device()
    with pytest.raises(hold_calls.HoldCallError) as refused:
        start_address_call(second_device, second_bill)
    assert refused.value.status == 409  # the next patient doesn't need a call


def test_when_the_office_needs_the_patient_the_patient_is_rung_in(sent):
    device_id, bill_id, _ = paid_bill_for_new_device()
    call_id = start_address_call(device_id, bill_id)["call_id"]
    feed(call_id, RECORDED_CALL)
    handoff = hold_calls.handle_answer(call_id, "I'll need to verify the patient's date of birth first.", hold_call_ai.extract_address)
    assert "<Conference" in handoff and config.ADDRESS_CALL_HANDOFF.split(".")[0] in handoff
    assert status_of(call_id)["status"] == "connecting"
    assert [item for item in sent if item[0] == "call"][-1][1] == "+16195550100"


def test_two_unclear_answers_hand_off_and_a_no_asks_again(sent):
    device_id, bill_id, _ = paid_bill_for_new_device()
    call_id = start_address_call(device_id, bill_id)["call_id"]
    feed(call_id, RECORDED_CALL)
    hold_calls.handle_answer(call_id, "It's 3501 Johnson Street, Hollywood, FL 33021", hold_call_ai.extract_address)
    again = hold_calls.handle_confirm(call_id, "No, sorry, that's the hospital.", hold_call_ai.is_yes)
    assert "full mailing address" in again and status_of(call_id)["status"] == "asking"
    handoff = hold_calls.handle_answer(call_id, "Hmm, let me check.", hold_call_ai.extract_address)
    assert "<Conference" in handoff and status_of(call_id)["status"] == "connecting"
    assert billing_directory.best_address("F1") is None


def test_a_hang_up_mid_question_fails_without_using_anything(sent):
    device_id, bill_id, _ = paid_bill_for_new_device()
    call_id = start_address_call(device_id, bill_id)["call_id"]
    feed(call_id, RECORDED_CALL)
    hold_calls.call_ended(call_id, "completed")
    assert status_of(call_id)["status"] == "failed" and hold_calls.entitlement(device_id, bill_id) == "included"


def test_an_address_call_needs_a_paid_report_and_the_switch_on(sent, monkeypatch):
    device_id, bill_id, headers = paid_bill_for_new_device()
    monkeypatch.setattr(hold_calls.report, "is_paid", lambda bill: False)
    monkeypatch.setattr(mobile_purchases, "plus_is_active", lambda device: False)
    response = client.post(f"/api/m/bills/{bill_id}/address-call", json={"hospital_number": HOSPITAL, "user_number": USER}, headers=headers)
    assert response.status_code == 402
    monkeypatch.setattr(config, "ADDRESS_CALLS_ENABLED", False)
    assert hold_calls.address_call_offer(device_id, bill_id) is None


def test_the_route_is_signed_and_answers_with_twiml(sent):
    device_id, bill_id, _ = paid_bill_for_new_device()
    call_id = start_address_call(device_id, bill_id)["call_id"]
    assert client.post(f"/api/hold/answer/{call_id}", data={"SpeechResult": "PO Box 1"}).status_code == 403  # unsigned


# ── Learning the menu, and only giving back what was bought ────────────────────

def test_a_learned_menu_path_is_used_without_asking_the_model(sent):
    device_id, bill_id, _ = paid_bill_for_new_device()
    with get_db() as db:
        db.execute("INSERT INTO hospital_menu_paths (facility_id, menu_path) VALUES ('F1', '3')")
    call_id = hold_calls.request_call(device_id, bill_id, HOSPITAL, USER, now=WEEKDAY_NOON_UTC)["call_id"]
    hold_calls.handle_utterance(call_id, "For billing press 2, for records press 3.", lambda t: "2", lambda t: False)
    assert status_of(call_id)["menu_path"] == "3"


def test_a_failed_included_call_doesnt_give_back_an_old_purchased_credit(sent):
    device_id, bill_id, _ = paid_bill_for_new_device()
    with get_db() as db:
        db.execute("INSERT INTO hold_call_credits (transaction_id, device_id, used) VALUES ('t1', ?, 1)", (device_id,))
    call_id = hold_calls.request_call(device_id, bill_id, HOSPITAL, USER, now=WEEKDAY_NOON_UTC)["call_id"]
    hold_calls.call_ended(call_id, "completed")
    assert hold_calls.credits_available(device_id) == 0


# ── Reading what was said ──────────────────────────────────────────────────────

def test_the_rules_read_an_address_a_yes_and_a_request_for_the_patient():
    assert hold_call_ai.extract_address("Send it to P.O. Box 4410, Hollywood, FL 33021") == PO_BOX
    assert hold_call_ai.extract_address("Our address is 12 Main Street, Suite 200, Dallas, TX 75201")["line2"] == "Suite 200"
    assert hold_call_ai.extract_address("I can't give that out without the patient's date of birth") == "PATIENT"
    assert hold_call_ai.extract_address("One moment please") is None
    assert hold_call_ai.is_yes("Yep, that's it") is True and hold_call_ai.is_yes("No, it's box 4411") is False
    assert hold_call_ai.is_yes("Hmm") is None


def test_the_daily_backfill_learns_from_older_bills_and_delivered_letters(monkeypatch):
    monkeypatch.setattr(billing_directory, "facility_for_bill", lambda bill_id: "F1")
    _, first, _ = paid_bill_for_new_device()
    _, second, _ = paid_bill_for_new_device()
    with get_db() as db:
        db.execute("DELETE FROM billing_address_reports")
        db.execute("UPDATE bills SET billing_address = 'P.O. Box 4410, Hollywood, FL 33021' WHERE id IN (?, ?)", (first, second))
    assert billing_directory.backfill()["bills"] >= 2
    assert billing_directory.best_address("F1")["address"]["line1"] == "P.O. Box 4410"
    assert billing_directory.backfill()["bills"] == 0  # the full pass over old bills runs once


def test_collector_addresses_are_learned_from_delivered_letters_by_name():
    acme = {"name": "Acme Recovery, LLC", **PO_BOX}
    order = {"id": 31, "bill_id": None, "kind": "collector", "appeal_id": None, "recipient_json": json.dumps(acme)}
    assert billing_directory.record_mail_result(order, "delivered")
    assert billing_directory.collector_address("ACME RECOVERY") is None  # one letter to an address someone typed
    assert billing_directory.record_mail_result({**order, "id": 34}, "delivered")
    assert billing_directory.collector_address("ACME RECOVERY")["address"]["line1"] == "P.O. Box 4410"
    assert billing_directory.collector_address("Acme Collections") is None
    billing_directory.record_mail_result({**order, "id": 32}, "returned")
    assert billing_directory.collector_address("Acme Recovery") is None


def test_the_collector_lookup_route_sends_back_only_the_address(sent):
    for order_id in (33, 35):
        billing_directory.record_mail_result({"id": order_id, "bill_id": None, "kind": "collector", "appeal_id": None,
                                              "recipient_json": json.dumps({"name": "Acme Recovery", **PO_BOX})}, "delivered")
    _, _, headers = paid_bill_for_new_device()
    found = client.get("/api/m/collector/known-address", params={"name": "acme recovery llc"}, headers=headers).json()["data"]
    assert found["address"]["zip"] == "33021" and "delivered" in found["label"]
    assert client.get("/api/m/collector/known-address", params={"name": "acme"}).status_code == 401


# ── Nobody can send other patients' letters to a mailbox of their own ──────────

def test_free_scans_never_suggest_an_address(monkeypatch):
    monkeypatch.setattr(contributors, "has_paid", lambda who: False)
    for n in range(20):
        billing_directory.record("F1", PO_BOX, "bill", f"bill:{n}", n, f"phone-{n}")
    billing_directory.record("F1", PO_BOX, "bill", "bill:99", 99)  # a bill whose owner isn't known yet
    assert billing_directory.best_address("F1") is None


def test_one_paying_person_cannot_vouch_alone():
    billing_directory.record("F1", PO_BOX, "bill", "bill:1", 1, "phone-a")
    billing_directory.record("F1", PO_BOX, "delivered", "order:1", 1, "phone-a")
    assert billing_directory.best_address("F1") is None


def test_the_shipped_setting_asks_for_three_paying_people():
    import importlib
    assert importlib.import_module("config").DIRECTORY_MIN_BILLS == 2  # patched here
    assert "DIRECTORY_MIN_BILLS = 3" in open(config.__file__).read()
