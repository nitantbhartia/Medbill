"""Asking for the itemized bill from the app: a letter filled in from the scan, free to send yourself, paid to mail,
and never mistaken for the dispute letter."""

import config
from db import get_db
from tests.test_mail_orders import HOSPITAL, SENDER, lob, pay, stripe  # noqa: F401
from tests.test_mobile_routes import client, mobile_setup, new_device, scan  # noqa: F401


def request_letter(bill_id, headers):
    response = client.post(f"/api/m/bills/{bill_id}/itemized-request", headers=headers)
    assert response.status_code == 200, response.text
    return response.json()["data"]


def test_the_request_is_filled_in_from_the_scan_and_leaves_the_person_s_details_blank():
    _, headers = new_device()
    view = scan(headers)
    bill_id = view["bill_id"]
    with get_db() as db:
        db.execute("UPDATE bills SET account_number = '4410-2291' WHERE id = ?", (bill_id,))
        db.execute("UPDATE line_items SET date_of_service = '2026-09-14' WHERE bill_id = ?", (bill_id,))
        provider = db.execute("SELECT provider_name FROM bills WHERE id = ?", (bill_id,)).fetchone()["provider_name"]
    made = request_letter(bill_id, headers)
    letter = made["letter"]
    assert "Re: Request for an itemized bill" in letter
    assert provider in letter and "[Hospital Address]" in letter
    assert "Account number: 4410-2291" in letter
    assert "Date(s) of service: September 14, 2026" in letter
    assert letter.count("[Your Name]") >= 2 and "[Your Address]" in letter
    assert made["has_account"] is True and made["response_due"]


def test_a_locked_bill_can_ask_and_another_device_cannot():
    _, headers = new_device()
    view = scan(headers)
    assert view["locked"] is True
    request_letter(view["bill_id"], headers)
    _, stranger = new_device()
    assert client.post(f"/api/m/bills/{view['bill_id']}/itemized-request", headers=stranger).status_code in (403, 404)


def test_without_an_account_or_dates_the_statement_date_helps_billing_find_it():
    _, headers = new_device()
    bill_id = scan(headers)["bill_id"]
    with get_db() as db:
        db.execute("UPDATE bills SET account_number = NULL, bill_date = '2026-11-02' WHERE id = ?", (bill_id,))
        db.execute("UPDATE line_items SET date_of_service = NULL WHERE bill_id = ?", (bill_id,))
    made = request_letter(bill_id, headers)
    assert made["has_account"] is False and made["service_dates"] is None
    assert "Statement date: November 2, 2026" in made["letter"]


def test_mailing_it_is_paid_and_stays_off_the_dispute_timeline(lob, stripe):
    _, headers = new_device()
    bill_id = scan(headers)["bill_id"]
    options = client.get(f"/api/m/bills/{bill_id}/mail-options?kind=itemized", headers=headers).json()["data"]
    assert options["enabled"] is True and options["included"] is False
    text = request_letter(bill_id, headers)["letter"]
    preview = client.post(f"/api/m/bills/{bill_id}/mail-preview", json={"letter_text": text, "sender": SENDER, "recipient": HOSPITAL,
                                                                         "kind": "itemized"}, headers=headers).json()["data"]
    assert preview["blanks"] == []
    order = {"kind": "itemized", "letter_text": preview["letter_text"], "sender": SENDER, "recipient": HOSPITAL,
             "consent_version": config.MAIL_CONSENT_VERSION}
    assert client.post(f"/api/m/bills/{bill_id}/mail-orders", json={**order, "pay_with": "included"}, headers=headers).status_code == 402
    response = client.post(f"/api/m/bills/{bill_id}/mail-orders", json=order, headers=headers)
    assert response.status_code == 200, response.text
    pay(stripe, response.json()["data"]["order_id"])
    with get_db() as db:
        row = db.execute("SELECT kind, status FROM mail_orders WHERE bill_id = ?", (bill_id,)).fetchone()
        sent = db.execute("SELECT sent_at FROM bills WHERE id = ?", (bill_id,)).fetchone()["sent_at"]
    assert row["kind"] == "itemized" and row["status"] == "printing"
    assert sent is None, "an itemized-bill request is not the dispute letter"
    timeline = client.get(f"/api/m/bills/{bill_id}/timeline", headers=headers).json()["data"]
    assert timeline.get("mail") is None
    assert not [step for step in timeline.get("steps", []) if step.get("status") == "done"]
