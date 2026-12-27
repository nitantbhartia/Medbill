"""Doctor rates by locality and ambulance rates by pickup ZIP. Expected amounts are CMS's own published ones: PFREV26A and PFREV27A
for doctors, the 2026 and 2027 ambulance fee schedule files for ambulances."""

import pytest

import analyzer
import config
import hospital_bootstrap
import local_rates
import mcp_server
import pasted_bill
import tools_engine
from charge_summary import group_findings_by_charge
from db import get_db
from validators import ambulance
from validators.duplicates import find_duplicates
from validators.geo import extract_zip, get_medicare_locality, service_zip
from validators.pricing import check_pricing, get_medicare_rate, get_office_rate, is_local_rate, medicare_total

# code, national 2026, national 2027: what cms_loader loads from RVU26A and RVU27A.
DOCTOR = [("99285", 171.35, 173.35), ("70450", 106.55, 108.22), ("71046", 33.07, 33.07)]


@pytest.fixture
def local():
    with get_db() as db:
        db.execute("DELETE FROM medicare_rates")
        db.execute("DELETE FROM hospital_opps_rates")
        for code, first, second in DOCTOR:
            db.executemany("INSERT INTO medicare_rates (cpt_code, locality, facility_rate, non_facility_rate, effective_year) VALUES (?, '0000000', ?, ?, ?)",
                           [(code, first, first, 2026), (code, second, second, 2027)])
        db.execute("INSERT INTO medicare_rates (cpt_code, locality, facility_rate, non_facility_rate, effective_year) VALUES ('80053', '0000000', 10.56, 10.56, 2026)")
        db.execute("INSERT INTO hospital_opps_rates (cpt_code, national_payment_rate, effective_year) VALUES ('99285', 608.43, 2026)")
    assert hospital_bootstrap.ensure_local_medicare_rates() is True


@pytest.mark.parametrize("zip_code, code, in_2026, in_2027", [
    ("94110", "99285", 183.72, 186.15),   # San Francisco
    ("10001", "99285", 192.81, 194.17),   # Manhattan
    ("10001", "71046", 38.02, 37.87),
    ("99501", "99285", 232.36, 233.11),   # Alaska: the highest
    ("39201", "99285", 164.14, 165.48),   # Mississippi: among the lowest
    ("39201", "70450", 95.35, 97.35),
    ("00901", "99285", 171.34, 173.48),   # Puerto Rico
])
def test_doctor_rates_match_what_cms_publishes(local, zip_code, code, in_2026, in_2027):
    locality = get_medicare_locality(zip_code)
    assert get_medicare_rate(code, locality, "2026-05-01") == in_2026
    assert get_medicare_rate(code, locality, "2027-02-01") == in_2027


@pytest.mark.parametrize("zip_code, code, day, expected", [
    ("94110", "A0427", "2026-05-01", 709.75), ("94110", "A0427", "2027-05-01", 723.93),   # city
    ("38601", "A0429", "2026-05-01", 423.32), ("38601", "A0429", "2027-05-01", 436.60),   # country
    ("59718", "A0429", "2026-05-01", 574.93), ("59718", "A0427", "2027-05-01", 699.81),   # among the emptiest quarter
    ("94110", "A0425", "2026-05-01", 9.33), ("38601", "A0425", "2027-05-01", 9.66), ("94110", "A0431", None, 5410.10),
])
def test_ambulance_rates_match_what_cms_publishes(local, zip_code, code, day, expected):
    assert ambulance.fee(code, zip_code, day)["rate"] == expected


def test_rural_miles_cost_more_for_the_first_17(local):
    assert ambulance.miles_fee(ambulance.fee("A0425", "38601", "2026-05-01"), 20) == pytest.approx(17 * 14.13 + 3 * 9.42)
    assert ambulance.miles_fee(ambulance.fee("A0425", "94110", "2026-05-01"), 20) == pytest.approx(20 * 9.33)


def test_without_the_files_everything_stays_national(monkeypatch, tmp_path):
    monkeypatch.setattr(config, "PUBLISHED_DATA_DIR", str(tmp_path))
    assert hospital_bootstrap.ensure_local_medicare_rates() is False
    assert get_medicare_locality("94110") == "0000000"
    assert get_medicare_rate("99285", get_medicare_locality("94110")) == 227.00
    assert ambulance.fee("A0427", "94110") is None
    assert ambulance.check_ambulance([{"cpt_code": "A0427", "charged_amount": 9000.0}], "94110") == []


def test_a_rate_from_another_release_is_not_mixed_in(local):
    with get_db() as db:  # as after loading CMS's April file without rebuilding ours
        db.execute("UPDATE medicare_rates SET facility_rate = 169.10 WHERE cpt_code = '99285' AND effective_year = 2026")
    assert get_medicare_rate("99285", get_medicare_locality("94110"), "2026-05-01") == 169.10


def test_only_a_local_rate_is_called_local(local):
    here = get_medicare_locality("94110")
    line = {"cpt_code": "71046", "description": "Chest X-ray", "charged_amount": 850.0, "date_of_service": "2026-05-01"}
    assert "for this in your area (ZIP 94110)" in check_pricing(line, here, zip_code="94110")["message"]
    national = check_pricing(line, "0000000", zip_code="94110")
    assert "your area" not in national["message"] and "(national rate)" in national["message"] and national["rate_zip"] is None
    lab = {**line, "cpt_code": "80053", "description": "Blood test"}
    assert not is_local_rate("80053", here) and "your area" not in check_pricing(lab, here, zip_code="94110")["message"]
    both = check_pricing({**line, "cpt_code": "99285", "charged_amount": 9000.0}, here, zip_code="94110")["message"]
    assert "$183.72 to the doctor in your area (ZIP 94110), and $608.43 to the hospital at the national rate" in both


def test_a_higher_local_rate_can_end_a_finding_and_thresholds_still_hold(local):
    line = {"cpt_code": "71046", "description": "Chest X-ray", "charged_amount": 110.0, "date_of_service": "2026-05-01"}
    assert check_pricing(line, "0000000")                              # 3.3 times the national $33.07
    assert check_pricing(line, get_medicare_locality("10001")) is None  # 2.9 times Manhattan's $38.02
    assert medicare_total("71046", get_medicare_locality("10001"), "2026-05-01")["total"] == 38.02
    assert get_office_rate("71046", get_medicare_locality("10001"), "2026-05-01") == 38.02


def test_the_zip_code_where_care_was_given(local):
    assert extract_zip("12345 Main St, San Francisco, CA 94110-1234") == "94110"
    assert service_zip("94110", "3501 Johnson St, Hollywood, FL 33021", hospital_zip="94115") == "94115"
    assert service_zip("94110", "PO Box 9001, Los Angeles, CA 90048") == "94110"
    assert service_zip("94110", "1 Main St, Los Angeles, CA 90048") == "90048"
    assert service_zip("94110", "3501 Johnson St, Hollywood, FL 33021") is None  # another state: we can't tell which
    assert service_zip("00000", None) is None and get_medicare_locality("00000") == "0000000"
    assert get_medicare_locality("01434") == "0000000"  # CMS splits it between two localities


def _bill(lines, zip_code="94110", **extra):
    return analyzer.analyze_bill({"provider_name": "City Ambulance", "line_items": lines, **extra}, zip_code)


def _line(code, amount, description="", quantity=1, **extra):
    return {"cpt_code": code, "charged_amount": amount, "description": description or ambulance.NAMES[code], "quantity": quantity, "date_of_service": "2026-05-01", **extra}


def test_ambulance_bill_is_compared_and_only_worth_asking_about(local):
    result = _bill([_line("A0427", 2900.0), _line("A0425", 480.0, quantity=12)], total_charged=3380.0)
    ride, miles = [f for f in result["findings"] if f["type"] == "ambulance_price"]
    assert (ride["medicare_rate"], ride["markup_multiple"]) == (709.75, 4.1)
    assert miles["medicare_rate"] == round(13 * 9.33, 2)  # 12 may have been 12.9
    assert len(result["findings"]) == 2 and result["total_potential_savings"] == 0
    for finding in (ride, miles):
        assert finding["message"].startswith("Worth asking about") and finding["severity"] == "low"
        assert "No Surprises Act doesn't cover ground" in finding["message"] and "owe" not in finding["message"]
    summary = group_findings_by_charge([{**f, "id": n, "finding_type": f["type"], "parsed_details": f} for n, f in enumerate(result["findings"])])
    assert summary["headline_amount"] == 0 and summary["strong_count"] == 0
    assert summary["charges"][0]["reasons"][0]["basis"]["source_name"] == "CMS Medicare Ambulance Fee Schedule"


def test_ambulance_prices_that_are_not_questioned(local):
    assert _bill([_line("A0427", 2000.0), _line("A0425", 300.0, quantity=12)])["findings"] == []   # under 3 times
    assert _bill([_line("A0427", 700.0), _line("A0425", 400.0)])["findings"] == []                 # miles not readable
    assert _bill([_line("A0427", 2900.0)], zip_code="00000")["findings"] == []                      # pickup unknown
    assert _bill([_line("A0427", 700.0), _line("A0425", 400.0, "Mileage 12.5 miles")])["findings"][0]["medicare_rate"] == round(12.5 * 9.33, 2)


def test_miles_without_a_ride_and_rides_without_miles(local):
    alone = _bill([_line("A0425", 100.0, quantity=12)])["findings"]
    assert [f["type"] for f in alone] == ["ambulance_question"] and "no charge for the ride" in alone[0]["message"]
    assert _bill([_line("A0425", 100.0, quantity=12), {"description": "ALS base rate", "charged_amount": 900.0}])["findings"] == []
    extra = _bill([_line("A0429", 600.0), _line("A0427", 700.0), _line("A0425", 100.0, quantity=12)])["findings"]
    assert [f["type"] for f in extra] == ["ambulance_question"] and "2 ambulance ride charges but 1 mileage charge" in extra[0]["message"]
    assert _bill([_line("A0429", 600.0), _line("A0427", 700.0)])["findings"] == []  # this company doesn't bill miles


def test_a_round_trip_is_not_called_a_double_charge(local):
    ride = _line("A0428", 600.0)
    back = find_duplicates(ride, [ride, dict(ride)])
    assert (back["severity"], back["potential_savings"]) == ("low", 0) and "A trip back" in back["message"]
    there, home = {**ride, "modifiers": ["RH"]}, {**ride, "modifiers": ["HR"]}
    assert find_duplicates(there, [there, home]) is None
    assert find_duplicates(there, [there, dict(there)])["severity"] == "high"  # the same trip twice


def test_lookup_tools_answer_for_ambulances_and_say_what_is_local(local):
    assert tools_engine.run_tool("medicare-rate-lookup", {"cpt_code": "A0425", "zip_code": "38601"})["summary"].endswith("$14.13 a mile for the first 17 miles, then $9.42.")
    assert "Add that ZIP code" in tools_engine.run_tool("cpt-code-lookup", {"cpt_code": "a0427"})["summary"]
    assert "in ZIP 94110 is $183.72" in tools_engine.run_tool("medicare-rate-lookup", {"cpt_code": "99285", "zip_code": "94110"})["summary"]
    assert "national rate" in tools_engine.run_tool("medicare-rate-lookup", {"cpt_code": "99285"})["summary"]
    ride = mcp_server.check_hospital_charge("A0427", 2900.0, "94110")
    assert ride["times_medicare"] == 4.1 and "$709.75" in ride["medicare_pays"] and "summary" not in ride
    assert "times_medicare" not in mcp_server.check_hospital_charge("A0425", 480.0, "94110")
    er = mcp_server.check_hospital_charge("99285", None, "94110")
    assert (er["medicare_physician_rate_is"], er["medicare_hospital_rate_is"]) == ("local to ZIP 94110", "national")


def test_error_checker_does_not_call_an_ambulance_question_an_overcharge(local):
    found = tools_engine.run_tool("medical-bill-error-checker", {"line_items_json": [_line("A0427", 2900.0)], "zip_code": "94110"})
    assert found["summary"] == "Found 1 thing(s) worth asking about."


def test_pasted_ambulance_bill(local):
    lines = pasted_bill.read("05/01/2026 A0427 $2,900.00\n05/01/2026 A0425 Mileage 12.5 miles $480.00")["line_items"]
    assert [line["cpt_code"] for line in lines] == ["A0427", "A0425"]
    assert [f["medicare_rate"] for f in _bill(lines)["findings"]] == [709.75, round(12.5 * 9.33, 2)]
