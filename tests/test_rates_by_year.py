"""A charge is compared with Medicare's rates for its own year. 2027 rates load beside 2026's and never reach a 2026 or undated charge."""

import csv
import zipfile

import pytest

import cms_loader
import hospital_bootstrap
from data_freshness import get_data_freshness_warnings
from db import get_db
from hospital_etl import get_latest_opps_rate
from rule_sources import basis_for
from validators.pricing import check_pricing, get_medicare_rate, get_opps_rate, medicare_total
from validators.quantity import mue_limit
from validators.unbundling import _check_ncci_modifier

# Real CMS amounts: (code, 2026 doctor, 2026 hospital, 2027 doctor, 2027 hospital). RVU26A/RVU27A and Addendum B.
ER_VISIT = ("99285", 171.35, 608.43, 173.35, 662.95)


@pytest.fixture
def both_years():
    tables = ("medicare_rates", "hospital_opps_rates", "mue_limits", "ncci_edits")
    with get_db() as db:
        saved = {table: [tuple(row) for row in db.execute(f"SELECT * FROM {table}")] for table in tables}
        for table in tables:
            db.execute(f"DELETE FROM {table}")
        code, doctor_26, hospital_26, doctor_27, hospital_27 = ER_VISIT
        doctor = "INSERT INTO medicare_rates (cpt_code, locality, facility_rate, non_facility_rate, effective_year) VALUES (?, '0000000', ?, ?, ?)"
        hospital = "INSERT INTO hospital_opps_rates (cpt_code, national_payment_rate, effective_year) VALUES (?, ?, ?)"
        db.executemany(doctor, [(code, doctor_26, doctor_26, 2026), (code, doctor_27, doctor_27, 2027),
                                ("80053", 10.56, 10.56, 2026),      # a lab test: no 2027 lab fees are out yet
                                ("70000", 50.0, 90.0, 2026), ("70000", 51.0, 95.0, 2027),  # hospital payment dropped in 2027
                                ("90001", 20.0, 20.0, 2027)])       # new in 2027
        db.executemany(hospital, [(code, hospital_26, 2026), (code, hospital_27, 2027), ("70000", 400.0, 2026)])
    yield
    with get_db() as db:
        for table, rows in saved.items():
            db.execute(f"DELETE FROM {table}")
            if rows:
                db.executemany(f"INSERT INTO {table} VALUES ({','.join('?' * len(rows[0]))})", rows)


@pytest.mark.parametrize("day", [None, "", "not-a-date", "2025-03-01", "2026-01-01", "2026-12-31", "12/31/2026"])
def test_2026_older_and_undated_charges_keep_2026_rates(both_years, day):
    rates = medicare_total("99285", date_of_service=day)
    assert (rates["doctor"], rates["hospital"], rates["year"]) == (171.35, 608.43, 2026)


@pytest.mark.parametrize("day", ["2027-01-01", "01/15/2027"])
def test_a_2027_charge_gets_2027_rates(both_years, day):
    rates = medicare_total("99285", date_of_service=day)
    assert (rates["doctor"], rates["hospital"], rates["year"]) == (173.35, 662.95, 2027)


def test_a_finding_names_the_year_of_its_rate(both_years):
    for day, year in (("2026-12-31", 2026), ("2027-01-02", 2027)):
        found = check_pricing({"cpt_code": "99285", "charged_amount": 9000.0, "date_of_service": day}, "0000000")
        assert found["rate_year"] == year and basis_for("RULE_MARKUP_VS_MEDICARE", found)["source_year"] == year


def test_a_2027_lab_test_uses_the_2026_fee_and_says_so(both_years):
    assert medicare_total("80053", date_of_service="2027-01-05") == {"doctor": 10.56, "hospital": 0, "total": 10.56, "year": 2026}


def test_years_are_never_mixed_in_one_total(both_years):
    assert medicare_total("70000", date_of_service="2027-02-01") == {"doctor": 95.0, "hospital": 0, "total": 95.0, "year": 2027}
    assert medicare_total("70000", date_of_service="2026-02-01")["total"] == 450.0
    assert get_opps_rate("70000", "2027-02-01") is None


def test_a_code_new_in_2027_has_no_rate_for_a_2026_charge(both_years):
    assert get_medicare_rate("90001", date_of_service="2026-12-31") is None and get_medicare_rate("90001") is None
    assert get_medicare_rate("90001", date_of_service="2027-01-01") == 20.0


def test_hospital_price_comparisons_stay_on_2026(both_years):
    assert get_latest_opps_rate("99285") == 608.43


def test_loading_2027_adds_no_wrong_year_warning(both_years):
    assert not [w for day in ("2026-06-15", "2027-01-05") for w in get_data_freshness_warnings(day) if "rates" in w]
    assert any("2025" in w and "2026 rates" in w for w in get_data_freshness_warnings("2025-06-15"))


def test_the_daily_limit_is_the_one_in_effect_that_day(both_years):
    with get_db() as db:
        db.executemany("INSERT INTO mue_limits VALUES ('Q9998', ?, ?, ?, ?)",
                       [(4, "practitioner", "2026 Q4", "2026-10-01"), (2, "practitioner", "2027 Q1", "2027-01-01"), (3, "outpatient", "2027 Q1", "2027-01-01")])
    assert mue_limit("Q9998", "2026-12-31") == (4, "2026 Q4")
    assert mue_limit("Q9998", "2027-01-01") == (3, "2027 Q1")
    assert mue_limit("Q9998", "2026-03-01") == (4, "2026 Q4")  # before our first quarter: the closest one


def test_a_coding_rule_is_judged_on_the_day_of_service(both_years):
    with get_db() as db:
        db.executemany("INSERT INTO ncci_edits VALUES ('11111', '22222', ?, ?, ?)", [("2020-01-01", "2026-12-31", "1"), ("2027-01-01", None, "0")])
    assert _check_ncci_modifier("11111", "22222", "2026-11-01") == "1"
    assert _check_ncci_modifier("22222", "11111", "2027-01-02") == "0"


def _fake_2027_files(raw, codes):
    raw.mkdir(parents=True)
    header = "HCPCS,MOD,DESCRIPTION,CODE,PAYMENT,RVU,PE RVU,INDICATOR,PE RVU,INDICATOR,RVU,TOTAL,TOTAL,IND,DAYS,OP,OP,OP,PROC,SURG,SURG,SURG,SURG,BASE,PROCEDURES,FLAG,INDICATOR,FACTOR,AMOUNT,AMOUNT,AMOUNT,FACTOR"
    fees = "\n".join(f"{code},,Visit,A,,0,0,,0,,0,5.19,5.19,0,XXX,0,0,0,0,0,0,0,0,,09,0,99,33.4002,0,0,0,33.5691" for code in codes)
    with zipfile.ZipFile(raw / "rvu27a.zip", "w") as zf:
        zf.writestr("PPRRVU2027_Jan.csv", f"{header}\n{fees}\n")
        zf.writestr("GPCI2027.csv", "not read")
    rows = "\n".join(f'{code},Visit,,J2,5025,6.6315,"$1,662.95",.,$132.59' for code in codes)
    with zipfile.ZipFile(raw / "opps_addenda_2027.zip", "w") as zf:
        zf.writestr("508/2027 FR Addendum A.csv", "not read")
        zf.writestr("508/2027 FR Addendum B.csv", f"HCPCS Code,Short Descriptor, CI, SI, APC ,Relative Weight,Payment Rate,National\n{rows}\n")


def test_the_2027_files_load_once_beside_2026(both_years, tmp_path, monkeypatch):
    _fake_2027_files(tmp_path / "raw", [f"{n:05d}" for n in range(10000, 15001)])
    monkeypatch.setattr(cms_loader, "urlretrieve", lambda *a: (_ for _ in ()).throw(AssertionError("no download")))
    original = cms_loader.refresh_rates_2027
    monkeypatch.setattr(cms_loader, "refresh_rates_2027", lambda: original(str(tmp_path / "raw"), str(tmp_path / "out")))
    assert hospital_bootstrap.ensure_2027_medicare_rates() is True
    assert hospital_bootstrap.ensure_2027_medicare_rates() is False
    with open(tmp_path / "out" / "opps_rates_2027.csv") as handle:
        assert next(csv.DictReader(handle))["APC"] == "5025"
    assert medicare_total("12345", date_of_service="2027-01-01") == {"doctor": 173.35, "hospital": 1662.95, "total": 1836.3, "year": 2027}
    assert medicare_total("99285")["total"] == 171.35 + 608.43
    with get_db() as db:
        db.execute("DELETE FROM data_refresh_log WHERE source = ?", (cms_loader.RATES_2027_VERSION,))


def test_a_short_2027_file_is_refused_and_changes_nothing(both_years, tmp_path):
    _fake_2027_files(tmp_path / "raw", ["99285"])
    with pytest.raises(ValueError, match="too few"):
        cms_loader.refresh_rates_2027(str(tmp_path / "raw"), str(tmp_path / "out"))
    assert medicare_total("99285", date_of_service="2027-01-01")["hospital"] == 662.95
