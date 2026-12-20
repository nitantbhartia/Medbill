"""The letter and its Certified Mail bought together in the app: one purchase mails one letter, with no second payment,
and a mailing that can't go out is given back to the person instead of refunded."""

import pytest

import config
import mobile_purchases
from tests.test_mail_orders import HOSPITAL, SENDER, client, lob, order_payload, stripe  # noqa: F401
from tests.test_mobile_routes import mobile_setup, new_device, scan  # noqa: F401


@pytest.fixture
def bought(monkeypatch, lob, stripe):  # noqa: F811
    """A scanned bill unlocked with the mailed bundle, as the app does it in mock purchase mode."""
    monkeypatch.setattr(config, "ALLOW_TEST_PURCHASES", True)
    monkeypatch.setattr(config, "REVENUECAT_SECRET_API_KEY", "")
    device_id, headers = new_device()
    bill_id = scan(headers)["bill_id"]
    monkeypatch.setattr("report.is_unlocked", lambda _: True)
    response = client.post(f"/api/m/bills/{bill_id}/unlock", json={"transaction_id": "test_mailed_1"}, headers=headers)
    assert response.status_code == 200, response.text
    return bill_id, headers, device_id


def included(bill):
    return client.get(f"/api/m/bills/{bill[0]}/mail-options", headers=bill[1]).json()["data"]["included"]


def mail_it(bill):
    return client.post(f"/api/m/bills/{bill[0]}/mail-orders", json=order_payload(bill, pay_with="included"), headers=bill[1])


def test_the_bundle_includes_one_mailing_and_the_plain_unlock_none(bought, monkeypatch):
    assert included(bought) is True
    _, headers = new_device()
    other = scan(headers)["bill_id"]
    assert client.post(f"/api/m/bills/{other}/unlock", json={"transaction_id": "test_plain_1"}, headers=headers).status_code == 200
    assert included((other, headers)) is False


def test_an_included_mailing_goes_to_the_printer_without_a_payment_page(bought, lob, stripe):  # noqa: F811
    response = mail_it(bought)
    assert response.status_code == 200, response.text
    order = response.json()["data"]
    assert order["checkout_url"] is None and "row_id" not in order
    assert stripe.sessions == {}, "no Stripe checkout for a mailing already bought"
    assert len(lob.created) == 1
    data = client.get(f"/api/m/mail-orders/{order['order_id']}", headers=bought[1]).json()["data"]
    assert data["status"] == "printing" and data["amount_cents"] == 0
    assert included(bought) is False
    assert mail_it(bought).status_code in (402, 409), "one purchase mails one letter"


def test_no_included_mailing_means_no_free_letter(lob, stripe, monkeypatch):  # noqa: F811
    _, headers = new_device()
    bill_id = scan(headers)["bill_id"]
    monkeypatch.setattr("report.is_unlocked", lambda _: True)
    response = client.post(f"/api/m/bills/{bill_id}/mail-orders", json=order_payload((bill_id, headers), pay_with="included"), headers=headers)
    assert response.status_code == 402
    assert lob.created == {} and stripe.sessions == {}


def test_a_canceled_included_mailing_is_given_back_not_refunded(bought, lob, stripe):  # noqa: F811
    order_id = mail_it(bought).json()["data"]["order_id"]
    canceled = client.post(f"/api/m/mail-orders/{order_id}/cancel", headers=bought[1])
    assert canceled.status_code == 200, canceled.text
    assert canceled.json()["data"]["status"] == "refunded"
    assert lob.canceled and stripe.refunds == []
    assert included(bought) is True, "the person can mail the letter again"


def test_apple_refunding_the_bundle_takes_back_an_unused_mailing_only(bought):
    mobile_purchases.handle_webhook_event({"type": "CANCELLATION", "app_user_id": bought[2], "product_id": config.REVENUECAT_MAILED_PRODUCT_ID,
                                           "transaction_id": "test_mailed_1"})
    assert included(bought) is False
    assert mail_it(bought).status_code == 402


def test_deleting_my_data_removes_the_mailing_and_a_stopped_letter_still_settles(bought, lob, stripe):  # noqa: F811
    import mail_orders
    import mobile_accounts
    from db import get_db
    order_id = mail_it(bought).json()["data"]["order_id"]
    mobile_accounts.forget_device(bought[2])
    with get_db() as db:
        assert db.execute("SELECT COUNT(*) FROM mail_credits").fetchone()[0] == 0
    order = mail_orders.get_order(order_id)
    assert mail_orders.move(order, ("printing",), "refund_pending")
    mail_orders.refund(order["id"])
    assert mail_orders.get_order(order_id)["status"] == "refunded" and stripe.refunds == []


# ── The "their own price" request letter can be mailed too ────────────────────

GAP = {"over": 1, "lines": [{"code": "72148"}]}


def test_the_own_price_letter_is_mailed_when_the_hospital_posts_a_lower_price(lob, stripe, monkeypatch):  # noqa: F811
    import own_price
    _, headers = new_device()
    bill_id = scan(headers)["bill_id"]
    monkeypatch.setattr("report.is_unlocked", lambda _: True)
    monkeypatch.setattr(own_price, "compare", lambda b: GAP)
    response = client.post(f"/api/m/bills/{bill_id}/mail-orders", json=order_payload((bill_id, headers), kind="own_price"), headers=headers)
    assert response.status_code == 200, response.text
    assert response.json()["data"]["checkout_url"]


def test_no_lower_posted_price_means_no_own_price_letter(lob, stripe, monkeypatch):  # noqa: F811
    import own_price
    _, headers = new_device()
    bill_id = scan(headers)["bill_id"]
    monkeypatch.setattr("report.is_unlocked", lambda _: True)
    monkeypatch.setattr(own_price, "compare", lambda b: {"over": 0, "lines": []})
    response = client.post(f"/api/m/bills/{bill_id}/mail-orders", json=order_payload((bill_id, headers), kind="own_price"), headers=headers)
    assert response.status_code == 409
    assert stripe.sessions == {}


def test_a_clean_bill_with_a_lower_posted_price_can_check_addresses(lob, monkeypatch):  # noqa: F811
    import mobile_mail_routes
    import own_price
    _, headers = new_device()
    scan(headers)
    monkeypatch.setattr("report.is_unlocked", lambda _: True)
    monkeypatch.setattr(mobile_mail_routes, "_has_charges", lambda b: False)
    monkeypatch.setattr(own_price, "compare", lambda b: {"over": 0, "lines": []})
    check = {"address": SENDER, "agreed_to_share": True}
    assert client.post("/api/m/mail/check-address", json=check, headers=headers).status_code == 403
    monkeypatch.setattr(own_price, "compare", lambda b: GAP)
    assert client.post("/api/m/mail/check-address", json=check, headers=headers).status_code == 200
