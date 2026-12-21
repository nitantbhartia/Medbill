"""Regressions from the feature audit: a helper's purchase, returned letters, savings on a settled bill, duplicate hospitals,
balances and claims in letters, and refunds for calls that never connected."""

from datetime import date, datetime, timedelta, timezone

import pytest

import appeal_case_letter
import assistance_application
import config
import debt_fighter
import device_appeals
import hold_calls
import mail_orders
import mail_tracking
import mobile_purchases
import own_price
import price_shopper
import settlement
from db import get_db
from tests.test_appeals import appeals_on, device, scan_denial  # noqa: F401
from tests.test_mobile_routes import client, mobile_setup, new_device  # noqa: F401
from tests.test_own_price import bill  # noqa: F401
from validators.nsa import surprise_bill_kinds


def test_a_helper_who_pays_unlocks_the_letter(device, monkeypatch):  # noqa: F811
    _, owner = device
    appeal = scan_denial(owner)
    code = client.post(f"/api/m/appeals/{appeal['id']}/invite", headers=owner).json()["data"]["code"]
    helper_id, helper = new_device()
    client.post("/api/m/appeals/join", json={"code": code}, headers=helper)
    asked = []
    monkeypatch.setattr(mobile_purchases, "_transaction_is_genuine", lambda who, transaction: asked.append(who) or True)
    paid = client.post(f"/api/m/appeals/{appeal['id']}/unlock", json={"transaction_id": "tx-helper"}, headers=helper)
    assert paid.status_code == 200 and paid.json()["data"]["unlocked"] is True
    assert asked == [helper_id]  # the purchase is checked against the phone that paid
    _, stranger = new_device()
    assert client.post(f"/api/m/appeals/{appeal['id']}/unlock", json={"transaction_id": "tx-2"}, headers=stranger).status_code == 404


def _case(**fields):
    return {"category": "necessity", "timing": "had_care", "plan_type": "employer", "letter_date": None, "decision": None, **fields}


def test_a_returned_appeal_letter_asks_to_be_sent_again():
    steps, _ = device_appeals._steps(_case(), date(2027, 3, 1), {"status": "returned", "channel": "mail"})
    send = next(step for step in steps if step["key"] == "send")
    assert send["state"] == "now" and send["title"] == "Send your appeal again" and "Mar 1, 2027" in send["detail"]
    assert not any(step["key"] == "mailing" for step in steps)


def test_a_bill_with_nothing_left_to_pay_has_no_savings(bill, monkeypatch):  # noqa: F811
    lines = own_price.get_bill_results(1)["line_items"]
    monkeypatch.setattr(own_price, "get_bill_results", lambda bill_id: {
        "bill": {"provider_name": "Scripps Mercy", "zip_code": "92103", "total_patient_owes": 0}, "line_items": lines, "findings": []})
    found = own_price.compare(1)
    assert found["savings"] == 0 and found["lines"] == []


def test_a_hospital_is_listed_once_with_its_newest_price():
    with get_db() as db:
        db.execute("INSERT INTO facilities (facility_id, name, city, state, state_slug, city_slug, slug, facility_type, lat, lon) "
                   "VALUES ('FA1', 'Audit General', 'San Diego', 'CA', 'ca', 'san-diego', 'audit-general', 'hospital', 32.75, -117.16)")
        db.execute("INSERT OR IGNORE INTO zip_latlon (zip, lat, lon, city, state) VALUES ('92103', 32.75, -117.16, 'San Diego', 'CA')")
        for year, cash in ((2026, 900.0), (2027, 700.0)):
            db.execute("INSERT INTO procedure_prices (facility_id, cpt_code, gross_charge, cash_price, data_year) VALUES ('FA1', '70551', 2000, ?, ?)",
                       (cash, year))
    found = price_shopper.shop_for_procedure("70551", "92103")
    mine = [row for row in found["providers"] if row["name"] == "Audit General"]
    assert len(mine) == 1 and mine[0]["cash_price"] == 700.0


@pytest.mark.parametrize("owes, charged, line", [(0, 5000, "Balance: [the amount"), (None, None, "Balance: [the amount"), (640.5, 5000, "Balance: $640.50")])
def test_the_application_never_states_a_wrong_balance(owes, charged, line):
    with get_db() as db:
        bill_id = db.execute("INSERT INTO bills (provider_name, zip_code, total_patient_owes, total_charged) VALUES ('Audit General', '92103', ?, ?)",
                             (owes, charged)).lastrowid
    letter = str(assistance_application.build(bill_id, 150, 2, "CA", []))
    assert line in letter and "$5,000.00" not in letter


def test_letters_only_say_what_the_person_has_told_us():
    said = " ".join(" ".join(filter(None, appeal_case_letter._reason({**_case(), "category": kind, "denial_reason_text": None}, [], None)))
                    for kind in ("other_coverage", "provider_paperwork"))
    assert "I have updated" not in said and "I have asked my provider" not in said


def test_an_air_ambulance_is_only_called_out_of_network_when_the_bill_says_so():
    er_and_air = [{"cpt_code": "99285", "description": "ER visit"}, {"cpt_code": "A0431", "description": "Helicopter transport"}]
    assert surprise_bill_kinds(er_and_air)[0] == []


def test_two_bills_at_one_hospital_keep_both_settlements():
    for number in (901, 902):
        settlement.record("FSX", "accepted", 1000, 500, bill_id=number, reporter="phone-1")
    with get_db() as db:
        assert db.execute("SELECT COUNT(*) FROM settlement_results WHERE subject_key = 'FSX'").fetchone()[0] == 2


def test_the_assistance_message_is_not_a_promise():
    for percent in (100, 250):
        assert "likely" not in debt_fighter.charity_care_for_percent(percent, 2)["message"]


@pytest.mark.parametrize("status, back", [("ended", True), ("failed", True), ("connected", False)])
def test_a_bought_call_comes_back_unless_it_connected(monkeypatch, status, back):
    given = []
    monkeypatch.setattr(hold_calls, "refund_credit", given.append)
    with get_db() as db:
        call = db.execute("INSERT INTO hold_calls (bill_id, device_id, hospital_number, user_number, status, allowance) "
                          "VALUES (1, 'd1', '+16195550142', '+16195550100', 'holding', 'purchased')").lastrowid
    hold_calls.finish(call, status, "test")
    assert bool(given) is back


def test_eastern_states_use_eastern_office_hours():
    assert hold_calls.STATE_TIMEZONES["VA"] == hold_calls.STATE_TIMEZONES["MD"] == "America/New_York"


@pytest.mark.parametrize("mail, words", [
    ({"status": "refunded", "channel": "fax", "amount_cents": 499}, ["Your fax didn't go through", "Your payment was refunded", "number"]),
    ({"status": "refund_pending", "channel": "mail", "amount_cents": 1499}, ["wasn't mailed", "is being refunded", "address"]),
    ({"status": "refunded", "channel": "mail", "amount_cents": 0}, ["Your included mailing is back"]),
])
def test_a_failed_delivery_is_explained_where_the_person_sends_it_again(mail, words):
    steps, _ = device_appeals._steps(_case(), date(2027, 3, 1), mail)
    send = next(step for step in steps if step["key"] == "send")
    assert send["title"] == "Send your appeal again" and "Mar 1, 2027" in send["detail"]
    assert all(word in send["detail"] for word in words)
    assert device_appeals.delivery_problem(mail, True) is None  # sent another way since: nothing to fix
    assert device_appeals.delivery_problem({"status": "in_transit"}, False) is None


def test_a_fax_the_service_never_confirmed_is_refunded(monkeypatch):
    refunded = []
    monkeypatch.setattr(mail_orders, "refund", refunded.append)
    with get_db() as db:
        old, new = (db.execute("INSERT INTO mail_orders (public_id, kind, status, channel, amount_cents, consent_version, approved_at, updated_at) VALUES (?, 'appeal', 'submitting', 'fax', 499, 'v1', '2026-12-01', ?)",
                               (name, mail_orders.hours_ago(hours))).lastrowid for name, hours in (("fax-old", 7), ("fax-new", 1)))
    mail_tracking.run_hourly()
    with get_db() as db:
        status = dict(db.execute("SELECT id, status FROM mail_orders WHERE id IN (?, ?)", (old, new)).fetchall())
    assert old in refunded and new not in refunded
    assert status == {old: "refund_pending", new: "submitting"}


@pytest.fixture
def calls_on(monkeypatch):
    dialed = []
    monkeypatch.setattr(config, "HOLD_CALLS_ENABLED", True)
    monkeypatch.setattr(hold_calls.twilio_client, "configured", lambda: True)
    monkeypatch.setattr(hold_calls, "dial", dialed.append)
    monkeypatch.setattr(hold_calls, "hospital_timezone", lambda bill_id: "America/New_York")
    return dialed


def _queued(scheduled: datetime, created: datetime) -> int:
    with get_db() as db:
        return db.execute("INSERT INTO hold_calls (bill_id, device_id, hospital_number, user_number, status, scheduled_for, created_at) "
                          "VALUES (1, 'd1', '+16195550142', '+16195550100', 'queued', ?, ?)",
                          (f"{scheduled:%Y-%m-%d %H:%M:%S}", f"{created:%Y-%m-%d %H:%M:%S}")).lastrowid


def test_a_call_queued_overnight_is_placed_once_when_the_office_opens(calls_on):
    opens = datetime(2027, 1, 11, 13, 0, tzinfo=timezone.utc)  # Monday, 8 a.m. in New York
    call = _queued(opens, opens - timedelta(hours=10))
    assert hold_calls.dial_due(opens - timedelta(minutes=5)) == 0
    assert hold_calls.dial_due(opens + timedelta(seconds=30)) == 1 and calls_on == [call]
    assert hold_calls.dial_due(opens + timedelta(minutes=2)) == 0


def test_a_call_we_missed_waits_for_the_next_opening(calls_on):
    opens = datetime(2027, 1, 11, 13, 0, tzinfo=timezone.utc)
    call = _queued(opens, opens - timedelta(hours=10))
    assert hold_calls.dial_due(datetime(2027, 1, 12, 1, 0, tzinfo=timezone.utc)) == 0 and calls_on == []
    with get_db() as db:
        row = db.execute("SELECT status, scheduled_for FROM hold_calls WHERE id = ?", (call,)).fetchone()
    assert (row["status"], row["scheduled_for"]) == ("queued", "2027-01-12 13:00:00")


def test_a_call_waiting_for_monday_is_not_cleaned_up_as_stale(calls_on):
    now = datetime.now(timezone.utc)
    waiting, stuck = _queued(now + timedelta(days=1), now - timedelta(days=1)), _queued(now - timedelta(days=1), now - timedelta(days=2))
    hold_calls.reap_stale_calls()
    with get_db() as db:
        status = dict(db.execute("SELECT id, status FROM hold_calls WHERE id IN (?, ?)", (waiting, stuck)).fetchall())
    assert status == {waiting: "queued", stuck: "failed"}


def test_the_bill_list_says_when_a_bill_had_no_charges_to_check():
    import access_control
    import mobile_view
    with get_db() as db:
        only_total, with_line = (db.execute("INSERT INTO bills (provider_name, total_charged) VALUES (?, 800)", (name,)).lastrowid for name in ("Total", "Lines"))
        db.execute("INSERT INTO line_items (bill_id, cpt_code, charged_amount) VALUES (?, '99213', 95)", (with_line,))
    for bill_id in (only_total, with_line):
        access_control.grant_bill_access("list-phone", bill_id)
    counts = {row["bill_id"]: row["line_item_count"] for row in mobile_view.list_bill_summaries("list-phone")}
    assert counts == {only_total: 0, with_line: 1}
