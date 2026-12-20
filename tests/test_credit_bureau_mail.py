"""Disputing a medical collection with a credit bureau: the bureaus' addresses come from the server, the letter goes
only to one of them, and like a collector letter it has no bill and is paid before anything reaches Lob."""

import config
import mail_orders
import mobile_accounts
from tests.test_mail_orders import SENDER, client, lob, pay, stripe  # noqa: F401
from tests.test_mobile_routes import mobile_setup, new_device  # noqa: F401

EQUIFAX = next(b for b in config.CREDIT_BUREAUS if b["id"] == "equifax")
BUREAU = {"name": EQUIFAX["name"], "line1": EQUIFAX["line1"], "line2": "", "city": EQUIFAX["city"], "state": EQUIFAX["state"], "zip": EQUIFAX["zip"]}
LETTER = ("[Your Name]\n[Your Address]\n\nDecember 20, 2026\n\nEquifax Information Services LLC\n[Hospital Address]\n\n"
          "Re: Dispute of a medical collection on my credit report\n\nThis medical debt has been paid.\n\nSincerely,\n\n[Your Name]")


def preview(headers, recipient=BUREAU):
    response = client.post("/api/m/collector/mail-preview", json={"letter_text": LETTER, "sender": SENDER, "recipient": recipient}, headers=headers)
    assert response.status_code == 200, response.text
    return response.json()["data"]


def order(headers, recipient=BUREAU, **changes):
    body = {"kind": "credit_bureau", "letter_text": preview(headers, recipient)["letter_text"], "sender": SENDER, "recipient": recipient,
            "consent_version": config.MAIL_CONSENT_VERSION, **changes}
    return client.post("/api/m/collector/mail-orders", json=body, headers=headers)


def test_the_app_gets_all_three_bureaus_with_mail_and_online_addresses():
    _, headers = new_device()
    bureaus = client.get("/api/m/credit-bureaus", headers=headers).json()["data"]["bureaus"]
    assert [b["id"] for b in bureaus] == ["equifax", "experian", "transunion"]
    for bureau in bureaus:
        assert bureau["line1"].startswith("P.O. Box") and len(bureau["state"]) == 2 and bureau["online_url"].startswith("https://www.")
    assert client.get("/api/m/credit-bureaus").status_code == 401


def test_a_bureau_dispute_is_paid_first_then_mailed(lob, stripe):  # noqa: F811
    _, headers = new_device()
    response = order(headers)
    assert response.status_code == 200, response.text
    assert lob.created == {}
    order_id = response.json()["data"]["order_id"]
    assert mail_orders.get_order(order_id)["kind"] == "credit_bureau"
    pay(stripe, order_id)
    assert order_id in lob.created
    assert client.get(f"/api/m/mail-orders/{order_id}", headers=headers).json()["data"]["status"] == "printing"
    _, stranger = new_device()
    assert client.get(f"/api/m/mail-orders/{order_id}", headers=stranger).status_code in (403, 404)


def test_it_only_goes_to_a_bureau_s_dispute_address(lob, stripe):  # noqa: F811
    _, headers = new_device()
    elsewhere = {**BUREAU, "line1": "PO Box 4410", "city": "Dallas", "state": "TX", "zip": "75201"}
    assert order(headers, recipient=elsewhere).status_code == 400
    spelled = {**BUREAU, "line1": "PO BOX 740256", "zip": "30374"}
    assert order(headers, recipient=spelled).status_code == 200


def test_unpaid_tries_of_one_kind_dont_expire_the_other(lob, stripe):  # noqa: F811
    from tests.test_collector_mail import order as collector_order
    _, headers = new_device()
    collector = collector_order(headers).json()["data"]["order_id"]
    order(headers)
    assert mail_orders.get_order(collector)["status"] == "awaiting_payment"


def test_deleting_my_data_wipes_the_bureau_letter(lob, stripe):  # noqa: F811
    device_id, headers = new_device()
    order_id = order(headers).json()["data"]["order_id"]
    mobile_accounts.forget_device(device_id)
    kept = mail_orders.get_order(order_id)
    assert kept["status"] == "expired" and kept["letter_text"] is None and kept["recipient_json"] is None and kept["device_id"] is None
