"""Fixes from the December audit: address calls, connected calls, side letters, and how hospital data reads."""

import json

import pytest

import bill_contact
import billing_directory
import config
import hold_call_ai
import hold_calls
import mail_letter
import mobile_purchases
from db import get_db
from hospital_seo import display_street, state_display_name
from tests.test_hold_calls import HOSPITAL, RECORDED_CALL, USER, WEEKDAY_NOON_UTC, client, paid_bill_for_new_device, sent, setup, status_of  # noqa: F401


@pytest.fixture
def address_calls(monkeypatch):
    match = lambda *a, **k: {"facility_id": "F9", "name": "Memorial Regional Hospital"}  # noqa: E731
    for module in (bill_contact, billing_directory, hold_calls):
        monkeypatch.setattr(module, "find_hospital_match", match)
    monkeypatch.setattr(config, "ADDRESS_CALLS_ENABLED", True)
    monkeypatch.setattr(hold_call_ai, "_ask", lambda *a, **k: (_ for _ in ()).throw(RuntimeError("offline")))
    with get_db() as db:
        db.execute("DELETE FROM billing_address_reports")


def feed(call_id):
    for text in RECORDED_CALL:
        hold_calls.handle_utterance(call_id, text, lambda t: "2" if "press" in t.lower() else "WAIT", lambda t: "this is maria" in t.lower())


def test_an_address_call_dials_the_known_number_not_one_the_app_sends(sent, address_calls):
    device_id, bill_id, _ = paid_bill_for_new_device()
    with get_db() as db:
        db.execute("UPDATE bills SET billing_phone = '(305) 555-0199' WHERE id = ?", (bill_id,))
    call_id = hold_calls.request_call(device_id, bill_id, "(212) 555-0000", USER, now=WEEKDAY_NOON_UTC, purpose="address")["call_id"]
    assert status_of(call_id)["hospital_number"] == "+13055550199"


def test_no_known_number_means_no_address_call(sent, address_calls, monkeypatch):
    device_id, bill_id, _ = paid_bill_for_new_device()
    monkeypatch.setattr(hold_calls, "known_billing_number", lambda bill_id: None)
    with pytest.raises(hold_calls.HoldCallError) as refused:
        hold_calls.request_call(device_id, bill_id, HOSPITAL, USER, now=WEEKDAY_NOON_UTC, purpose="address")
    assert refused.value.status == 409


def test_a_handoff_with_no_hold_call_left_thanks_them_and_hangs_up(sent, address_calls, monkeypatch):
    device_id, bill_id, _ = paid_bill_for_new_device()
    monkeypatch.setattr(hold_calls, "known_billing_number", lambda bill_id: "+16195550142")
    call_id = hold_calls.request_call(device_id, bill_id, HOSPITAL, USER, now=WEEKDAY_NOON_UTC, purpose="address")["call_id"]
    feed(call_id)
    monkeypatch.setattr(hold_calls, "entitlement", lambda device_id, bill_id: None)  # their hold call went elsewhere meanwhile
    reply = hold_calls.handle_answer(call_id, "I'll need to verify the patient's date of birth first.", hold_call_ai.extract_address)
    assert "<Hangup/>" in reply and "<Conference" not in reply
    assert status_of(call_id)["status"] == "failed" and status_of(call_id)["end_reason"] == "needs_patient"
    assert not [item for item in sent if item[0] == "call" and item[1] == "+16195550100"]


def test_address_calls_are_limited_per_bill(sent, address_calls, monkeypatch):
    device_id, bill_id, _ = paid_bill_for_new_device()
    monkeypatch.setattr(hold_calls, "known_billing_number", lambda bill_id: "+16195550142")
    for _ in range(config.ADDRESS_CALLS_PER_BILL):
        call_id = hold_calls.request_call(device_id, bill_id, HOSPITAL, USER, now=WEEKDAY_NOON_UTC, purpose="address")["call_id"]
        hold_calls.finish(call_id, "failed", "test")
    with pytest.raises(hold_calls.HoldCallError) as refused:
        hold_calls.request_call(device_id, bill_id, HOSPITAL, USER, now=WEEKDAY_NOON_UTC, purpose="address")
    assert refused.value.status == 429


def test_a_connected_call_that_ends_stays_counted_and_isnt_reaped(sent):
    device_id, bill_id, _ = paid_bill_for_new_device()
    call_id = hold_calls.request_call(device_id, bill_id, HOSPITAL, USER, now=WEEKDAY_NOON_UTC)["call_id"]
    hold_calls.log_status(call_id, "connected")
    hold_calls.call_ended(call_id, "completed")
    with get_db() as db:
        db.execute("UPDATE hold_calls SET created_at = datetime('now', '-1 day') WHERE id = ?", (call_id,))
    hold_calls.reap_stale_calls()
    assert status_of(call_id)["status"] == "connected" and status_of(call_id)["ended_at"]
    assert hold_calls.connected_calls(bill_id) == 1  # the included call stays used
    with get_db() as db:  # and a new call isn't blocked as "already in progress"
        assert not db.execute(f"SELECT 1 FROM hold_calls WHERE device_id = ? AND status IN ({hold_calls._marks()}) AND ended_at IS NULL",
                              (device_id, *hold_calls.ACTIVE_STATUSES)).fetchone()


def test_a_second_copy_of_a_side_letter_is_refused_while_the_first_is_on_its_way(monkeypatch):
    import mail_orders
    import mobile_mail_routes
    monkeypatch.setattr(mail_orders, "is_enabled", lambda: True)
    device_id, bill_id, _ = paid_bill_for_new_device()
    with get_db() as db:
        db.execute("INSERT INTO mail_orders (public_id, device_id, bill_id, kind, status, letter_text, sender_json, recipient_json, "
                   "consent_version, approved_at, amount_cents) VALUES (?, ?, ?, 'settlement', 'in_transit', 'x', '{}', '{}', ?, "
                   "datetime('now'), 1499)", (f"dup-{bill_id}", device_id, bill_id, config.MAIL_CONSENT_VERSION))
    with pytest.raises(Exception) as refused:
        mobile_mail_routes._refuse_unmailable(bill_id, device_id, {"kind": "settlement", "consent_version": config.MAIL_CONSENT_VERSION})
    assert getattr(refused.value, "status_code", None) == 409


def test_hospital_addresses_and_territories_read_properly():
    assert display_street("1611 NW 12TH AVE") == "1611 NW 12th Ave"
    assert display_street("3710 SW US VETERANS HOSPITAL RD") == "3710 SW US Veterans Hospital Rd"
    assert display_street("2 MCHENRY ST") == "2 McHenry St"
    assert display_street("PO BOX 9") == "PO Box 9"
    assert display_street("12 Main St") == "12 Main St"  # already written properly: left alone
    assert state_display_name("PR") == "Puerto Rico"


def test_appeal_letter_blanks_in_other_capitals_are_filled_from_the_addresses():
    sender = {"name": "Sam Lee", "line1": "1 Main St", "line2": "", "city": "Austin", "state": "TX", "zip": "78701"}
    insurer = {"name": "Acme Health", "line1": "PO Box 5", "line2": "", "city": "Dallas", "state": "TX", "zip": "75201"}
    text = mail_letter.prepare_text("[Your name]\n[YOUR ADDRESS]\n\n[Insurance company]\n[APPEALS ADDRESS]", sender, insurer)
    assert mail_letter.blanks_left(text) == []
    assert "Sam Lee\n1 Main St\nAustin, TX 78701" in text and "Acme Health\nPO Box 5\nDallas, TX 75201" in text
