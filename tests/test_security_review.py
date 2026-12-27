"""Fixes from the December 2026 security review: who a request is, what it can reach, what it costs and what is kept."""

import json
import logging
from datetime import datetime, timedelta

import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient
from starlette.requests import Request

import api
import compliance
import config
import daily_jobs
import household
import mobile_purchases
import payment
import spend_limits
import twilio_client
from db import get_db
from main import app

client = TestClient(app)


def request_with(headers: dict, peer: str = "10.0.0.5") -> Request:
    raw = [(key.lower().encode(), value.encode()) for key, value in headers.items()]
    return Request({"type": "http", "headers": raw, "client": (peer, 1234), "method": "GET", "path": "/"})


# ── Who is asking ──

def test_a_forged_cloudflare_header_does_not_change_the_rate_limit_key():
    # Railway appends the address that reached it. A client can add any header it likes before that.
    forged = request_with({"cf-connecting-ip": "1.1.1.1", "x-real-ip": "2.2.2.2", "x-forwarded-for": "3.3.3.3, 203.0.113.9"})
    assert api._request_client_key(forged) == "203.0.113.9"


def test_cloudflare_is_believed_when_the_request_came_from_cloudflare():
    through_cloudflare = request_with({"cf-connecting-ip": "198.51.100.7", "x-forwarded-for": "198.51.100.7, 172.70.1.2"})
    assert api._request_client_key(through_cloudflare) == "198.51.100.7"


def test_with_no_proxy_headers_the_socket_address_is_used():
    assert api._request_client_key(request_with({}, peer="192.0.2.4")) == "192.0.2.4"


def test_a_device_id_can_not_be_used_as_a_website_session():
    from access_control import get_session_id, grant_bill_access, has_bill_access
    device_id = "0123456789abcdef0123456789abcdef"
    with get_db() as db:
        db.execute("INSERT INTO mobile_devices (device_id, token_hash) VALUES (?, 'x')", (device_id,))
        db.execute("INSERT INTO bills (id) VALUES (80)")
    grant_bill_access(device_id, 80)
    assert has_bill_access(device_id, 80)  # the app's own record
    assert get_session_id(request_with({"cookie": f"bk_sid={device_id}"})) is None  # ...but not a cookie that copies it
    assert get_session_id(request_with({"cookie": "bk_sid=fedcba9876543210fedcba9876543210"})) is not None


# ── Links and pages ──

@pytest.mark.parametrize("link, shown", [
    ("javascript:alert(1)", False), ("JaVaScRiPt:alert(1)", False), ("//evil.example", False), ("data:text/html,hi", False),
    ("/medicare-price-lookup", True), ("https://billkarma.app/x", True),
])
def test_the_calculator_embed_only_links_to_safe_places(link, shown):
    page = client.get("/calculator/embed", params={"cta_text": "Go", "cta_url": link}).text
    assert (f'href="{link}"' in page) is shown


@pytest.mark.parametrize("path", ["/appeal/case/not-a-real-token", "/advocacy/shared/not-a-real-token"])
def test_personal_pages_send_nothing_to_analytics(monkeypatch, path):
    monkeypatch.setattr(config, "GA_MEASUREMENT_ID", "G-TEST")
    monkeypatch.setattr(config, "SLIM_LAUNCH", False)
    assert "googletagmanager" in client.get("/").text
    page = client.get(path, follow_redirects=False)
    assert page.headers.get("content-type", "").startswith("text/html"), page.status_code
    assert "googletagmanager" not in page.text and 'name="referrer" content="no-referrer"' in page.text


# ── Ops sign-in ──

def test_ops_sign_in_takes_a_form_and_never_a_link(monkeypatch):
    monkeypatch.setattr(config, "ADMIN_API_TOKEN", "ops-secret")
    api._rate_buckets.clear()
    assert client.get("/ops/login?token=ops-secret").status_code == 400
    form = client.get("/ops/login")
    assert form.status_code == 200 and 'method="post"' in form.text
    signed_in = client.post("/ops/login", data={"token": "ops-secret"}, follow_redirects=False)
    assert "ops-secret" not in signed_in.headers["set-cookie"]


# ── Money ──

def test_test_purchases_need_their_own_switch(monkeypatch):
    monkeypatch.setattr(config, "ENV", "staging")  # anything but production, as a missing ENV would be
    monkeypatch.setattr(config, "REVENUECAT_SECRET_API_KEY", "")
    monkeypatch.setattr(config, "ALLOW_TEST_PURCHASES", False)
    assert not mobile_purchases._in_mock_mode()
    monkeypatch.setattr(config, "ALLOW_TEST_PURCHASES", True)
    assert mobile_purchases._in_mock_mode()


def test_unsigned_stripe_events_are_refused_without_the_switch(monkeypatch):
    monkeypatch.setattr(config, "STRIPE_WEBHOOK_SECRET", "")
    monkeypatch.setattr(config, "DEBUG", True)
    monkeypatch.setattr(config, "ALLOW_TEST_PURCHASES", False)
    assert client.post("/api/stripe/webhook", content=b"{}").status_code == 503


def test_production_will_not_start_with_test_purchases_on(monkeypatch):
    import main
    monkeypatch.setattr(config, "ENV", "production")
    monkeypatch.setattr(config, "ALLOW_TEST_PURCHASES", True)
    monkeypatch.setattr(config, "ADMIN_API_TOKEN", "x")
    monkeypatch.setattr(config, "SECRET_KEY", "a-long-random-production-secret-key-value")
    with pytest.raises(RuntimeError, match="ALLOW_TEST_PURCHASES"):
        main._check_production_config()


@pytest.fixture(autouse=True)
def full_site(monkeypatch):
    api._debt_rate_buckets.clear()
    monkeypatch.setattr(config, "SLIM_LAUNCH", False)  # the debt tools and dispute pages are hidden in the slim launch


def generated_letter(kind="debt_validation"):
    api._rate_buckets.clear()
    if kind == "charity_care":
        body = {"user_name": "Jordan Lee", "user_address": "1 Main St, Austin TX 78701", "hospital_name": "Sample Hospital",
                "hospital_address": "2 Oak St, Austin TX 78701", "account_number": "A1", "bill_amount": "1200",
                "income": 30000, "household_size": 2}
        response = client.post("/api/charity-care/application", json=body)
    else:
        body = {"letter_type": kind, "user_name": "Jordan Lee", "user_address": "1 Main St, Austin TX 78701",
                "collector_name": "Sample Collections", "collector_address": "3 Elm St, Dallas TX 75201",
                "account_number": "A1", "amount": "1200", "dispute_reason": "I don't recognise this debt."}
        response = client.post("/api/collection-notice/generate", json=body)
    assert response.status_code == 200, response.text
    data = response.json()["data"]
    return data["debt_letter_id"], data["letter_token"]


@pytest.fixture
def stripe_checkout(monkeypatch):
    seen = {}
    monkeypatch.setattr(config, "STRIPE_SECRET_KEY", "sk_test_x")
    monkeypatch.setattr(payment, "_stripe_post", lambda path, params: seen.update(params) or {"id": "cs_1", "url": "https://x"})
    return seen


def test_only_the_browser_that_wrote_a_debt_letter_can_pay_to_mail_it(stripe_checkout):
    letter_id, token = generated_letter()
    guess = client.post("/api/collection-notice/checkout", json={"debt_letter_id": letter_id, "email": "a@example.com"})
    assert guess.status_code == 404
    wrong = client.post("/api/collection-notice/checkout", json={"debt_letter_id": letter_id, "letter_token": "x", "email": "a@example.com"})
    assert wrong.status_code == 404
    mine = client.post("/api/collection-notice/checkout", json={"debt_letter_id": letter_id, "letter_token": token, "email": "a@example.com"})
    assert mine.status_code == 200
    assert stripe_checkout["line_items[0][price_data][unit_amount]"] == str(config.FDCPA_LETTER_PRICE_CENTS)


def test_a_collection_letter_can_not_be_bought_at_the_charity_care_price(stripe_checkout):
    letter_id, token = generated_letter()
    cheap = client.post("/api/charity-care/checkout", json={"debt_letter_id": letter_id, "letter_token": token, "email": "a@example.com"})
    assert cheap.status_code == 400
    charity_id, charity_token = generated_letter("charity_care")
    ok = client.post("/api/charity-care/checkout", json={"debt_letter_id": charity_id, "letter_token": charity_token, "email": "a@example.com"})
    assert ok.status_code == 200
    assert stripe_checkout["line_items[0][price_data][unit_amount]"] == str(config.CHARITY_CARE_APP_PRICE_CENTS)


def test_a_debt_letter_paid_below_its_price_is_not_mailed(monkeypatch):
    import debt_fighter
    sent = []
    monkeypatch.setattr(config, "STRIPE_WEBHOOK_SECRET", "")
    monkeypatch.setattr(config, "DEBUG", True)
    monkeypatch.setattr(debt_fighter, "send_via_lob", lambda db, letter_id, key: sent.append(letter_id) or {})
    letter_id, _ = generated_letter()
    event = {"type": "checkout.session.completed", "data": {"object": {
        "id": "cs_cheap", "payment_status": "paid", "amount_total": config.CHARITY_CARE_APP_PRICE_CENTS,
        "metadata": {"payment_purpose": "debt_letter", "debt_letter_id": str(letter_id)}}}}
    client.post("/api/stripe/webhook", content=json.dumps(event))
    assert sent == []


def test_debt_letter_audit_rows_hold_the_letter_id_not_the_account_number():
    letter_id, _ = generated_letter()
    with get_db() as db:
        rows = [r["resource_id"] for r in db.execute("SELECT resource_id FROM audit_logs WHERE resource_type = 'debt_letter'")]
    assert str(letter_id) in rows and "A1" not in rows


def test_a_refunded_web_report_locks_again(monkeypatch):
    with get_db() as db:
        db.execute("INSERT INTO bills (id) VALUES (77)")
        db.execute("INSERT INTO report_unlocks (bill_id, stripe_session_id, amount_cents, status) VALUES (77, 'cs_r', 1999, 'paid')")
    monkeypatch.setattr(payment, "_stripe_get", lambda path: {"data": [{"id": "cs_r"}]})
    payment.revoke_refunded({"payment_intent": "pi_r", "refunded": True})
    import report
    assert not report.is_paid(77)


def test_a_refund_we_could_not_look_up_is_sent_again_by_stripe(monkeypatch):
    def down(path):
        raise RuntimeError("Stripe is down")
    monkeypatch.setattr(payment, "_stripe_get", down)
    with pytest.raises(RuntimeError):
        payment.revoke_refunded({"payment_intent": "pi_down", "refunded": True})


def test_free_report_emails_leave_room_for_receipts(monkeypatch):
    monkeypatch.setattr(config, "FREE_REPORT_EMAILS_PER_DAY", 2)
    monkeypatch.setattr(config, "EMAILS_PER_DAY", 3)
    monkeypatch.setattr(spend_limits, "_recent", {})
    assert [spend_limits.free_report_email_allowed() for _ in range(3)] == [True, True, False]
    spend_limits.count_email()  # a receipt still goes out


def test_a_partial_refund_leaves_the_report_unlocked(monkeypatch):
    with get_db() as db:
        db.execute("INSERT INTO bills (id) VALUES (78)")
        db.execute("INSERT INTO report_unlocks (bill_id, stripe_session_id, amount_cents, status) VALUES (78, 'cs_p', 1999, 'paid')")
    monkeypatch.setattr(payment, "_stripe_get", lambda path: {"data": [{"id": "cs_p"}]})
    payment.revoke_refunded({"payment_intent": "pi_p", "refunded": False})
    import report
    assert report.is_paid(78)


def test_an_unpaid_household_checkout_does_not_activate_a_plan():
    assert household.activate_from_session({"mode": "subscription", "payment_status": "unpaid", "metadata": {"user_id": "5"}}) is False


def test_twilio_webhooks_are_refused_with_no_auth_token(monkeypatch):
    monkeypatch.setattr(config, "TWILIO_AUTH_TOKEN", "")
    assert twilio_client.signature_is_valid("https://x", {"a": "b"}, "anything") is False


def test_sms_codes_stop_at_a_site_wide_ceiling(monkeypatch):
    monkeypatch.setattr(config, "SMS_CODES_TOTAL_PER_DAY", 2)
    monkeypatch.setattr(spend_limits, "_tell_the_team", lambda *a: None)
    spend_limits.count_sms_code()
    spend_limits.count_sms_code()
    with pytest.raises(HTTPException) as refused:
        spend_limits.count_sms_code()
    assert refused.value.status_code == 503


def test_the_post_checkout_lookup_needs_the_bill(monkeypatch):
    monkeypatch.setattr(config, "ENV", "production")  # localhost is trusted in development
    monkeypatch.setattr(config, "ADMIN_API_TOKEN", "x")
    with get_db() as db:
        db.execute("INSERT INTO bills (id) VALUES (79)")
        db.execute("INSERT INTO dispute_payments (bill_id, stripe_session_id, amount_cents, status) VALUES (79, 'cs_d', 4900, 'paid')")
    assert client.get("/api/dispute/session/cs_d").status_code == 403


# ── What is kept ──

def test_old_and_abandoned_records_are_purged_with_their_files(tmp_path):
    old = (datetime.utcnow() - timedelta(days=400)).strftime("%Y-%m-%d %H:%M:%S")
    stale = (datetime.utcnow() - timedelta(days=40)).strftime("%Y-%m-%d %H:%M:%S")
    upload = tmp_path / "denial.jpg"
    upload.write_bytes(b"x")
    with get_db() as db:
        db.execute("INSERT INTO debt_letters (letter_type, account_number, created_at) VALUES ('debt_validation', 'old', ?)", (old,))
        db.execute("INSERT INTO debt_letters (letter_type, account_number, created_at) VALUES ('debt_validation', 'unsent', ?)", (stale,))
        db.execute("INSERT INTO debt_letters (letter_type, account_number) VALUES ('debt_validation', 'new')")
        columns = {r[1] for r in db.execute("PRAGMA table_info(appeal_cases)")}
        assert {"denial_letter_path", "status", "created_at"} <= columns
    with get_db() as db:
        required = [r for r in db.execute("PRAGMA table_info(appeal_cases)") if r[3] and r[4] is None and not r[5]]
        values = {r[1]: "x" for r in required}
        values.update(denial_letter_path=str(upload), status="awaiting_payment", created_at=stale)
        db.execute(f"INSERT INTO appeal_cases ({', '.join(values)}) VALUES ({', '.join('?' * len(values))})", list(values.values()))
    compliance.purge_old_data()
    with get_db() as db:
        left = [r["account_number"] for r in db.execute("SELECT account_number FROM debt_letters")]
        cases = db.execute("SELECT COUNT(*) FROM appeal_cases").fetchone()[0]
    assert left == ["new"] and cases == 0 and not upload.exists()


def test_the_daily_jobs_run_the_retention_purge(monkeypatch):
    ran = []
    monkeypatch.setattr(compliance, "purge_old_data", lambda: ran.append(1) or 0)
    for name in ("process_due_followups",):
        monkeypatch.setattr(daily_jobs.dispute_service, name, lambda: 0)
    monkeypatch.setattr(daily_jobs.hold_calls, "reap_stale_calls", lambda: None)
    monkeypatch.setattr(daily_jobs.mail_tracking, "catch_up", lambda: None)
    monkeypatch.setattr(daily_jobs.mail_tracking, "forget_old_letters", lambda: None)
    monkeypatch.setattr(daily_jobs.rule_learning, "nightly_update", lambda: None)
    monkeypatch.setattr(daily_jobs.ocr_quality, "record_weekly", lambda: None)
    monkeypatch.setattr(daily_jobs.runpy, "run_path", lambda *a, **k: None)
    daily_jobs.run_daily_jobs()
    assert ran == [1]


def test_deleting_an_account_deletes_its_appeals(monkeypatch):
    import device_appeals
    import mobile_accounts
    removed = []
    monkeypatch.setattr(device_appeals, "delete_for_device", removed.append)
    monkeypatch.setattr(mobile_accounts, "_account_device_ids", lambda account_id: ["dev-1"])
    monkeypatch.setattr(mobile_accounts, "revoke_refresh_token", lambda token: None)
    mobile_accounts.delete_account({"id": 1, "apple_refresh_token": None}, delete_bill=lambda bill_id: None)
    assert removed == ["dev-1"]


def test_emails_are_not_written_to_the_logs(monkeypatch, caplog):
    import email_service
    monkeypatch.setattr(config, "RESEND_API_KEY", "")
    with caplog.at_level(logging.WARNING):
        email_service.send_email("someone@example.com", "Hi", "<p>Hi</p>")
    assert "someone@example.com" not in caplog.text


# ── Later hardening ──

def test_pages_send_a_content_security_policy():
    page = client.get("/")
    assert "object-src 'none'" in page.headers["content-security-policy"] and "frame-ancestors 'none'" in page.headers["content-security-policy"]
    embed = client.get("/calculator/embed")
    assert "frame-ancestors 'self'" in embed.headers["content-security-policy"] and embed.headers["x-frame-options"] == "SAMEORIGIN"


def test_apple_refresh_tokens_are_stored_encrypted():
    import mobile_accounts
    sealed = mobile_accounts.seal("r.apple-token")
    assert sealed.startswith(mobile_accounts.SEALED) and "apple-token" not in sealed
    assert mobile_accounts.unseal(sealed) == "r.apple-token"
    assert mobile_accounts.unseal("plain-old-token") == "plain-old-token"
    with get_db() as db:
        db.execute("INSERT INTO mobile_accounts (apple_sub, apple_refresh_token) VALUES ('sub-1', 'plain-old-token')")
    assert mobile_accounts.seal_stored_tokens() == 1
    with get_db() as db:
        stored = db.execute("SELECT apple_refresh_token FROM mobile_accounts WHERE apple_sub = 'sub-1'").fetchone()[0]
    assert stored.startswith(mobile_accounts.SEALED) and mobile_accounts.unseal(stored) == "plain-old-token"
