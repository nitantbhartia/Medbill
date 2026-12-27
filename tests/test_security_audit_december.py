"""December 2026 security audit: one oversized or odd request must not stop the site or fill the disk."""

import time

import pytest
from fastapi.testclient import TestClient

import api
import config
import main
import pasted_bill
import payment
import web_appeals
from emails import valid_email

client = TestClient(main.app, raise_server_exceptions=False)
HUGE_EMAIL = "a@" + "." * 40000 + " x"


@pytest.fixture(autouse=True)
def fresh_limits():
    api._rate_buckets.clear()
    api._tools_rate_buckets.clear()


@pytest.mark.parametrize("text", ["1," * 30000, "1,111" * 12000, ",111" * 15000, "$" * 60000, "99285 " * 10000, "(" * 60000])
def test_a_wall_of_characters_is_read_quickly(text):
    start = time.perf_counter()
    try:
        pasted_bill.read(text)
    except pasted_bill.NothingToCheck:
        pass
    assert time.perf_counter() - start < 1


@pytest.mark.parametrize("text, amount", [("$1,234.50", 1234.5), ("450.00", 450), ("-$12.00", -12), ("(300.00)", -300), ("$1,234,567.89", 1234567.89), ("$4500", 4500), ("$12,000", 12000)])
def test_ordinary_amounts_still_read(text, amount):
    assert pasted_bill._amounts(f"99285 ER visit {text}") == [amount]


def test_a_huge_email_is_refused_at_once():
    start = time.perf_counter()
    assert not valid_email(HUGE_EMAIL) and valid_email(" pat@example.com ")
    reminder = client.post("/api/itemized-bill/reminder", json={"email": HUGE_EMAIL, "hospital_name": "General"})
    register = client.post("/account/register", data={"email": HUGE_EMAIL, "password": "long enough", "name": "Pat"})
    assert reminder.status_code == 400 and 400 <= register.status_code < 500
    assert time.perf_counter() - start < 2


def test_json_bodies_have_a_size_limit():
    big = {"email": "a@b.co", "hospital_name": "x" * (config.MOBILE_JSON_MAX_BYTES + 1)}
    assert client.post("/api/itemized-bill/reminder", json=big).status_code == 413


def test_consent_needs_a_bill_and_short_text():
    assert client.post("/api/consent", data={"consent_type": "tos", "consent_version": "v1"}).status_code == 422
    assert client.post("/api/consent", data={"bill_id": 1, "consent_type": "x" * 1_000_000, "consent_version": "v1"}).status_code == 422


@pytest.mark.parametrize("params", [
    "text", {"name": "check_hospital_bill", "arguments": "text"},
    {"name": "check_hospital_bill", "arguments": {"charges": [{"billing_code": "99285", "amount": 1e999}], "zip_code": "33606"}},
    {"name": "check_hospital_bill", "arguments": {"charges": [{"billing_code": "99285", "amount": 100}], "zip_code": {"a": 1}}},
    {"name": "check_hospital_bill", "arguments": {"charges": ["text", None], "zip_code": "33606"}},
])
def test_odd_assistant_requests_get_an_answer(params):
    import json
    reply = client.post("/mcp", content=json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": params}))
    assert reply.status_code == 200, reply.text[:200]
    assert "error" in reply.json() or reply.json()["result"]["isError"]


def test_accents_in_a_secret_are_refused_not_a_crash(monkeypatch):
    monkeypatch.setattr(config, "ADMIN_API_TOKEN", "secret")
    monkeypatch.setattr(config, "INBOUND_WEBHOOK_SECRET", "secret")
    assert client.get("/ops/data-quality", headers={"x-admin-token": "é".encode()}).status_code == 403
    assert client.post("/api/webhooks/inbound-email?token=é", json={}).status_code == 403
    assert payment.verify_webhook_signature(b"\xff\xfe", f"t={int(time.time())},v1=é", "secret") is False


def test_the_appeal_link_page_tells_google_nothing(monkeypatch):
    monkeypatch.setattr(config, "GA_MEASUREMENT_ID", "G-TEST")
    monkeypatch.setattr(web_appeals, "open_link", lambda token: (1, "pat@example.com"))
    page = client.get("/appeals/open/some-token")
    assert page.status_code == 200 and "googletagmanager" not in page.text


def test_pages_about_a_bill_are_not_stored_by_the_browser():
    assert client.get("/my-bills").headers["cache-control"] == "no-store, private"


def test_every_page_escapes_names_inside_its_scripts():
    """JSON-LD goes into the page unescaped, so a name from an imported file must not be able to close the script tag."""
    from pathlib import Path
    for path in Path(".").glob("*.py"):
        for line in path.read_text().splitlines():
            if "_schema_json" in line and "json.dumps" in line:
                assert "u003c" in line, f"{path}: {line.strip()}"
