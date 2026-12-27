"""Hospital facts: what the build drops, how a page finds its hospital, and what the page says."""

import importlib.util
import os
from datetime import date

import pytest
from fastapi.testclient import TestClient

import hospital_facts
from db import get_db
from hospital_seo import get_state_hospitals, upsert_hospital_row
from main import app
from tests.test_published_data import page_of

client = TestClient(app, follow_redirects=False)
spec = importlib.util.spec_from_file_location("build_hospital_facts", os.path.join(os.path.dirname(__file__), "..", "scripts", "build_hospital_facts.py"))
build = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build)

TAMPA, CARROLLWOOD_NPI, CARROLLWOOD, UNKNOWN_NPI = "100173", "1427068345", "100069", "1999999999"


def report(costs=100e6, charges=500e6, ratio="0.2", revenue=130e6, charity=4e6, beds=200):
    return {"Total Costs": str(costs), "Combined Outpatient + Inpatient Total Charges": str(charges), "Cost To Charge Ratio": ratio,
            "Net Patient Revenue": str(revenue), "Cost of Charity Care": str(charity), "Cost of Uncompensated Care": "6000000", "Number of Beds": str(beds)}


def facts(new, old=None):
    reports = [(date(2024, 12, 31), date(2024, 1, 1), new)]
    return build.report_facts(reports + ([(date(2023, 12, 31), date(2023, 1, 1), old)] if old else []))


def test_a_steady_report_keeps_every_figure():
    found = facts(report(), report())
    assert found["charges_to_cost"] == 5.0 and found["charity_cost"] == 4_000_000 and found["charity_pct"] == 3.1 and found["beds"] == 200


@pytest.mark.parametrize("new, old", [
    (report(charges=3000e6, ratio=""), report(charges=3000e6, ratio="")),  # 30 times: over the limit
    (report(charges=50e6, ratio=""), report(charges=50e6, ratio="")),      # charges below costs
    (report(ratio="0.5"), report()),                                       # disagrees with the hospital's own stated ratio
    (report(), report(charges=200e6)),                                     # 2.5 times last year's
    (report(), None),                                                      # nothing to check it against
])
def test_a_doubtful_ratio_is_left_out(new, old):
    assert "charges_to_cost" not in facts(new, old)


def test_doubtful_charity_care_is_left_out():
    assert "charity_cost" not in facts(report(charity=60e6), report(charity=60e6))
    assert "charity_cost" not in facts(report(charity=4e6), report(charity=1e6))


def test_a_figure_a_newer_filing_changed_is_left_out():
    found = facts(report(), report())
    build.drop_outdated(found, {"charges_to_cost": 5.01, "charity_cost": 2_000_000, "net_patient_revenue": 130e6, "uncompensated_cost": 6e6, "beds": 200})
    assert found["charges_to_cost"] == 5.0 and "charity_cost" not in found and "charity_pct" not in found


def test_names_are_plain_and_cut_off_ones_are_dropped():
    assert build.stay_name("871", "SEPTICEMIA OR SEVERE SEPSIS WITHOUT MV >96 HOURS WITH MCC") == "Sepsis, with major complications"
    assert build.stay_name("456", "SPINAL FUSION EXCEPT CERVICAL WITH SPINAL CURVATURE, MALIGNANCY, INFECTION OR EXTENSIVE ") is None
    assert build.outpatient_name("Level 5 Musculoskeletal Procedures") == "Bone, joint or muscle procedure, level 5"


@pytest.fixture
def loaded():
    for facility_id, name in ((TAMPA, "AdventHealth Tampa"), (CARROLLWOOD_NPI, "Florida Hospital Carrollwood"), (UNKNOWN_NPI, "Unmatched Hospital")):
        upsert_hospital_row({"facility_id": facility_id, "name": name, "city": "Tampa", "state": "FL", "zip": "33613", "cms_star_rating": 1})
    with get_db() as db:
        db.execute("DELETE FROM data_refresh_log WHERE source = ?", (hospital_facts.SOURCE,))
    with get_db() as db:
        db.execute("DELETE FROM hospital_directory WHERE facility_id = ?", (CARROLLWOOD_NPI,))  # must not stop the load
    assert hospital_facts.load_hospital_facts_once() > 6000
    assert hospital_facts.load_hospital_facts_once() is None  # once per version
    yield
    with get_db() as db:
        for table in hospital_facts.TABLES:
            db.execute(f"DELETE FROM {table}")
        for table in ("hospital_financials", "hospital_content", "hospitals", "facilities", "hospital_directory"):
            db.execute(f"DELETE FROM {table} WHERE facility_id IN (?, ?, ?)", (TAMPA, CARROLLWOOD_NPI, UNKNOWN_NPI))


def test_a_hospital_is_found_by_number_only(loaded):
    assert hospital_facts.for_hospital(TAMPA)["ccn"] == TAMPA
    assert hospital_facts.for_hospital(CARROLLWOOD_NPI)["ccn"] == CARROLLWOOD
    assert hospital_facts.for_hospital(UNKNOWN_NPI) is None


def test_the_page_shows_sourced_facts(loaded):
    html = client.get(f"/hospitals/{page_of(TAMPA)}/").text
    for words in ("List charges were 8.3 times its costs", "year ending December 31, 2024", "$122,723 charged, $15,659 paid",
                  "$32.3 million in free and discounted care", hospital_facts.SOURCES["costs"].replace("&", "&amp;"), "corrections@billkarma.app"):
        assert words in html
    assert "What its Medicare records show" not in client.get(f"/hospitals/{page_of(UNKNOWN_NPI)}/").text


def test_lists_get_the_new_ratio_and_stars(loaded):
    rows = {r["facility_id"]: r for r in get_state_hospitals("fl", per_page=100)[0]}
    assert rows[TAMPA]["charges_to_cost"] == 8.35 and rows[TAMPA]["cms_star_rating"] == 3
    assert rows[UNKNOWN_NPI]["charges_to_cost"] is None and rows[UNKNOWN_NPI]["cms_star_rating"] == 1  # untouched
    assert "Charges vs. costs" in client.get("/hospitals/fl/").text
