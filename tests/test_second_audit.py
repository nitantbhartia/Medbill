"""Bugs found by the December 2026 audit. Each test fails on the code as it was."""

import io
import json
from datetime import date, timedelta

import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient
from PIL import Image

import appeal_case_letter
import appeal_rules as rules
import api
import assistance_application
import config
import debt_fighter
import device_appeals
import dispute_timeline
import log_privacy
import mail_orders
import mail_tracking
import mobile_purchases
import outcome_verification
import own_price
import report
import scan_limits
import scanner
from analyzer import analyze_bill, save_bill_and_findings
from db import get_db
from main import app
from tests.conftest import SAMPLE_BILL

DAY = date(2026, 8, 20)


def _bill(**changes) -> int:
    bill = {**SAMPLE_BILL, **changes}
    return save_bill_and_findings(None, bill, analyze_bill(bill, "33021"))


# ── Appeal deadlines ──

def test_a_final_no_gets_the_external_review_deadline_not_another_internal_appeal():
    by, why = rules.final_decision_deadline("employer", DAY, None)
    assert by == DAY + timedelta(days=120) and "external review" in why
    assert rules.final_decision_deadline("medicare_advantage", DAY, None)[0] is None  # the plan forwards it itself


def test_not_knowing_the_plan_type_never_overrides_the_date_on_the_letter():
    printed = DAY + timedelta(days=180)
    assert rules.appeal_deadline("unknown", DAY, printed)[0] == printed
    assert rules.appeal_deadline("employer", DAY, DAY + timedelta(days=200))[0] == DAY + timedelta(days=180)  # a known rule still wins when earlier


def test_medicaid_hearing_uses_the_shortest_window_a_state_may_set():
    assert rules.next_level_deadline("medicaid", DAY) == DAY + timedelta(days=90)


def _case(**changes) -> dict:
    found = {"document_kind": "denial", "insurer_name": "Acme Health", "plan_type_hint": "employer", "letter_date": DAY.isoformat(),
             "service_description": "Knee surgery", "denial_codes": ["50"], "amount_denied": 900, **changes}
    return device_appeals.get("phone-a", device_appeals.create("phone-a", found))


def test_a_scanned_final_no_is_followed_through_the_app():
    case = _case(is_final_decision=True)
    view = device_appeals.view(case)
    assert view["deadline"]["date"] == (DAY + timedelta(days=120)).isoformat()
    assert any(step["title"] == "Ask for an independent review" for step in view["steps"])
    letter = appeal_case_letter.build(case, name="Ana Diaz", member_id="", claim_number="", attachments=[])
    assert "external review" in letter and "internal appeal" not in letter.split("I have completed your internal appeal")[0]
    assert letter.count("Sincerely,") == 1 and letter.rstrip().endswith("Ana Diaz")


@pytest.mark.parametrize("code,timing", [("50", "urgent"), ("55", "post_service"), ("197", "post_service"), ("27", "post_service"), ("242", "post_service")])
def test_letters_state_no_medical_fact_nobody_told_us(code, timing):
    case = {**_case(denial_codes=[code]), "timing": timing}
    text = appeal_case_letter.build(case, name="Ana", member_id="1", claim_number="2", attachments=[]) + appeal_case_letter.urgent_call_script(case)
    for claim in ("My doctor ordered", "My doctor believes", ". It is an accepted treatment", "because the care was medically necessary",
                  ". I was covered then", "because the care was \"emergency"):
        assert claim not in text


# ── Financial assistance ──

def test_the_app_gets_plain_lines_and_the_letter_has_no_code_in_it():
    lines = debt_fighter.documents_to_gather()
    assert lines and all(isinstance(line, str) for line in lines)
    made = assistance_application.build(_bill(), 150, 2, "FL", lines)
    assert "{" not in made["letter"] and "['" not in made["letter"] and "I can provide" not in made["letter"]
    assert f"{dispute_timeline.today():%B %-d, %Y}" in made["letter"]


# ── Savings ──

def test_a_bill_with_only_a_total_can_show_a_saving():
    bill_id = _bill(total_patient_owes=None, total_charged=5008.0)
    assert outcome_verification.record_reported(bill_id, {"total_patient_owes": None, "total_charged": 5008.0}, "reduced", 1008.0) == 4000


def test_paying_part_of_a_bill_is_not_a_saving(monkeypatch):
    bill_id = _bill(total_patient_owes=1650.0)
    statement = {"total_patient_owes": 1150.0, "provider_name": SAMPLE_BILL["provider_name"]}
    monkeypatch.setattr(outcome_verification.scan_pipeline, "extract_pages", lambda images: statement)
    paid_it = outcome_verification.verify_with_statement(bill_id, "phone-a", [(b"x", "image/png")], paid=500)
    assert paid_it == {"verified": False, "reason": "paid_not_lowered"}
    assert outcome_verification.verify_with_statement(bill_id, "phone-a", [(b"x", "image/png")], paid=200)["actual_savings"] == 300


def test_their_own_price_never_claims_more_than_is_owed(monkeypatch):
    items = [{"id": 1, "cpt_code": "74177", "charged_amount": 6000.0, "patient_responsibility": 800.0, "patient_share_estimated": 0, "quantity": 1},
             {"id": 2, "cpt_code": "70551", "charged_amount": 5000.0, "patient_responsibility": None, "quantity": 1},
             {"id": 3, "cpt_code": "71046", "charged_amount": 900.0, "patient_responsibility": 750.0, "patient_share_estimated": 1, "quantity": 1}]
    monkeypatch.setattr(own_price, "get_bill_results", lambda bill_id: {"bill": {"total_patient_owes": 1650.0, "total_charged": 11900.0}, "line_items": items})
    monkeypatch.setattr(own_price, "find_hospital_match", lambda *a: {"facility_id": "F1"})
    monkeypatch.setattr(own_price, "posted_price", lambda facility, code: {"cash_price": 100.0})
    found = own_price.compare(1)
    assert [line["line_id"] for line in found["lines"]] == [1] and found["savings"] == 700


# ── Money ──

def test_an_app_store_test_purchase_never_mails_a_real_letter(monkeypatch):
    bill_id = _bill()
    monkeypatch.setattr(mobile_purchases, "_in_mock_mode", lambda: False)
    monkeypatch.setattr(mobile_purchases, "_fetch_subscriber", lambda device: {"non_subscriptions": {
        config.REVENUECAT_MAILED_PRODUCT_ID: [{"store_transaction_id": "t1", "is_sandbox": True}]}})
    mobile_purchases.unlock_with_purchase("phone-a", bill_id, "t1")
    assert report.is_paid(bill_id)  # App Review still sees the letter
    for call in ("create_letter", "cancel_letter", "get_letter", "verify_address", "find_letter"):
        monkeypatch.setattr(mail_orders.lob_client, call, lambda *a, **k: pytest.fail("a test purchase reached the printer"))
    made = mail_orders.create_with_credit("phone-a", bill_id, "dispute", "Letter", {"name": "A"}, {"name": "B"}, 10.0,
                                          mobile_purchases.mail_credit("phone-a", bill_id))
    mail_orders.submit(made["row_id"])
    order = mail_orders.get_order(made["order_id"])
    assert order["status"] == "printing" and order["lob_id"].startswith("sandbox_")
    mail_tracking.catch_up()
    assert mail_orders.cancel(order)


def test_a_refunded_web_report_stays_locked():
    bill_id = _bill()
    report.record_pending(bill_id, "cs_1", "a@example.org")
    assert report.mark_paid("cs_1") == bill_id
    with get_db() as db:
        db.execute("UPDATE report_unlocks SET status = 'refunded' WHERE stripe_session_id = 'cs_1'")
    assert report.mark_paid("cs_1") is None and not report.is_paid(bill_id)


def test_a_purchase_is_never_spent_without_unlocking(monkeypatch):
    monkeypatch.setattr(mobile_purchases, "_transaction", lambda *a: (mobile_purchases.REPORT_PRODUCTS[0], False))
    monkeypatch.setattr(config, "REPORT_PRICE_CENTS", object())  # saving the unlock fails halfway through
    with pytest.raises(Exception):
        mobile_purchases.unlock_with_purchase("phone-a", 1, "t9")
    with get_db() as db:
        assert not db.execute("SELECT 1 FROM spent_purchases WHERE purchase_key = 'iap:t9'").fetchone()


# ── Limits ──

@pytest.mark.real_uploads
def test_junk_and_huge_pdfs_are_refused_before_they_count():
    client = TestClient(app, base_url="https://testserver")
    assert client.post("/api/scan", files={"images": ("a.png", b"x", "image/png")}, data={"zip_code": "33021"}).status_code == 400
    with get_db() as db:
        assert db.execute("SELECT COUNT(*) FROM scan_attempts").fetchone()[0] == 0
    from pypdf import PdfWriter
    writer = PdfWriter()
    for _ in range(config.SCAN_MAX_PDF_PAGES + 1):
        writer.add_blank_page(72, 72)
    out = io.BytesIO()
    writer.write(out)
    with pytest.raises(HTTPException) as refused:
        scanner.check_upload(out.getvalue(), "application/pdf")
    assert refused.value.status_code == 400
    photo = io.BytesIO()
    Image.new("RGB", (40, 40)).save(photo, "PNG")
    scanner.check_upload(photo.getvalue(), "image/png")


def test_one_ipv6_home_counts_once_and_paying_customers_keep_a_reserve(monkeypatch):
    assert api._network(api._ip("2001:db8:1:2::1")) == api._network(api._ip("2001:db8:1:2:ffff::9"))
    assert api._network(api._ip("203.0.113.7")) == "203.0.113.7"
    monkeypatch.setattr(config, "SCAN_DAILY_LIMIT_TOTAL", 5)
    for n in range(4):
        scan_limits.check_and_count(f"v{n}", f"ip{n}", 9, 9)
    with pytest.raises(HTTPException):
        scan_limits.check_and_count("v9", "ip9", 9, 9)
    scan_limits.check_and_count("v10", "ip10", 9, 9, paid=True)


# ── Privacy ──

def test_private_links_are_hidden_in_the_log():
    for path in ("/my-report/abc123", "/appeals/open/xyz", "/report/success?session_id=cs_live_1", "/api/webhooks/inbound-email?token=s3"):
        shown = log_privacy.redact(path)
        assert "[hidden]" in shown and not any(secret in shown for secret in ("abc123", "xyz", "cs_live_1", "s3"))
    assert log_privacy.redact("/hospitals/fl/") == "/hospitals/fl/"


def test_an_appeal_opens_on_the_same_persons_other_phone_only():
    case = _case()
    with get_db() as db:
        account = db.execute("INSERT INTO mobile_accounts (apple_sub) VALUES ('sub-1')").lastrowid
        for device, owner in (("phone-a", account), ("phone-b", account), ("phone-c", None)):
            db.execute("INSERT OR IGNORE INTO mobile_devices (device_id, token_hash, account_id) VALUES (?, ?, ?)", (device, f"h-{device}", owner))
            db.execute("UPDATE mobile_devices SET account_id = ? WHERE device_id = ?", (owner, device))
    assert device_appeals.get("phone-b", case["id"])["is_owner"] and device_appeals.for_device("phone-b")
    assert device_appeals.get("phone-c", case["id"]) is None and not device_appeals.for_device("phone-c")
