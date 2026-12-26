"""The shortest honest way from a scan to its result, and the alarm for a checkout that can't take real money."""

import logging

import pytest
from fastapi.testclient import TestClient

import config
import db as _db
import line_confirmation
import main
import payment

client = TestClient(main.app)


def _bill(lines, total=300.0, zip_code="10001", owes=None):
    """lines: (code, charged, confidence, needs_confirm)"""
    with _db.get_db() as db:
        bill_id = db.execute("INSERT INTO bills (provider_name, bill_date, zip_code, total_charged, total_patient_owes, status) "
                             "VALUES ('Test Hospital', '2026-12-01', ?, ?, ?, 'scanned')", (zip_code, total, owes)).lastrowid
        for code, charged, confidence, needs_confirm in lines:
            db.execute("INSERT INTO line_items (bill_id, cpt_code, description, quantity, charged_amount, extraction_confidence, needs_confirm) "
                       "VALUES (?, ?, 'Office visit', 1, ?, ?, ?)", (bill_id, code, charged, confidence, needs_confirm))
    return bill_id


CLEAR = [("99214", 100.0, "high", 0), ("85025", 200.0, "high", 0)]


def test_a_clearly_read_bill_goes_straight_to_its_result():
    assert line_confirmation.needs_review(_bill(CLEAR)) is False


@pytest.mark.parametrize("lines,total", [
    ([("99214", 100.0, "medium", 0), ("85025", 200.0, "high", 0)], 300.0),
    ([("99214", 100.0, "high", 1), ("85025", 200.0, "high", 0)], 300.0),
    ([("99214", None, "high", 0), ("85025", 200.0, "high", 0)], 300.0),
    ([(None, 100.0, "high", 0), (None, 200.0, "high", 0)], 300.0),
    (CLEAR, 400.0),
    (CLEAR, None),
    ([], 300.0),
])
def test_anything_unclear_is_checked_by_the_person_first(lines, total):
    assert line_confirmation.needs_review(_bill(lines, total)) is True


def test_a_missing_zip_stops_at_confirm_but_keeps_clear_lines_folded():
    bill_id = _bill(CLEAR, zip_code="00000")
    assert line_confirmation.needs_review(bill_id) is True
    page = client.get(f"/confirm/{bill_id}").text
    assert "<details>" in page and "<details open>" not in page and 'id="confirm-zip"' in page


def test_the_result_links_back_to_fix_a_misread_line():
    bill_id = _bill(CLEAR)
    assert f'<a href="/confirm/{bill_id}">Something read wrong? Fix it</a>' in client.get(f"/results/{bill_id}").text


def test_unclear_lines_are_open_on_the_confirm_page():
    assert "<details open>" in client.get(f"/confirm/{_bill(CLEAR, total=400.0)}").text


def test_scan_page_puts_the_upload_before_the_price_and_still_states_it():
    page = client.get("/scan").text
    main_part = page[page.index("<h1"):]
    assert main_part.index('id="upload-area"') < main_part.index("$19.99")
    assert "What happens to your upload" in main_part


@pytest.mark.parametrize("key,live", [("", False), ("sk_test_x", False), ("sk_live_x", True), ("rk_live_x", True)])
def test_takes_real_money_only_with_a_live_key(monkeypatch, key, live):
    monkeypatch.setattr(config, "STRIPE_SECRET_KEY", key)
    assert payment.takes_real_money() is live


def test_production_with_a_test_key_starts_but_says_so_loudly(monkeypatch, caplog):
    for name, value in {"ENV": "production", "DEBUG": False, "SECRET_KEY": "x" * 32, "ADMIN_API_TOKEN": "x",
                        "ALLOW_TEST_PURCHASES": False, "STRIPE_SECRET_KEY": "sk_test_x"}.items():
        monkeypatch.setattr(config, name, value)
    with caplog.at_level(logging.ERROR):
        main._check_production_config()
    assert "nobody can pay" in caplog.text
