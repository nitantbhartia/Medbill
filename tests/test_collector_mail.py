"""Mailing the answer to a debt collector. It has no bill, so nothing reaches Lob before Stripe has the payment:
the addresses are checked after payment, and a letter USPS can't deliver is refunded."""

import config
import lob_client
import mail_orders
import mobile_accounts
from tests.test_mail_orders import SENDER, client, lob, pay, stripe  # noqa: F401
from tests.test_mobile_routes import mobile_setup, new_device  # noqa: F401

COLLECTOR = {"name": "Acme Recovery", "line1": "PO Box 4410", "line2": "", "city": "Dallas", "state": "TX", "zip": "75201"}
LETTER = ("[Your Name]\n[Your Address]\n\nDecember 20, 2026\n\nAcme Recovery\n[Hospital Address]\n\n"
          "Re: Your letter dated December 1, 2026\n\nI dispute this debt.\n\nSincerely,\n\n[Your Name]")


def preview(headers):
    response = client.post("/api/m/collector/mail-preview", json={"letter_text": LETTER, "sender": SENDER, "recipient": COLLECTOR}, headers=headers)
    assert response.status_code == 200, response.text
    return response.json()["data"]


def order(headers, **changes):
    body = {"kind": "collector", "letter_text": preview(headers)["letter_text"], "sender": SENDER, "recipient": COLLECTOR,
            "consent_version": config.MAIL_CONSENT_VERSION, "disputed": 640.0, **changes}
    return client.post("/api/m/collector/mail-orders", json=body, headers=headers)


def counting(monkeypatch, fake):
    calls = []
    real = fake.verify_address
    monkeypatch.setattr(lob_client, "verify_address", lambda address: calls.append(address) or real(address))
    return calls


def test_the_letter_is_filled_in_and_nothing_goes_to_lob_before_payment(lob, stripe, monkeypatch):  # noqa: F811
    checks = counting(monkeypatch, lob)
    _, headers = new_device()
    found = preview(headers)
    assert "PO Box 4410" in found["letter_text"] and "[Your Name]" not in found["letter_text"]
    assert found["blanks"] == []
    response = order(headers)
    assert response.status_code == 200, response.text
    assert response.json()["data"]["checkout_url"]
    assert checks == [] and lob.created == {}

    order_id = response.json()["data"]["order_id"]
    pay(stripe, order_id)
    assert len(checks) == 2 and order_id in lob.created
    seen = client.get(f"/api/m/mail-orders/{order_id}", headers=headers)
    assert seen.status_code == 200 and seen.json()["data"]["status"] == "printing"


def test_an_address_usps_cant_deliver_to_is_refunded_not_mailed(lob, stripe):  # noqa: F811
    _, headers = new_device()
    order_id = order(headers).json()["data"]["order_id"]
    lob.deliverability = "undeliverable"
    pay(stripe, order_id)
    assert lob.created == {}
    assert mail_orders.get_order(order_id)["last_error_code"] == "undeliverable_address"
    assert stripe.refunds


def test_another_device_cant_see_the_letter(lob, stripe):  # noqa: F811
    _, headers = new_device()
    order_id = order(headers).json()["data"]["order_id"]
    _, other = new_device()
    assert client.get(f"/api/m/mail-orders/{order_id}", headers=other).status_code == 404


def test_the_daily_limit_and_unpaid_tries_dont_pile_up(lob, stripe, monkeypatch):  # noqa: F811
    _, headers = new_device()
    first = order(headers).json()["data"]["order_id"]
    second = order(headers).json()["data"]["order_id"]
    assert mail_orders.get_order(first)["status"] == "expired"
    assert mail_orders.get_order(second)["status"] == "awaiting_payment"
    monkeypatch.setattr(mail_orders, "mailed_today", lambda device_id: config.MAIL_LETTERS_PER_DAY)
    assert order(headers).status_code == 429


def test_only_collector_letters_and_filled_in_letters(lob, stripe):  # noqa: F811
    _, headers = new_device()
    assert order(headers, kind="dispute").status_code == 400
    assert order(headers, letter_text=LETTER).status_code == 409  # not the reviewed text: its blanks are still blank


def test_deleting_my_data_wipes_the_letter(lob, stripe):  # noqa: F811
    device_id, headers = new_device()
    order_id = order(headers).json()["data"]["order_id"]
    mobile_accounts.forget_device(device_id)
    kept = mail_orders.get_order(order_id)
    assert kept["status"] == "expired" and kept["letter_text"] is None and kept["recipient_json"] is None and kept["device_id"] is None


def test_deleting_my_data_stops_a_paid_letter_and_gives_the_money_back(lob, stripe, monkeypatch):  # noqa: F811
    device_id, headers = new_device()
    order_id = order(headers).json()["data"]["order_id"]
    real_submit = mail_orders.submit
    monkeypatch.setattr(mail_orders, "submit", lambda row_id: None)  # paid, not yet with Lob
    pay(stripe, order_id)
    assert mail_orders.get_order(order_id)["status"] == "paid"
    monkeypatch.setattr(mail_orders, "submit", real_submit)
    mobile_accounts.forget_device(device_id)
    kept = mail_orders.get_order(order_id)
    assert kept["status"] in ("refund_pending", "refunded") and kept["letter_text"] is None
    assert stripe.refunds and lob.created == {}
