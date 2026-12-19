"""A stranger can't run up our bills: letters are paid for first, and everything free has a ceiling."""

import io
import itertools
import json

import pytest
from fastapi import HTTPException

import api
import config
import debt_fighter
import email_service
import inbound_bills
import lob_client
import mobile_mail_routes
import mail_orders
import payment
import reply_reader
import scan_pipeline
import scanner
import spend_limits
from db import get_db
from tests.test_mail_orders import HOSPITAL, SENDER, bill, client, lob, new_order, order_payload, pay, stripe  # noqa: F401
from tests.test_mobile_routes import clean_scan, mobile_setup, new_device, scan  # noqa: F401


STREET = itertools.count(1)


@pytest.fixture(autouse=True)
def fresh_counts():
    spend_limits._recent.clear()
    mobile_mail_routes._checked.clear()
    api._negotiation_rate_buckets.clear()
    api._debt_rate_buckets.clear()
    with get_db() as db:
        db.execute("DELETE FROM scan_attempts")


@pytest.fixture
def every_product(monkeypatch):
    """Debt letters and negotiation are hidden while the site sells only the report."""
    monkeypatch.setattr(config, "SLIM_LAUNCH", False)


@pytest.fixture
def lookups(monkeypatch, lob):
    calls = []
    monkeypatch.setattr(lob_client, "verify_address", lambda address: calls.append(address) or {"deliverability": "deliverable", "normalized": address})
    return calls


def customer(monkeypatch):
    """A new phone with an unlocked bill that has charges to dispute."""
    _, headers = new_device()
    scan(headers)
    monkeypatch.setattr("report.is_unlocked", lambda _: True)
    return headers


def check(headers, ip="203.0.113.5", line1=None):
    """A different street each time, unless asked: a repeat is free."""
    address = {**SENDER, "line1": line1 or f"{next(STREET)} Palm Ave"}
    return client.post("/api/m/mail/check-address", json={"agreed_to_share": True, "address": address},
                       headers={**headers, "cf-connecting-ip": ip}).status_code


def test_one_device_runs_out_of_lookups(lookups, monkeypatch):
    monkeypatch.setattr(config, "MAIL_LOOKUPS_PER_DEVICE", 2)
    headers = customer(monkeypatch)
    assert [check(headers, f"203.0.113.{n}") for n in range(3)] == [200, 200, 429]
    assert len(lookups) == 2


def test_new_devices_do_not_get_a_network_more_lookups(lookups, monkeypatch):
    monkeypatch.setattr(config, "MAIL_LOOKUPS_PER_IP", 2)
    assert [check(customer(monkeypatch)) for _ in range(3)] == [200, 200, 429]
    assert len(lookups) == 2


def test_the_site_wide_ceiling_holds_for_new_devices_on_new_networks(lookups, monkeypatch):
    monkeypatch.setattr(config, "MAIL_LOOKUPS_TOTAL", 2)
    monkeypatch.setattr(config, "OPS_NOTIFY_EMAIL", "ops@example.com")
    emails = []
    monkeypatch.setattr("email_service.send_email", lambda *args: emails.append(args) or True)
    assert [check(customer(monkeypatch), f"203.0.113.{n}") for n in range(4)] == [200, 200, 503, 503]
    assert len(lookups) == 2 and len(emails) == 1


def test_ordering_counts_its_lookups_too(bill, lookups, monkeypatch):
    monkeypatch.setattr(config, "MAIL_LOOKUPS_TOTAL", 1)
    response = client.post(f"/api/m/bills/{bill[0]}/mail-orders", json=order_payload(bill), headers=bill[1])
    assert response.status_code == 503 and len(lookups) == 1


def test_paying_and_canceling_again_and_again_is_limited(bill, lob, stripe, monkeypatch):
    monkeypatch.setattr(config, "MAIL_LETTERS_PER_DAY", 1)
    order_id = new_order(bill)
    pay(stripe, order_id)
    assert client.post(f"/api/m/mail-orders/{order_id}/cancel", headers=bill[1]).status_code == 200
    assert client.post(f"/api/m/bills/{bill[0]}/mail-orders", json=order_payload(bill), headers=bill[1]).status_code == 429


def test_a_letter_we_could_not_mail_does_not_count(bill, lob, stripe):
    lob.fail = lob_client.LobRejected("http_422")
    order_id = new_order(bill)
    pay(stripe, order_id)
    order = mail_orders.get_order(order_id)
    assert order["status"] == "refunded" and mail_orders.mailed_today(order["device_id"]) == 0


def finished_checkout(session):
    return client.post("/api/stripe/webhook", json={"type": "checkout.session.completed", "data": {"object": session}})


LETTER_TOKEN = "letter-token"


def debt_letter():
    with get_db() as db:
        return db.execute("INSERT INTO debt_letters (letter_type, letter_text, owner_token_hash) VALUES ('debt_validation', 'Hello', ?)",
                          (api._token_hash(LETTER_TOKEN),)).lastrowid


@pytest.mark.parametrize("payment_status, mailed", [("unpaid", 0), ("paid", 1)])
def test_a_debt_letter_is_mailed_only_once_the_money_is_in(lob, monkeypatch, payment_status, mailed):
    sent = []
    monkeypatch.setattr(debt_fighter, "send_via_lob", lambda db, letter_id, key: sent.append(letter_id) or {})
    letter_id = debt_letter()
    finished_checkout({"id": "cs_debt", "payment_status": payment_status, "amount_total": 1900,
                       "metadata": {"payment_purpose": "debt_letter", "debt_letter_id": str(letter_id)}})
    assert len(sent) == mailed


def dispute_payment(bill_id, session_id, status):
    with get_db() as db:
        db.execute("INSERT INTO dispute_payments (bill_id, stripe_session_id, amount_cents, status) VALUES (?, ?, 2900, ?)", (bill_id, session_id, status))


def test_an_unpaid_dispute_checkout_does_not_count_as_paid(bill):
    dispute_payment(bill[0], "cs_unpaid", "pending")
    finished_checkout({"id": "cs_unpaid", "payment_status": "unpaid", "metadata": {}})
    assert payment.get_payment_for_bill(bill[0])["status"] == "pending"
    finished_checkout({"id": "cs_unpaid", "payment_status": "paid", "metadata": {}})
    assert payment.get_payment_for_bill(bill[0])["status"] == "paid"


def test_a_refunded_dispute_cannot_be_started_again_with_the_same_payment(bill):
    dispute_payment(bill[0], "cs_refunded", "refunded")
    assert payment.record_payment_success("cs_refunded") is None
    assert payment.get_payment_for_bill(bill[0])["status"] == "refunded"


def lob_requests(monkeypatch):
    requests = []

    def open_url(request, timeout):
        requests.append(request)
        return io.BytesIO(json.dumps({"id": "ltr_1"}).encode())

    monkeypatch.setattr("urllib.request.urlopen", open_url)
    return requests


def send(text="Hello"):
    address = "1 Main St, San Diego, CA 92101"
    return debt_fighter.send_certified_letter("A letter", "Jordan", address, "Collector", address, text, "test_x", "debt-letter-7")


def test_website_letters_carry_a_key_so_a_retry_cannot_mail_twice(monkeypatch):
    requests = lob_requests(monkeypatch)
    send()
    assert requests[0].get_header("Idempotency-key") == "debt-letter-7"


@pytest.mark.parametrize("text", ["x" * (config.MAIL_MAX_TEXT_LEN + 1), "\n" * (config.MAIL_MAX_TEXT_LINES + 1)])
def test_a_very_long_letter_never_reaches_lob(monkeypatch, text):
    requests = lob_requests(monkeypatch)
    with pytest.raises(RuntimeError, match="too long"):
        send(text)
    assert not requests


def test_a_long_debt_letter_is_refused_before_payment(every_product):
    body = {"letter_type": "dispute_amount", "user_name": "J", "user_address": "1 Main St", "collector_name": "C", "collector_address": "2 Main St",
            "account_number": "1", "amount": "100", "dispute_reason": "x" * (config.MAX_NOTE_LEN + 1)}
    response = client.post("/api/collection-notice/generate", json=body)
    assert response.status_code == 400 and "dispute_reason" in response.text


def test_debt_letter_checkout_takes_cards_only(monkeypatch, every_product):
    seen = {}
    monkeypatch.setattr(config, "STRIPE_SECRET_KEY", "sk_test_x")
    monkeypatch.setattr(payment, "_stripe_post", lambda path, params: seen.update(params) or {"id": "cs_1", "url": "https://x"})
    response = client.post("/api/collection-notice/checkout", json={"debt_letter_id": debt_letter(), "letter_token": LETTER_TOKEN, "email": "a@example.com"})
    assert response.status_code == 200 and seen["payment_method_types[0]"] == "card"


def test_ai_reads_stop_at_the_ceiling_and_say_so(monkeypatch):
    monkeypatch.setattr(config, "GEMINI_API_KEY", "key")
    monkeypatch.setattr(config, "AI_READS_PER_DAY", 1)
    monkeypatch.setattr(scanner.genai, "Client", lambda **_: object())
    scanner._get_client()
    with pytest.raises(scanner.ScannerNotConfigured):
        scanner._get_client()


def test_a_busy_chat_cannot_stop_bills_from_being_read(monkeypatch):
    monkeypatch.setattr(config, "AI_TEXTS_PER_DAY", 1)
    spend_limits.count_ai_text()
    with pytest.raises(HTTPException):
        spend_limits.count_ai_text()
    spend_limits.count_ai_read()


def test_the_ai_ceiling_clears_after_a_day(monkeypatch):
    monkeypatch.setattr(config, "AI_TEXTS_PER_DAY", 1)
    now = [1000.0]
    monkeypatch.setattr(spend_limits.time, "monotonic", lambda: now[0])
    spend_limits.count_ai_text()
    now[0] += spend_limits.DAY_SECONDS + 1
    spend_limits.count_ai_text()


def test_emails_stop_at_the_ceiling(monkeypatch):
    monkeypatch.setattr(config, "RESEND_API_KEY", "key")
    monkeypatch.setattr(config, "EMAILS_PER_DAY", 0)
    monkeypatch.setattr("urllib.request.urlopen", lambda *_a, **_k: pytest.fail("an email went out"))
    with pytest.raises(RuntimeError, match="limit"):
        email_service.send_email("a@example.com", "Hi", "<p>Hi</p>")


def test_emailed_bills_count_toward_the_site_wide_scan_ceiling(monkeypatch):
    device_id, _ = new_device()
    address = inbound_bills.address_for(device_id)
    monkeypatch.setattr(config, "SCAN_DAILY_LIMIT_TOTAL", 1)
    monkeypatch.setattr(reply_reader, "fetch_inbound_email", lambda _: {"attachments": [{"id": "a", "content_type": "image/png"}]})
    monkeypatch.setattr(reply_reader, "fetch_attachment", lambda *_: b"png")
    reads = []

    def read(*_args, **_kwargs):
        reads.append(1)
        raise RuntimeError("read")

    monkeypatch.setattr(scan_pipeline, "run_scan", read)
    with pytest.raises(RuntimeError, match="read"):
        inbound_bills.process("one", [address])
    assert inbound_bills.process("two", [address]) == "rate_limited" and len(reads) == 1


def test_negotiation_steps_are_limited(bill, monkeypatch, every_product):
    with get_db() as db:
        negotiation_id = db.execute("INSERT INTO negotiations (bill_id, original_amount) VALUES (?, 100)", (bill[0],)).lastrowid
    monkeypatch.setattr(api.negotiation, "generate_dispute_email", lambda _: {"subject": "Hi"})
    codes = [client.post(f"/api/negotiate/{negotiation_id}/generate").status_code for _ in range(11)]
    assert codes == [200] * 10 + [429]


def test_a_phone_that_never_unlocked_a_bill_cannot_check_addresses(lookups):
    _, headers = new_device()
    assert check(headers) == 403
    scan(headers)  # has charges, not paid for
    assert check(headers) == 403 and lookups == []


def test_a_bill_with_nothing_to_dispute_does_not_open_address_checks(lookups, monkeypatch):
    _, headers = new_device()
    clean_scan(headers, monkeypatch)  # unlocked for free
    assert check(headers) == 403 and lookups == []


def test_the_same_address_is_looked_up_once(bill, lookups):
    for address in (SENDER, HOSPITAL, {**SENDER, "name": "J. Lee", "line1": SENDER["line1"].upper()}):
        data = client.post("/api/m/mail/check-address", json={"agreed_to_share": True, "address": address}, headers=bill[1]).json()["data"]
        assert data["normalized"]["name"] == address["name"]
    new_order(bill)  # checks both again
    assert len(lookups) == 2


def test_a_checked_address_is_looked_up_again_after_an_hour(bill, lookups, monkeypatch):
    assert check(bill[1], line1="1 Palm Ave") == 200
    monkeypatch.setattr(config, "MAIL_CHECK_REUSE_SECONDS", -1)
    assert check(bill[1], line1="1 Palm Ave") == 200
    assert len(lookups) == 2


def test_a_failed_lookup_is_not_remembered(bill, lookups, monkeypatch):
    def down(_):
        raise lob_client.LobUnavailable("unreachable")

    with monkeypatch.context() as patch:
        patch.setattr(lob_client, "verify_address", down)
        assert check(bill[1], line1="2 Palm Ave") == 503
    assert check(bill[1], line1="2 Palm Ave") == 200
