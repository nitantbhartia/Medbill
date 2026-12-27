"""Insured bills, insurance statements, collector letters and summary bills: what each person is told."""

import pytest
from fastapi.testclient import TestClient

import analyzer
import config
import line_confirmation
import main
import scan_pipeline
import scanner
from charge_summary import group_findings_by_charge
from db import get_db

CT, LAB = "74177", "80053"


@pytest.fixture(autouse=True)
def rates(monkeypatch):
    monkeypatch.setattr(config, "INSURED_PRICE_INFO_ONLY", True)
    with get_db() as db:
        for code, rate in ((CT, 350.0), (LAB, 29.0)):
            db.execute("DELETE FROM medicare_rates WHERE cpt_code = ?", (code,))
            db.execute("INSERT INTO medicare_rates (cpt_code, facility_rate, non_facility_rate, locality, effective_year) VALUES (?, ?, ?, '0000000', 2026)", (code, rate, rate))


def line(code, amount, **extra):
    return {"cpt_code": code, "description": f"Service {code}", "quantity": 1, "charged_amount": amount, "date_of_service": "2026-11-14", **extra}


def bill(owes, *lines, **extra):
    lines = lines or (line(CT, 5870.0), line(LAB, 486.0))
    return {"provider_name": "Sample Hospital", "total_charged": sum(i["charged_amount"] or 0 for i in lines), "total_patient_owes": owes,
            "line_items": [dict(i) for i in lines], **extra}


def save(extracted):
    return scan_pipeline.check_and_save(extracted, "77030", None, None, "photo")


def types(analysis):
    return {f["type"] for f in analysis["findings"]}


def test_an_insurers_discount_printed_once_for_the_whole_bill_stops_price_flags():
    _, analysis = save(bill(724.0, insurer_name="Example Health Plan"))
    assert "price_info" in types(analysis) and not types(analysis) & {"price_markup", "benchmark_outlier", "eob_mismatch"}
    assert analysis["total_potential_savings"] == 0


def test_an_insurance_payment_row_counts_as_insurance_and_is_remembered():
    rows = (line(CT, 5870.0), line(LAB, 486.0), {"cpt_code": None, "description": "Insurance payment", "charged_amount": -5632.0})
    extracted = bill(724.0, *rows, total_charged=6356.0)
    bill_id, analysis = save(extracted)
    assert "price_markup" not in types(analysis)
    saved, rebuilt = scan_pipeline.rebuild_extracted(bill_id)
    assert saved["insurer_discounted"] == 1
    assert "price_markup" not in types(analyzer.analyze_bill(rebuilt, "77030"))


@pytest.mark.parametrize("extra", [{}, {"insurer_name": "Example Health Plan"}])
def test_someone_asked_for_the_full_charges_still_sees_price_flags(extra):
    _, analysis = save(bill(6356.0, **extra))
    assert "price_markup" in types(analysis)


def test_a_self_pay_discount_is_not_insurance():
    _, analysis = save(bill(4000.0))
    assert "price_markup" in types(analysis)


def test_a_charge_billed_twice_is_still_an_error_on_an_insured_bill():
    _, analysis = save(bill(724.0, line(CT, 5870.0), line(CT, 5870.0), insurer_name="Example Health Plan"))
    assert "duplicate_charge" in types(analysis)


def test_an_out_of_network_insured_bill_still_sees_price_flags():
    word = config.OUT_OF_NETWORK_WORDS[0]
    _, analysis = save(bill(3000.0, line(CT, 5870.0, description=f"CT scan {word}"), insurer_name="Example Health Plan"))
    assert "price_markup" in types(analysis)


def test_a_share_with_no_discount_printed_is_not_a_mismatch():
    lines = (line(CT, 5870.0, patient_responsibility=224.0), line(LAB, 486.0, patient_responsibility=0.0, insurance_paid=22.0))
    _, analysis = save(bill(224.0, *lines, insurer_name="Example Health Plan"))
    assert "eob_mismatch" not in types(analysis)


def test_already_discounted_prices_are_not_counted_beside_a_real_finding():
    def finding(id_, kind, code):
        return {"id": id_, "finding_type": kind, "severity": "medium" if kind != "price_info" else "low", "potential_savings": 100.0,
                "message": "m", "parsed_details": {"line_item": line(code, 500.0)}}
    summary = group_findings_by_charge([finding(1, "duplicate_charge", CT), finding(2, "price_info", LAB)])
    assert [c["code"] for c in summary["charges"]] == [CT] and not summary["info_only"]


@pytest.mark.parametrize("read,kept", [("insurance_statement", "insurance_statement"), ("collection_letter", "collection_letter"), ("bill", "bill"), (None, "bill"), ("receipt", "bill")])
def test_the_reader_only_names_documents_we_know(read, kept):
    assert scanner._add_confidence_flags({"document_type": read, "line_items": []})["document_type"] == kept


@pytest.mark.parametrize("read,insured", [(8190.0, True), ("-8190.00", True), (0, False), (None, False)])
def test_insurance_printed_once_for_the_whole_bill_is_noticed(read, insured):
    assert scanner._add_confidence_flags({"insurance_total": read, "line_items": []})["insurer_discounted"] is insured


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setattr(main, "require_bill_access", lambda *a, **k: None)
    return TestClient(main.app)


def pages(client, bill_id):
    return client.get(f"/confirm/{bill_id}").text, client.get(f"/results/{bill_id}").text


def test_a_statement_is_named_and_sells_nothing(client):
    bill_id, _ = save(bill(724.0, insurer_name="Example Health Plan", document_type="insurance_statement"))
    assert line_confirmation.needs_review(bill_id)
    for page in pages(client, bill_id):
        assert "insurance statement, not a bill" in page and "$724.00" in page
        assert 'id="statement-files"' not in page
        assert "billing errors we found" not in page and "Unlock my report" not in page and "summary bill" not in page


def test_a_statement_with_only_an_open_question_sells_nothing(client):
    bill_id, _ = save(bill(500.0, line("99285", 2900.0), insurer_name="Example Health Plan", document_type="insurance_statement"))
    page = client.get(f"/results/{bill_id}").text
    assert "insurance statement, not a bill" in page and "Unlock my report" not in page


def test_an_insured_summary_bill_never_claims_its_charges_were_checked(client):
    bill_id, _ = save(bill(724.0, {"cpt_code": None, "description": "Emergency room", "charged_amount": 3940.0}, insurer_name="Example Health Plan"))
    page = client.get(f"/results/{bill_id}").text
    assert "Nothing is billed twice" not in page and "billing codes" in page


def test_a_collectors_letter_points_to_the_letter_that_asks_for_proof(client):
    bill_id, _ = save(bill(2451.0, {"cpt_code": None, "description": "Balance", "charged_amount": 2310.0}, document_type="collection_letter"))
    assert line_confirmation.needs_review(bill_id)
    for page in pages(client, bill_id):
        assert "debt collector&rsquo;s letter" in page and "/tools/debt-validation-letter-generator/" in page and "Unlock my report" not in page


def test_a_bill_with_no_lines_can_still_reach_its_results(client):
    bill_id, _ = save({"provider_name": "Sample Hospital", "total_patient_owes": 1480.0, "line_items": []})
    confirm, results = pages(client, bill_id)
    assert "This looks like a summary bill" in confirm and f'href="/results/{bill_id}"' in confirm and "Do the lines add up?" not in confirm
    assert "check the prices on this bill" in results


def test_a_clean_insured_bill_asks_for_the_statement_first(client):
    bill_id, _ = save(bill(724.0, insurer_name="Example Health Plan"))
    page = client.get(f"/results/{bill_id}").text
    assert "One more check to do" in page and page.count('id="insurance"') == 1
    assert "Unlock my report" not in page and "charges far above Medicare" not in page


def test_the_stricter_visit_and_insurance_rules_are_on_unless_turned_off():
    """conftest turns the flags off for every test, so this reads the settings as a server would."""
    import os
    import subprocess
    import sys
    env = {k: v for k, v in os.environ.items() if k not in ("ER_LEVEL_RULE_V2", "INSURED_PRICE_INFO_ONLY")}
    said = subprocess.run([sys.executable, "-c", "import config; print(config.ER_LEVEL_RULE_V2, config.INSURED_PRICE_INFO_ONLY)"],
                          capture_output=True, text=True, env=env, check=True)
    assert said.stdout.split() == ["True", "True"]


def test_no_zero_dollar_headline_when_there_is_only_a_question(client, monkeypatch):
    bill_id, _ = save(bill(724.0, line("99284", 2900.0), insurer_name="Example Health Plan"))
    assert "$0</span>" not in client.get(f"/results/{bill_id}").text


@pytest.mark.parametrize("kind,says", [("insurance_statement", "not a bill"), ("collection_letter", "prove the debt"), ("bill", None)])
def test_the_app_is_told_when_the_page_is_not_a_bill(kind, says):
    import mobile_view
    bill_id, _ = save(bill(724.0, insurer_name="Example Health Plan", document_type=kind))
    warning = mobile_view.build_bill_view(bill_id, "device-1")["read_warning"]
    assert (says in warning) if says else warning is None
