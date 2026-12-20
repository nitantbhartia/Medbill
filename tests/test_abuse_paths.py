"""Abuse paths found in the December 2026 security review. Each test is the attack, and each must now fail."""

import config
import fax_client
import mobile_purchases
import own_price
import report
from db import get_db
from tests.test_mail_orders import client, lob, order_payload, stripe  # noqa: F401
from tests.test_mobile_routes import clean_scan, mobile_setup, new_device, scan  # noqa: F401

ADDRESS = {"name": "A B", "line1": "1 Main St", "line2": "", "city": "Austin", "state": "TX", "zip": "78701"}


def test_a_refunded_bundle_mailing_does_not_come_back_when_the_letter_is_cancelled(mobile_setup, monkeypatch, lob, stripe):
    monkeypatch.setattr(config, "ALLOW_TEST_PURCHASES", True)
    device_id, headers = new_device()
    bill_id = scan(headers)["bill_id"]
    monkeypatch.setattr("report.is_unlocked", lambda _: True)
    assert client.post(f"/api/m/bills/{bill_id}/unlock", json={"transaction_id": "test_mailed_9"}, headers=headers).status_code == 200
    order = client.post(f"/api/m/bills/{bill_id}/mail-orders", json=order_payload((bill_id, headers), pay_with="included"), headers=headers)
    assert order.status_code == 200, order.text
    mobile_purchases.handle_webhook_event({"type": "CANCELLATION", "app_user_id": device_id,
                                           "product_id": config.REVENUECAT_MAILED_PRODUCT_ID, "transaction_id": "test_mailed_9"})
    assert client.post(f"/api/m/mail-orders/{order.json()['data']['order_id']}/cancel", headers=headers).status_code == 200
    assert mobile_purchases.mail_credit(device_id, bill_id) is None


def test_free_accounts_share_a_smaller_address_check_budget(mobile_setup, monkeypatch, lob, stripe):
    monkeypatch.setattr(config, "MAIL_LOOKUPS_UNPAID_TOTAL", 2)
    _, headers = new_device()
    bill_id = clean_scan(headers, monkeypatch)["bill_id"]
    assert report.is_unlocked(bill_id) and not report.is_paid(bill_id)
    monkeypatch.setattr(own_price, "compare", lambda b: {"over": 1})
    codes = [client.post("/api/m/mail/check-address", json={"agreed_to_share": True, "address": {**ADDRESS, "line1": f"{i + 1} Main St"}},
                         headers=headers).status_code for i in range(3)]
    assert codes == [200, 200, 503]
    # Someone who paid still gets checks after the free budget is gone.
    _, paid_headers = new_device()
    paid_bill = scan(paid_headers)["bill_id"]
    with get_db() as db:
        db.execute("INSERT INTO report_unlocks (bill_id, stripe_session_id, amount_cents, status, paid_at) VALUES (?, 'iap:paid-1', 1999, 'paid', CURRENT_TIMESTAMP)", (paid_bill,))
    assert client.post("/api/m/mail/check-address", json={"agreed_to_share": True, "address": {**ADDRESS, "line1": "9 Main St"}},
                       headers=paid_headers).status_code == 200


def test_fax_numbers_must_be_in_the_us_or_canada_and_not_premium():
    assert fax_client.to_e164("(312) 555-0199") == "+13125550199"
    assert fax_client.to_e164("787-555-0199") == "+17875550199"  # Puerto Rico is US
    for number in ("876 555 1234", "1-809-555-1234", "900-555-1234", "212-976-1234"):
        assert fax_client.to_e164(number) is None, number


def test_an_appeal_pdf_has_a_page_limit(monkeypatch):
    import mobile_appeal_routes
    from fastapi import HTTPException
    monkeypatch.setattr(mobile_appeal_routes, "_case", lambda device, appeal: {"unlocked_at": "now"})
    monkeypatch.setattr(mobile_appeal_routes, "_chosen_files", lambda appeal, chosen: [])
    try:
        mobile_appeal_routes.pdf(1, {"letter_text": ".\n" * 5000}, device_id="d")
    except HTTPException as exc:
        assert exc.status_code == 400
    else:
        raise AssertionError("a 5,000-line letter was drawn")
