"""The number to ask for: every charge comes down once, and only for reasons the hospital's own records support."""

import pytest
from fastapi.testclient import TestClient

import ask_number
import config
import own_price
import report
from analyzer import analyze_bill, save_bill_and_findings
from main import app

client = TestClient(app)
CASH = {"99284": 1500.0, "74177": 2000.0}


def line(code, name, amount, **more):
    return {"cpt_code": code, "description": name, "quantity": 1, "charged_amount": amount, "date_of_service": "2026-11-03", **more}


def save(lines, total, owes=None, insurer=None):
    bill = {"provider_name": "Test Hospital", "insurer_name": insurer, "total_charged": total, "total_patient_owes": owes, "line_items": [dict(item) for item in lines]}  # saving fills in shares on the lines
    return save_bill_and_findings(None, bill, analyze_bill(bill, "33606"), "33606")


@pytest.fixture(autouse=True)
def hospital(monkeypatch):
    monkeypatch.setattr(config, "SLIM_LAUNCH", True)
    monkeypatch.setattr(own_price, "find_hospital_match", lambda *a: {"facility_id": "T1", "name": "Test Hospital", "city": "Tampa", "state": "FL"})
    monkeypatch.setattr(own_price, "posted_price", lambda facility, code: {"cash_price": CASH[code], "gross_charge": None, "data_year": 2026,
                        "source_url": "https://example.org/prices.csv", "source_updated_on": "2026-06-01"} if code in CASH else None)


ER, CT, LAB = line("99284", "ER VISIT", 4000.0), line("74177", "CT SCAN", 5000.0), line("80053", "BLOOD PANEL", 400.0)


def test_a_repeat_comes_off_once_and_is_not_also_lowered_to_the_cash_price():
    found = ask_number.build(save([ER, CT, dict(CT), LAB], 14400.0))
    assert found["repeat_off"] == 5000.0 and found["cash_off"] == 2500.0 + 3000.0
    assert found["number"] == 3900.0 == 1500 + 2000 + 400, "a charge with no posted cash price stays as billed"


def test_no_number_without_a_cash_price_or_when_the_lines_dont_fit_the_total():
    assert ask_number.build(save([LAB, dict(LAB)], 800.0)) is None
    assert ask_number.build(save([ER, CT], 6000.0)) is None, "the lines add up to more than the bill: something was misread"
    assert ask_number.build(save([ER, CT], 9000.0, owes=1200.0)) is None, "insurance paid part, and the bill doesn't say of what"


def test_an_insured_bill_needs_a_balance():
    assert ask_number.build(save([ER, CT], 9000.0, insurer="Aetna")) is None, "the full charges aren't what an insured person is asked to pay"
    assert own_price.compare(save([ER, CT], 9000.0, insurer="Aetna"))["lines"] == []
    assert ask_number.build(save([ER, CT], 9000.0, owes=9000.0, insurer="Aetna"))["number"] == 3500.0


def test_a_share_shown_per_line_is_what_comes_down():
    lines = [{**ER, "patient_responsibility": 1800.0}, {**CT, "patient_responsibility": 0.0}]
    found = ask_number.build(save(lines, 9000.0, owes=1800.0))
    assert (found["now"], found["number"]) == (1800.0, 1500.0)


def test_the_number_is_free_and_the_letter_comes_with_the_report(monkeypatch):
    bill = save([ER, CT, dict(CT), LAB], 14400.0)
    page = client.get(f"/results/{bill}").text
    assert "Ask to pay $3,900, not $14,400" in page and "Get the letter, for $" in page
    assert "Dear Billing Department" not in page and "cash price is $1,500.00" not in page
    assert 'id="cash-price"' not in page, "one card about cash prices, not two"
    monkeypatch.setattr(report, "is_unlocked", lambda bill_id: True)
    page = client.get(f"/results/{bill}").text
    assert "correct it to $3,900.00" in page and "Your posted cash price is $1,500.00" in page and page.count("Dear Billing Department") == 1


@pytest.mark.parametrize("unlocked", [False, True])
def test_the_number_reads_in_spanish(monkeypatch, unlocked):
    from tests.test_es_flow import _Words
    monkeypatch.setattr(config, "ES_PAGES_ENABLED", True)
    bill = save([ER, CT, dict(CT), LAB], 14400.0)
    monkeypatch.setattr(report, "is_unlocked", lambda bill_id: unlocked)
    page = client.get(f"/results/{bill}?lang=es").text
    assert "Pida pagar $3,900, no $14,400" in page and ("Dear Billing Department" in page) == unlocked
    card = page[page.index('id="ask"'):page.index("Abrir la lista de precios del hospital")]
    reader = _Words()
    reader.feed("<div " + card)
    english = {w for w in reader.words if any(word in w.lower().split() for word in ("the", "you", "your", "letter", "charge", "charges", "ask", "hospital's"))}
    assert not english, english


def test_the_app_gets_the_number_and_a_locked_bill_hides_the_charges(monkeypatch):
    from tests.test_own_price import device
    phone = device()
    bill = save([ER, CT, dict(CT), LAB], 14400.0)
    monkeypatch.setattr("mobile_auth.require_device_bill_access", lambda *a: None)
    ask = client.get(f"/api/m/bills/{bill}/own-prices", headers=phone).json()["data"]["ask"]
    assert (ask["number"], ask["now"], ask["repeat_count"], ask["repeat_lines"]) == (3900.0, 14400.0, 1, [])
    monkeypatch.setattr(report, "is_unlocked", lambda bill_id: True)
    ask = client.get(f"/api/m/bills/{bill}/own-prices", headers=phone).json()["data"]["ask"]
    assert ask["repeat_lines"][0]["asked"] == 5000.0


@pytest.mark.parametrize("lang,title", [("", "You may qualify for free or lower-cost care"), ("?lang=es", "Es posible que califique")])
def test_income_limits_show_without_paying(monkeypatch, lang, title):
    monkeypatch.setattr(config, "ES_PAGES_ENABLED", True)
    monkeypatch.setattr("free_care.reported_limits", lambda facility: {"free_percent": 200, "discount_percent": None, "tax_year": "2024",
                        "source_url": "https://example.org/filing", "page_url": "/free-care/fl/tampa/test-hospital/"})
    page = client.get(f"/results/{save([LAB], 400.0)}{lang}").text
    card = page[page.index('id="free-care"'):]
    assert title in card and f"${2 * config.FPL_ONE_PERSON:,}" in card and "2024" in card
    assert "Discounted care" not in card and "con descuento" not in card, "only the limits it reported"
