"""Following every letter we mail: the list, plain states, cancelling, returns, sending again, and what they said."""

from datetime import date, datetime, timedelta, timezone

import pytest

import config
import dispute_timeline
import letter_answers
import mail_letter
import mail_orders
import mail_tracking
import mobile_accounts
from db import get_db
from tests.test_collector_mail import COLLECTOR
from tests.test_collector_mail import LETTER as COLLECTOR_LETTER
from tests.test_collector_mail import order as collector_order
from tests.test_credit_bureau_mail import order as bureau_order
from tests.test_mail_orders import HOSPITAL, SENDER, client, lob, lob_event, paid_order, pay, stripe  # noqa: F401
from tests.test_mail_orders import bill as unlocked_bill  # noqa: F401
from tests.test_mobile_routes import mobile_setup, new_device, scan  # noqa: F401

NOW = "%Y-%m-%dT%H:%M:%S.000Z"
SIDE_KINDS = ("assistance", "itemized", "settlement")
ALL_KINDS = ("collector", "collector_settlement", "credit_bureau", *SIDE_KINDS)


def days_ago(days):
    return (dispute_timeline.today() - timedelta(days=days)).isoformat()


def days_ahead(days):
    return days_ago(-days)


def side_order(headers, kind, bill_id=None):
    bill_id = bill_id or scan(headers)["bill_id"]
    body = {"kind": kind, "letter_text": "[Your Name]\n[Your Address]\n\nDecember 1, 2026\n\nHarbor View\n[Hospital Address]\n\nPlease help with my bill.",
            "sender": SENDER, "recipient": HOSPITAL}
    text = client.post(f"/api/m/bills/{bill_id}/mail-preview", json=body, headers=headers).json()["data"]["letter_text"]
    return client.post(f"/api/m/bills/{bill_id}/mail-orders", headers=headers,
                       json={**body, "letter_text": text, "consent_version": config.MAIL_CONSENT_VERSION})


def ordered(headers, kind, **changes):
    if kind == "credit_bureau":
        response = bureau_order(headers, **changes)
    elif kind.startswith("collector"):
        response = collector_order(headers, **({"topic": "settlement"} if kind == "collector_settlement" else {}), **changes)
    else:
        response = side_order(headers, kind, **changes)
    assert response.status_code == 200, response.text
    return response.json()["data"]["order_id"]


def mailed(stripe, headers, kind="collector", **changes):  # noqa: F811
    order_id = ordered(headers, kind, **changes)
    pay(stripe, order_id)
    return order_id


def age(order_id, days, delivered=None):
    """The letter was paid for `days` ago and, when given, delivered `delivered` days ago."""
    moment = mail_orders.hours_ago(days * 24)
    with get_db() as db:
        db.execute("UPDATE mail_orders SET paid_at = ?, printing_at = ? WHERE public_id = ?", (moment, moment, order_id))
        if delivered is not None:
            db.execute("UPDATE mail_orders SET status = 'delivered', delivered_at = ? WHERE public_id = ?", (mail_orders.hours_ago(delivered * 24), order_id))


def look(headers, order_id):
    response = client.get(f"/api/m/mail-orders/{order_id}", headers=headers)
    assert response.status_code == 200, response.text
    return response.json()["data"]


def listed(headers):
    return client.get("/api/m/letters", headers=headers).json()["data"]["letters"]


def answer(headers, order_id, key, **more):
    return client.post(f"/api/m/mail-orders/{order_id}/answer", json={"answer": key, **more}, headers=headers)


def scanned(order_id, name):
    assert lob_event(order_id, f"letter.certified.{name}", when=datetime.now(timezone.utc).strftime(NOW)).status_code == 200


# ── The list ───────────────────────────────────────────────────────────────────

def test_the_list_has_every_kind_newest_first_and_says_where_each_opens(lob, stripe, unlocked_bill, monkeypatch):  # noqa: F811
    monkeypatch.setattr(config, "MAIL_LETTERS_PER_DAY", 20)
    bill_id, headers = unlocked_bill
    dispute = paid_order(unlocked_bill, stripe)
    orders = [dispute, *(mailed(stripe, headers, kind, **({"bill_id": bill_id} if kind in SIDE_KINDS else {})) for kind in ("collector", "credit_bureau", *SIDE_KINDS[:2]))]
    unpaid = ordered(headers, "collector_settlement")
    found = listed(headers)
    assert [letter["order_id"] for letter in found] == orders[::-1] and unpaid not in orders
    assert {letter["kind"]: letter["opens"] for letter in found} == {"dispute": "bill", "collector": "letter", "credit_bureau": "letter",
                                                                    "assistance": "letter", "itemized": "letter"}
    assert found[-1]["bill_id"] == bill_id
    assert all(letter["to"] and letter["title"] for letter in found)


def test_an_appeal_is_listed_as_a_link_to_its_page(lob, stripe):  # noqa: F811
    import device_appeals
    device_id, headers = new_device()
    appeal_id = device_appeals.create(device_id, {"insurer_name": "Blue Example"})
    order = mail_orders.create(device_id, None, "appeal", "Dear insurer", SENDER, HOSPITAL, 900.0, appeal_id=appeal_id)
    pay(stripe, order["order_id"])
    [letter] = listed(headers)
    assert (letter["opens"], letter["appeal_id"], letter["answers"]) == ("appeal", appeal_id, [])
    assert answer(headers, order["order_id"], "approved_full").status_code == 409
    _, stranger = new_device()
    assert listed(stranger) == []


def test_only_the_owner_reaches_a_letter(lob, stripe):  # noqa: F811
    for kind in ("collector", "credit_bureau", "assistance"):
        _, headers = new_device()
        order_id = mailed(stripe, headers, kind)
        age(order_id, 10, delivered=5)
        _, stranger = new_device()
        assert listed(stranger) == []
        url = f"/api/m/mail-orders/{order_id}"
        refused = [client.get(url, headers=stranger), client.get(f"{url}/letter", headers=stranger), client.post(f"{url}/cancel", headers=stranger),
                   client.post(f"{url}/answer", json={"answer": "other"}, headers=stranger)]
        assert {r.status_code for r in refused} <= {403, 404}, kind
        assert client.get(url).status_code == 401
    assert client.get("/api/m/letters").status_code == 401


def test_the_same_account_s_other_phone_can_follow_and_cancel(lob, stripe):  # noqa: F811
    first, headers = new_device()
    second, other = new_device()
    order_id = mailed(stripe, headers)
    assert listed(other) == []
    with get_db() as db:
        account = db.execute("INSERT INTO mobile_accounts (apple_sub) VALUES (?)", (f"sub-{first}",)).lastrowid
        db.execute("UPDATE mobile_devices SET account_id = ? WHERE device_id IN (?, ?)", (account, first, second))
    assert [letter["order_id"] for letter in listed(other)] == [order_id]
    assert client.post(f"/api/m/mail-orders/{order_id}/cancel", headers=other).json()["data"]["state"] == "canceled"


# ── Where it is ────────────────────────────────────────────────────────────────

@pytest.mark.parametrize("kind", ALL_KINDS)
def test_each_kind_goes_from_the_printer_to_the_door(lob, stripe, kind):  # noqa: F811
    _, headers = new_device()
    order_id = mailed(stripe, headers, kind)
    printing = look(headers, order_id)
    assert (printing["state"], printing["can_cancel"], printing["topic"]) == ("printing", True, kind)
    assert printing["tracking_number"] and printing["expected_delivery"] == "2026-12-22" and printing["cancel_until"]
    assert printing["reply"]["is_estimate"] and printing["answers"] == []
    scanned(order_id, "in_transit")
    assert (look(headers, order_id)["state"], look(headers, order_id)["can_cancel"]) == ("in_transit", False)
    scanned(order_id, "delivered")
    there = look(headers, order_id)
    assert there["state"] == "delivered" and there["delivered_on"] == days_ago(0) and there["answers"]
    assert [step["kind"] for step in there["steps"]] == ["printing", "in_transit", "delivered"]
    assert not there["reply"]["is_estimate"] and not there["reply"]["overdue"]


def test_repeated_and_out_of_order_scans_change_nothing_twice(lob, stripe):  # noqa: F811
    _, headers = new_device()
    order_id = mailed(stripe, headers)
    lob_event(order_id, "letter.certified.delivered", when=(datetime.now(timezone.utc) - timedelta(days=2)).strftime(NOW))
    first = look(headers, order_id)
    scanned(order_id, "delivered")
    scanned(order_id, "in_transit")
    scanned(order_id, "in_local_area")
    assert look(headers, order_id) == first and first["delivered_on"] == days_ago(2)
    assert [step["kind"] for step in first["steps"]] == ["printing", "delivered"]


def test_a_letter_can_come_back_after_a_delivery_scan_but_not_the_other_way(lob, stripe):  # noqa: F811
    _, headers = new_device()
    order_id = mailed(stripe, headers)
    scanned(order_id, "delivered")
    scanned(order_id, "returned_to_sender")
    scanned(order_id, "returned_to_sender")
    scanned(order_id, "delivered")
    back = look(headers, order_id)
    assert (back["state"], back["returned_on"], back["can_send_again"], back["money"]) == ("returned", days_ago(0), True, None)
    assert back["answers"] == [] and back["reply"] is None and stripe.refunds == []


def test_a_letter_waiting_for_the_printer_is_being_prepared(lob, stripe):  # noqa: F811
    import lob_client
    _, headers = new_device()
    order_id = ordered(headers, "collector")
    lob.fail = lob_client.LobUnavailable("unreachable")
    pay(stripe, order_id)
    waiting = look(headers, order_id)
    assert (waiting["state"], waiting["can_cancel"], waiting["cancel_until"]) == ("preparing", True, None)


def test_an_order_nobody_paid_for_can_still_be_looked_up(lob, stripe):  # noqa: F811
    _, headers = new_device()
    assert look(headers, ordered(headers, "collector"))["state"] == "unpaid"


def test_letters_from_before_dates_were_kept_still_show_one(lob, stripe):  # noqa: F811
    _, headers = new_device()
    order_id = mailed(stripe, headers)
    with get_db() as db:
        db.execute("UPDATE mail_orders SET status = 'delivered', delivered_at = NULL, printing_at = NULL, updated_at = ? WHERE public_id = ?",
                   (mail_orders.hours_ago(72), order_id))
    old = look(headers, order_id)
    assert old["delivered_on"] == days_ago(3) and [step["kind"] for step in old["steps"]] == ["delivered"]


# ── Not mailed: canceled, refunded, failed ─────────────────────────────────────

@pytest.mark.parametrize("kind", ALL_KINDS)
def test_cancel_in_time_refunds_every_kind(lob, stripe, kind):  # noqa: F811
    _, headers = new_device()
    order_id = mailed(stripe, headers, kind)
    canceled = client.post(f"/api/m/mail-orders/{order_id}/cancel", headers=headers).json()["data"]
    assert (canceled["state"], canceled["money"], canceled["can_cancel"], canceled["can_send_again"]) == ("canceled", "refunded", False, True)
    assert lob.canceled == [f"ltr_{order_id}"] and len(stripe.refunds) == 1


def test_too_late_to_cancel_keeps_the_letter_and_the_payment(lob, stripe):  # noqa: F811
    _, headers = new_device()
    order_id = mailed(stripe, headers)
    with get_db() as db:
        db.execute("UPDATE mail_orders SET cancel_until = ? WHERE public_id = ?", (mail_orders.hours_ago(1), order_id))
    assert look(headers, order_id)["can_cancel"] is False
    assert client.post(f"/api/m/mail-orders/{order_id}/cancel", headers=headers).status_code == 409
    assert look(headers, order_id)["state"] == "printing" and stripe.refunds == []


def test_a_cancel_the_printer_reports_first_is_still_a_cancel(lob, stripe):  # noqa: F811
    """Lob's own "deleted" event can arrive before our refund."""
    _, headers = new_device()
    order_id = mailed(stripe, headers)
    with get_db() as db:
        db.execute("UPDATE mail_orders SET cancel_requested_at = ? WHERE public_id = ?", (mail_orders.stamp(), order_id))
    assert look(headers, order_id)["state"] == "canceling"
    lob_event(order_id, "letter.deleted")
    assert look(headers, order_id)["state"] == "canceled"


def test_a_letter_that_failed_says_why_and_where_the_money_is(lob, stripe):  # noqa: F811
    _, headers = new_device()
    order_id = ordered(headers, "collector")
    lob.deliverability = "undeliverable"
    stripe.down = True
    pay(stripe, order_id)
    failed = look(headers, order_id)
    assert (failed["state"], failed["problem"], failed["money"]) == ("not_mailed", "address", "refunding")
    stripe.down = False
    mail_tracking.run_hourly()
    assert look(headers, order_id)["money"] == "refunded"
    lob.deliverability = "deliverable"
    other = mailed(stripe, headers)
    lob_event(other, "letter.failed")
    assert (look(headers, other)["state"], look(headers, other)["problem"]) == ("not_mailed", "printer")


# ── Sending it again ───────────────────────────────────────────────────────────

def test_a_returned_letter_is_sent_again_to_a_new_address_and_paid_again(lob, stripe):  # noqa: F811
    _, headers = new_device()
    order_id = mailed(stripe, headers)
    assert client.get(f"/api/m/mail-orders/{order_id}/letter", headers=headers).status_code == 200
    scanned(order_id, "returned_to_sender")
    again = client.get(f"/api/m/mail-orders/{order_id}/letter", headers=headers).json()["data"]
    assert "[Your Address]" in again["letter_text"] and "[Hospital Address]" in again["letter_text"] and "PO Box 4410" not in again["letter_text"]
    assert again["letter_text"].startswith(SENDER["name"]) and f"{dispute_timeline.today():%B %-d, %Y}" in again["letter_text"]
    assert "Your letter dated December 1, 2026" in again["letter_text"]  # their letter's date isn't ours to change
    new = {**COLLECTOR, "line1": "PO Box 99"}
    text = mail_letter.prepare_text(again["letter_text"], SENDER, new)
    second = collector_order(headers, letter_text=text, recipient=new, replaces=order_id).json()["data"]["order_id"]
    assert look(headers, order_id)["sent_again_on"] is None  # not until it is paid
    pay(stripe, second)
    old = look(headers, order_id)
    assert (old["sent_again_on"], old["can_send_again"]) == (days_ago(0), False)
    assert mail_orders.get_order(second)["amount_cents"] == config.MAIL_LETTER_PRICE_CENTS and stripe.refunds == []


def test_a_letter_can_only_replace_the_same_persons_letter_of_the_same_kind(lob, stripe):  # noqa: F811
    _, headers = new_device()
    mine = mailed(stripe, headers, "credit_bureau")
    assert collector_order(headers, replaces=mine).status_code == 400
    _, stranger = new_device()
    assert bureau_order(stranger, replaces=mine).status_code == 404


def test_an_application_sent_again_marks_the_first_one(lob, stripe):  # noqa: F811
    _, headers = new_device()
    bill_id = scan(headers)["bill_id"]
    first = mailed(stripe, headers, "assistance", bill_id=bill_id)
    scanned(first, "returned_to_sender")
    mailed(stripe, headers, "assistance", bill_id=bill_id)
    assert look(headers, first)["sent_again_on"] == days_ago(0)


def test_a_letter_whose_text_is_gone_cannot_be_sent_again(lob, stripe):  # noqa: F811
    _, headers = new_device()
    order_id = mailed(stripe, headers)
    scanned(order_id, "returned_to_sender")
    with get_db() as db:
        db.execute("UPDATE mail_orders SET letter_text = NULL, sender_json = NULL, recipient_json = NULL WHERE public_id = ?", (order_id,))
    assert look(headers, order_id)["can_send_again"] is False and look(headers, order_id)["to"] is None
    assert client.get(f"/api/m/mail-orders/{order_id}/letter", headers=headers).status_code == 409


# ── What they said ─────────────────────────────────────────────────────────────

def test_when_an_answer_is_expected_for_each_kind():
    monday = date(2026, 11, 2)
    bureau = letter_answers.reply_window("credit_bureau", monday, monday)
    assert (bureau["due"], bureau["latest"]) == (date(2026, 12, 9), date(2026, 12, 24))  # Dec 2 and Dec 17, plus 5 business days
    assert letter_answers.reply_window("itemized", monday, monday)["due"] == date(2026, 12, 2)
    for kind in ("collector", "collector_settlement", "assistance", "settlement"):
        assert letter_answers.reply_window(kind, monday, monday)["due"] == date(2026, 12, 2)
    unscanned = letter_answers.reply_window("collector", None, monday)
    assert unscanned["is_estimate"] and unscanned["due"] == date(2026, 12, 7)


@pytest.mark.parametrize("kind", ALL_KINDS)
def test_every_answer_has_a_next_step(lob, stripe, kind):  # noqa: F811
    _, headers = new_device()
    order_id = mailed(stripe, headers, kind)
    assert answer(headers, order_id, "other").status_code == 409  # it hasn't arrived
    age(order_id, 60, delivered=55)
    waiting = look(headers, order_id)
    assert waiting["reply"]["overdue"]
    keys = [option["key"] for option in waiting["answers"]]
    assert keys[-1] == "no_reply"
    for key in [keys[-1], *keys[:-1]]:
        response = answer(headers, order_id, key, received_on=days_ago(1), balance=640.0, settled=200.0)
        assert response.status_code == 200, response.text
        letter = response.json()["data"]
        assert (letter["answer"]["key"], letter["answer"]["on"]) == (key, days_ago(1))
        step = letter["next_step"]
        assert step["title"] and step["points"] and step["date_note"]
        assert (step["on"] is None) == (key == "sued") and (step["on"] is None or step["on"] > days_ago(1))
        assert (letter["reply"] is None) == (key != "no_reply")
    assert "no_reply" not in [option["key"] for option in letter["answers"]]


def test_silence_counts_only_after_the_date(lob, stripe):  # noqa: F811
    _, headers = new_device()
    order_id = mailed(stripe, headers, "credit_bureau")
    age(order_id, 20, delivered=15)
    assert answer(headers, order_id, "no_reply").status_code == 400


def test_the_date_on_their_letter_beats_ours(lob, stripe):  # noqa: F811
    _, headers = new_device()
    order_id = mailed(stripe, headers)
    age(order_id, 20, delivered=15)
    assert answer(headers, order_id, "sued", due_on=days_ago(5), received_on=days_ago(1)).status_code == 400
    assert answer(headers, order_id, "sued", due_on="soon").status_code == 400
    letter = answer(headers, order_id, "sued", due_on=days_ahead(12), received_on=days_ago(1)).json()["data"]
    assert (letter["next_step"]["on"], letter["next_step"]["date_note"]) == (days_ahead(12), "From their letter.")
    letter = answer(headers, order_id, "validated").json()["data"]
    assert letter["next_step"]["on"] == days_ahead(14) and letter["answer"]["date_on_letter"] is None


def test_an_answer_cannot_be_older_than_the_letter_or_in_the_future(lob, stripe):  # noqa: F811
    _, headers = new_device()
    order_id = mailed(stripe, headers)
    age(order_id, 10, delivered=5)
    assert answer(headers, order_id, "validated", received_on=days_ago(30)).status_code == 400
    assert answer(headers, order_id, "validated", received_on=days_ahead(3)).status_code == 400
    assert answer(headers, order_id, "approved_full").status_code == 400


def test_a_letter_usps_never_scanned_can_still_be_answered(lob, stripe):  # noqa: F811
    _, headers = new_device()
    order_id = mailed(stripe, headers)
    age(order_id, 12)
    assert look(headers, order_id)["state"] == "printing"
    assert answer(headers, order_id, "validated").status_code == 200


def test_a_hospital_s_decision_is_kept_once_wherever_it_was_told(lob, stripe):  # noqa: F811
    _, headers = new_device()
    bill_id = scan(headers)["bill_id"]
    order_id = mailed(stripe, headers, "assistance", bill_id=bill_id)
    age(order_id, 20, delivered=15)
    url = f"/api/m/bills/{bill_id}/assistance-decision"
    client.post(url, json={"decision": "more_info", "fpl_percentage": 150}, headers=headers)
    assert look(headers, order_id)["answer"]["key"] == "more_info"  # told on the assistance screen
    answer(headers, order_id, "denied", due_on=days_ahead(20))
    with get_db() as db:
        rows = [dict(r) for r in db.execute("SELECT decision, fpl_percentage FROM assistance_decisions WHERE bill_id = ?", (bill_id,))]
    assert rows == [{"decision": "denied", "fpl_percentage": 150}]
    client.post(url, json={"decision": "approved_full"}, headers=headers)
    changed = look(headers, order_id)
    assert changed["answer"]["key"] == "approved_full" and changed["answer"]["date_on_letter"] is None


def test_a_decision_belongs_to_the_letter_it_answered(lob, stripe):  # noqa: F811
    _, headers = new_device()
    bill_id = scan(headers)["bill_id"]
    first = mailed(stripe, headers, "assistance", bill_id=bill_id)
    age(first, 60, delivered=55)
    answer(headers, first, "denied")
    with get_db() as db:
        db.execute("UPDATE assistance_decisions SET recorded_at = ? WHERE bill_id = ?", (mail_orders.hours_ago(48), bill_id))
    second = mailed(stripe, headers, "assistance", bill_id=bill_id)
    assert look(headers, first)["answer"]["key"] == "denied" and look(headers, second)["answer"] is None


def test_a_settlement_result_is_shared_with_the_offer_screen(lob, stripe):  # noqa: F811
    _, headers = new_device()
    bill_id = scan(headers)["bill_id"]
    order_id = mailed(stripe, headers, "settlement", bill_id=bill_id)
    age(order_id, 20, delivered=15)
    assert answer(headers, order_id, "accepted").status_code == 400  # for how much?
    letter = answer(headers, order_id, "accepted", balance=1000.0, settled=550.0, received_on=days_ago(0)).json()["data"]
    assert letter["answer"]["settled"] == 550.0
    assert client.get(f"/api/m/bills/{bill_id}/settlement", headers=headers).json()["data"]["result"]["settled"] == 550.0
    assert letter["next_step"]["on"] == letter_answers.business_days_after(dispute_timeline.today(), 10).isoformat()


def test_an_offer_to_a_collector_is_told_from_a_dispute(lob, stripe):  # noqa: F811
    _, headers = new_device()
    dispute = mailed(stripe, headers)
    old_app = COLLECTOR_LETTER.replace("Re: Your letter dated December 1, 2026", "Re: Offer to settle, amount claimed $640.00")
    text = mail_letter.prepare_text(old_app, SENDER, COLLECTOR)
    offer = mailed(stripe, headers, "collector", letter_text=text)
    for order_id in (dispute, offer):
        age(order_id, 20, delivered=15)
    assert look(headers, offer)["topic"] == "collector_settlement"
    saved = client.post("/api/m/collector/settlement-result", headers=headers,
                        json={"name": "ACME RECOVERY LLC", "outcome": "accepted", "balance": 640.0, "settled": 250.0})
    assert saved.status_code == 200
    assert look(headers, offer)["answer"]["settled"] == 250.0 and look(headers, dispute)["answer"] is None


# ── Deleting ───────────────────────────────────────────────────────────────────

def test_deleting_my_data_removes_what_they_said(lob, stripe, monkeypatch):  # noqa: F811
    monkeypatch.setattr(config, "MAIL_LETTERS_PER_DAY", 20)
    device_id, headers = new_device()
    bill_id = scan(headers)["bill_id"]
    orders = [mailed(stripe, headers, kind, **({"bill_id": bill_id} if kind in SIDE_KINDS else {})) for kind in ALL_KINDS]
    for order_id in orders:
        age(order_id, 20, delivered=15)
        key = look(headers, order_id)["answers"][0]["key"]
        assert answer(headers, order_id, key, due_on=days_ahead(9), balance=640.0, settled=200.0).status_code == 200
    rows = [mail_orders.get_order(order_id)["id"] for order_id in orders]
    assert client.delete("/api/m/device", headers=headers).status_code == 200
    for order_id in orders:
        kept = mail_orders.get_order(order_id)
        assert [kept[f] for f in ("device_id", "bill_id", "letter_text", "recipient_json", "topic", "replaces", "answer", "answered_on", "answer_due_on")] == [None] * 9
    with get_db() as db:
        assert db.execute("SELECT COUNT(*) FROM settlement_results WHERE bill_id = ? OR reporter = ? OR mail_order_id IN (%s)" % ",".join("?" * len(rows)),
                          (bill_id, device_id, *rows)).fetchone()[0] == 0
        assert db.execute("SELECT COUNT(*) FROM assistance_decisions WHERE bill_id = ?", (bill_id,)).fetchone()[0] == 0


def test_forgetting_one_phone_keeps_the_payment_record(lob, stripe):  # noqa: F811
    device_id, headers = new_device()
    order_id = mailed(stripe, headers)
    age(order_id, 20, delivered=15)
    mobile_accounts.forget_device(device_id)
    kept = mail_orders.get_order(order_id)
    assert kept["amount_cents"] == config.MAIL_LETTER_PRICE_CENTS and kept["status"] == "delivered"
