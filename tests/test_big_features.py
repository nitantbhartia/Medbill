"""Three checks that go past the bill's prices: the bill against the insurer's statement, surprise bills under the
No Surprises Act, and a financial assistance application the app can mail."""

import pytest

import config
import dispute_workflow
import mail_letter
import scan_pipeline
from db import get_db
from tests.conftest import SAMPLE_BILL
from tests.test_mail_orders import HOSPITAL, SENDER, lob, stripe  # noqa: F401
from tests.test_mobile_routes import PAGE, client, mobile_setup, new_device, scan  # noqa: F401
from validators.balance_billing import check_bill_above_eob
from validators.nsa import check_no_surprises_act

EOB_PAGE = ("eob_pages", ("eob.jpg", b"fake-eob", "image/jpeg"))


def scan_with_statement(monkeypatch, eob, bill=None):
    monkeypatch.setattr(scan_pipeline, "extract_pages", lambda images: eob if images[0][0] == b"fake-eob" else dict(bill or SAMPLE_BILL))
    device_id, headers = new_device()
    response = client.post("/api/m/scan", files=[PAGE, EOB_PAGE], data={"zip_code": "33021"}, headers=headers)
    assert response.status_code == 200, response.text
    return device_id, headers, response.json()["data"]["bill_id"]


def findings(bill_id, kind):
    with get_db() as db:
        return [dict(row) for row in db.execute("SELECT * FROM findings WHERE bill_id = ? AND finding_type = ?", (bill_id, kind))]


# ── 1. The bill against the insurer's statement ────────────────────────────────────────────────────────────────────

def test_a_bill_above_the_statement_is_a_finding_worth_the_difference(monkeypatch):
    eob = {"bill_date": "2026-10-03", "total_patient_owes": 640.0, "line_items": []}
    _, _, bill_id = scan_with_statement(monkeypatch, eob)
    [found] = findings(bill_id, "bill_above_eob")
    assert found["severity"] == "high"
    assert found["potential_savings"] == pytest.approx(4215.0 - 640.0)
    assert "$640.00" in found["message"] and "$4,215.00" in found["message"]


def test_the_letter_cites_the_statement_once(monkeypatch):
    eob = {"bill_date": "2026-10-03", "total_patient_owes": 640.0, "line_items": []}
    _, _, bill_id = scan_with_statement(monkeypatch, eob)
    letter = dispute_workflow.build_dispute_letter(bill_id)["letter"]
    assert "BALANCE IS MORE THAN MY INSURER SAYS I OWE" in letter
    assert "dated October 3, 2026 shows my responsibility for this care as $640.00" in letter
    assert letter.count("$3,575.00") == 1


def test_a_bill_that_matches_the_statement_has_no_finding(monkeypatch):
    eob = {"bill_date": "2026-10-03", "total_patient_owes": SAMPLE_BILL["total_patient_owes"] - config.EOB_MATCH_TOLERANCE_DOLLARS,
           "line_items": []}
    _, _, bill_id = scan_with_statement(monkeypatch, eob)
    assert findings(bill_id, "bill_above_eob") == []


def test_out_of_network_softens_the_finding():
    bill = {"total_patient_owes": 900.0, "eob_patient_owes": 200.0,
            "line_items": [{"cpt_code": "99213", "adjustment_codes": ["PR-242"]}]}
    found = check_bill_above_eob(bill)
    assert found["severity"] == "medium" and found["facts"]["out_of_network"] is True
    assert "may be allowed to bill above your share" in found["message"]


def test_the_statement_survives_a_recheck(monkeypatch):
    """Confirming a line or rechecking a report rebuilds the bill from the database, so the statement total has to be there."""
    eob = {"bill_date": "2026-10-03", "total_patient_owes": 640.0, "line_items": []}
    _, _, bill_id = scan_with_statement(monkeypatch, eob)
    _, extracted = scan_pipeline.rebuild_extracted(bill_id)
    assert extracted["eob_patient_owes"] == 640.0
    assert check_bill_above_eob(extracted)["potential_savings"] == pytest.approx(3575.0)


def test_statement_codes_and_allowed_amounts_are_merged_into_the_bill():
    bill = {"line_items": [{"cpt_code": "70450", "charged_amount": 1800.0}]}
    eob = {"total_patient_owes": 120.0, "line_items": [{"cpt_code": "70450", "allowed_amount": 310.0, "adjustment_codes": ["CO-242"]}]}
    merged = scan_pipeline.analyzer.merge_eob_into_extracted(bill, eob)
    assert merged["line_items"][0]["allowed_amount"] == 310.0
    assert merged["line_items"][0]["adjustment_codes"] == ["CO-242"]
    assert merged["eob_patient_owes"] == 120.0


# ── 2. Surprise bills ──────────────────────────────────────────────────────────────────────────────────────────────

@pytest.mark.parametrize("lines, kinds", [
    ([{"cpt_code": "99285", "description": "ER visit, out of network"}], ["emergency"]),
    ([{"cpt_code": "99284"}, {"cpt_code": "71046", "adjustment_codes": ["CO-242"]}], ["emergency"]),
    ([{"cpt_code": "A0431", "description": "Rotary wing air transport"}, {"cpt_code": "99291", "description": "non-par"}],
     ["emergency", "air_ambulance"]),
    ([{"cpt_code": "00840", "description": "Anesthesia", "adjustment_codes": ["PR 243"]}], ["ancillary"]),
    ([{"cpt_code": "88305", "description": "Pathology, out-of-network"}], ["ancillary"]),
    ([{"cpt_code": "27447", "modifiers": ["AS"], "description": "Assistant at surgery, non-participating"}], ["ancillary"]),
])
def test_care_the_law_covers_is_flagged(lines, kinds):
    found = check_no_surprises_act({"line_items": lines})
    assert found["facts"]["kinds"] == kinds


@pytest.mark.parametrize("lines", [
    [{"cpt_code": "A0429", "description": "Ground ambulance, out of network"}],  # the law doesn't cover ground ambulances
    [{"cpt_code": "00840", "description": "Anesthesia"}],                      # nothing says out of network
    [{"cpt_code": "99213", "description": "Office visit, out of network"}],   # an office visit you chose
    [{"cpt_code": "99285", "adjustment_codes": ["CO-45", "PR-1"]}],             # in network: a discount and a deductible
])
def test_care_the_law_does_not_cover_is_not_flagged(lines):
    assert check_no_surprises_act({"line_items": lines}) is None


def test_the_surprise_bill_letter_cites_the_rule_and_the_help_desk():
    facts = {"kinds": ["ancillary"], "services": ["anesthesia"]}
    text = dispute_workflow._surprise_bill_paragraph(facts)
    assert "out-of-network anesthesia that I received at an in-network facility" in text
    assert "45 CFR 149.120 and 149.420" in text and config.NSA_HELP_DESK_PHONE in text


def test_a_locked_bill_shows_where_to_complain(monkeypatch):
    surprise = {**SAMPLE_BILL, "line_items": [{**SAMPLE_BILL["line_items"][0], "description": "ER visit level 5, out of network"},
                                              *SAMPLE_BILL["line_items"][1:]]}
    monkeypatch.setattr(scan_pipeline.scanner, "process_bill_with_verification", lambda *a: dict(surprise))
    _, headers = new_device()
    view = scan(headers)
    assert view["locked"] is True
    assert view["surprise_bill"]["kinds"] == ["emergency"]
    assert view["surprise_bill"]["help_desk_phone"] == "1-800-985-3059"
    assert view["surprise_bill"]["help_desk_url"].startswith("https://www.cms.gov/nosurprises")


def test_an_ordinary_bill_has_no_surprise_bill_help():
    _, headers = new_device()
    assert scan(headers)["surprise_bill"] is None


# ── 3. A financial assistance application ─────────────────────────────────────────────────────────────────────────

def application(bill_id, headers, percent=150, size=3):
    response = client.post(f"/api/m/bills/{bill_id}/assistance-application",
                           json={"fpl_percentage": percent, "household_size": size}, headers=headers)
    assert response.status_code == 200, response.text
    return response.json()["data"]


def test_the_application_is_ready_for_paper_and_holds_no_income():
    _, headers = new_device()
    bill_id = scan(headers)["bill_id"]
    made = application(bill_id, headers)
    letter = made["letter"]
    assert "Please accept this letter as my application for financial assistance" in letter
    assert "3 people" in letter and "150%" in letter
    assert "$" not in letter.split("Balance:")[1].split("\n")[0].replace("$4,215.00", "")  # only the balance is in dollars
    filled = mail_letter.prepare_text(letter, SENDER, HOSPITAL)
    assert mail_letter.blanks_left(filled) == []
    assert made["documents_needed"] and made["deadline_note"]


def test_a_nonprofit_hospital_gets_the_federal_deadline_and_collection_hold():
    with get_db() as db:
        db.execute("INSERT OR IGNORE INTO hospitals (facility_id, name, city, state, zip, slug, state_slug, city_slug, is_nonprofit) "
                   "VALUES ('999002', ?, 'Hollywood', 'FL', '33021', 'mr', 'florida', 'hollywood', 1)", (SAMPLE_BILL["provider_name"],))
        db.execute("INSERT OR IGNORE INTO hospital_directory (facility_id, name) VALUES ('999002', ?)", (SAMPLE_BILL["provider_name"],))
        db.execute("INSERT OR REPLACE INTO hospital_billing_contacts (facility_id, billing_phone, financial_assistance_url, source_url, fetched_at) "
                   "VALUES ('999002', '954-555-0100', 'https://example.org/financial-assistance', 'https://example.org', '2026-12-01')")
    _, headers = new_device()
    made = application(scan(headers)["bill_id"], headers)
    assert made["nonprofit"] is True
    assert "240 days" in made["deadline_note"]
    assert "federal rules for nonprofit hospitals require this" in made["letter"]
    assert made["policy_url"] == "https://example.org/financial-assistance" and made["phone"] == "954-555-0100"


def test_the_application_needs_a_valid_household_and_the_device_s_own_bill():
    _, headers = new_device()
    bill_id = scan(headers)["bill_id"]
    bad = client.post(f"/api/m/bills/{bill_id}/assistance-application", json={"fpl_percentage": "lots", "household_size": 2}, headers=headers)
    assert bad.status_code == 400
    _, stranger = new_device()
    other = client.post(f"/api/m/bills/{bill_id}/assistance-application", json={"fpl_percentage": 100, "household_size": 2}, headers=stranger)
    assert other.status_code in (403, 404)


def test_an_application_can_be_mailed_from_a_locked_bill(lob, stripe):
    _, headers = new_device()
    view = scan(headers)
    assert view["locked"] is True
    bill_id = view["bill_id"]
    options = client.get(f"/api/m/bills/{bill_id}/mail-options?kind=assistance", headers=headers).json()["data"]
    assert options["enabled"] is True and options["included"] is False
    text = application(bill_id, headers)["letter"]
    assert client.post("/api/m/mail/check-address", json={"address": SENDER, "agreed_to_share": True, "kind": "assistance"},
                       headers=headers).status_code == 200
    preview = client.post(f"/api/m/bills/{bill_id}/mail-preview", json={"letter_text": text, "sender": SENDER, "recipient": HOSPITAL,
                                                                         "kind": "assistance"}, headers=headers).json()["data"]
    assert preview["blanks"] == []
    order = {"kind": "assistance", "letter_text": preview["letter_text"], "sender": SENDER, "recipient": HOSPITAL,
             "consent_version": config.MAIL_CONSENT_VERSION}
    response = client.post(f"/api/m/bills/{bill_id}/mail-orders", json=order, headers=headers)
    assert response.status_code == 200, response.text
    assert response.json()["data"]["checkout_url"]
    with get_db() as db:
        assert db.execute("SELECT kind FROM mail_orders WHERE bill_id = ?", (bill_id,)).fetchone()["kind"] == "assistance"


def test_a_locked_bill_still_cannot_mail_a_dispute_or_use_included_mailing(lob, stripe):
    _, headers = new_device()
    bill_id = scan(headers)["bill_id"]
    assert client.get(f"/api/m/bills/{bill_id}/mail-options", headers=headers).status_code == 402
    text = application(bill_id, headers)["letter"]
    prepared = mail_letter.prepare_text(text, SENDER, HOSPITAL)
    base = {"letter_text": prepared, "sender": SENDER, "recipient": HOSPITAL, "consent_version": config.MAIL_CONSENT_VERSION}
    assert client.post(f"/api/m/bills/{bill_id}/mail-orders", json={**base, "kind": "dispute"}, headers=headers).status_code == 402
    included = client.post(f"/api/m/bills/{bill_id}/mail-orders", json={**base, "kind": "assistance", "pay_with": "included"}, headers=headers)
    assert included.status_code == 402


def test_address_checks_for_an_application_need_a_scanned_bill(lob):
    _, headers = new_device()
    body = {"address": SENDER, "agreed_to_share": True, "kind": "assistance"}
    assert client.post("/api/m/mail/check-address", json=body, headers=headers).status_code == 403
