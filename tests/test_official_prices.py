"""Drugs, medical equipment and surgery centers against CMS's own price lists. A line is compared only when the bill makes the
units (drugs) or the new/used/rented terms (equipment) clear. Every price here is copied from the CMS files."""

import json
import shutil
import zipfile
from datetime import date

import pytest

import mcp_server
import official_price_loader as loader
import pasted_bill
from analyzer import analyze_bill
from charge_summary import group_findings_by_charge
from db import get_db
from tools_engine import run_tool
from validators.drug_prices import agreed_units, drug_limit, stated_dose, unit_size
from validators.equipment_prices import equipment_fees, matching_fee
from validators.official_prices import lookup
from validators.surgery_center import is_surgery_center, surgery_center_rate

Q4, Q1 = ("2026-10-01", "2026-12-31"), ("2027-01-01", "2027-03-31")
DRUGS = [("J2405", *Q4, "Ondansetron hcl injection", "1 MG", 0.084), ("J2405", *Q1, "Ondansetron hcl injection", "1 MG", 0.071),
         ("J1885", *Q4, "Ketorolac tromethamine inj", "15 MG", 0.569), ("J1745", *Q1, "Infliximab not biosimil 10mg", "10 MG", 29.327),
         ("J1790", *Q4, "Droperidol injection", "up to 5 MG", 4.0)]
EQUIPMENT = [  # Texas and Dallas, 2026 then 2027
    ("E0114", "NU", "", 2026, "Crutch underarm pair no wood", {"TX": {"NR": 58.68}}, {}),
    ("E0114", "RR", "", 2026, "Crutch underarm pair no wood", {"TX": {"NR": 10.38}}, {}),
    ("E0114", "NU", "", 2027, "Crutch underarm pair no wood", {"TX": {"NR": 60.15}}, {}),
    ("E0601", "RR", "", 2027, "Cont airway pressure device", {"TX": {"NR": 52.67, "R": 90.21}}, {"Dallas, TX": 55.77}),
    ("L1833", "", "", 2026, "Ko adj jnt pos r sup pre ots", {"TX": {"NR": 455.16, "R": 627.47}}, {"Dallas, TX": 390.88}),
    ("L8699", "", "", 2026, "Prosthetic implant nos", {"TX": {"NR": 10.0}}, {}),
    ("A4217", "", "", 2026, "Sterile water/saline, 500 ml", {"TX": {"NR": 4.41}}, {}),
    ("E0935", "RR", "", 2026, "Cont pas motion exercise dev", {"TX": {"NR": 28.25}}, {}),
]


@pytest.fixture(autouse=True)
def price_lists(fresh_db):
    with get_db() as db:
        db.executemany("INSERT INTO drug_price_limits (code, starts_on, ends_on, description, dosage, payment_limit) VALUES (?, ?, ?, ?, ?, ?)", DRUGS)
        db.executemany("INSERT INTO equipment_fees (code, modifier, modifier2, year, description, state_fees, area_fees) VALUES (?, ?, ?, ?, ?, ?, ?)",
                       [(*row[:5], json.dumps(row[5]), json.dumps(row[6])) for row in EQUIPMENT])
        db.executemany("INSERT INTO equipment_zip_areas (zip, year, area) VALUES (?, ?, ?)",
                       [(z, y, area) for z, area in (("79831", "rural"), ("75201", "Dallas, TX")) for y in (2026, 2027)])
        db.executemany("INSERT INTO asc_medicare_rates (cpt_code, medicare_asc_rate, effective_year) VALUES (?, ?, ?)",
                       [("29881", 1644.87, 2026), ("29881", 1616.29, 2027)])
        db.executemany("INSERT INTO medicare_rates (cpt_code, locality, facility_rate, non_facility_rate, effective_year) VALUES ('29881', '0000000', 515.71, 515.71, ?)", [(2026,), (2027,)])
        db.execute("INSERT INTO hospital_opps_rates (cpt_code, national_payment_rate, effective_year) VALUES ('29881', 3342.87, 2026)")


def _line(code, description, amount, quantity=1, day="2026-11-03", modifiers=()):
    return {"cpt_code": code, "description": description, "charged_amount": amount, "quantity": quantity, "date_of_service": day,
            "modifiers": list(modifiers), "confidence": "high"}


def _findings(line, zip_code="75201", provider="Mercy General Hospital"):
    found = analyze_bill({"provider_name": provider, "line_items": [line]}, zip_code)["findings"]
    return [f for f in found if f["type"] in ("drug_price", "equipment_price", "price_markup", "price_info")]


# Drugs

def test_a_drug_is_compared_when_units_and_dose_agree():
    [found] = _findings(_line("J2405", "ONDANSETRON HCL 4 MG/2 ML VIAL", 148.0, 4))
    assert (found["type"], found["medicare_rate"], found["units"], found["unit_size"]) == ("drug_price", 0.34, 4, "1 MG")
    assert found["severity"] == "low" and found["potential_savings"] == 0
    assert "worth asking" in found["message"] and "October to December 2026" in found["message"]


def test_the_quarter_of_service_picks_the_limit():
    [found] = _findings(_line("J2405", "Ondansetron 4 mg", 148.0, 4, day="2027-02-01"))
    assert found["medicare_rate"] == 0.28 and found["rate_year"] == "January to March 2027"


@pytest.mark.parametrize("line", [
    _line("J2405", "ONDANSETRON 4 MG INJ", 148.0, 1),             # one vial, or a quantity the scan filled in
    _line("J2405", "ONDANSETRON INJ", 148.0, 4),                  # no dose to agree with
    _line("J1885", "KETOROLAC 30 MG/ML", 210.0, 2),               # a strength, not an amount
    _line("J1885", "KETOROLAC 30 MG INJ", 210.0, 3),              # 3 x 15 mg isn't 30 mg
    _line("J1885", "KETOROLAC 30 MG 2 VIALS", 210.0, 2),          # vials, not billing units
    _line("J2405", "KETOROLAC 4 MG", 210.0, 4),                   # the code is for another drug
    _line("J1790", "DROPERIDOL 10 MG", 210.0, 2),                 # "up to 5 MG" isn't one amount
    _line("J2405", "ONDANSETRON 4 MG", 148.0, 4, day="2025-05-05"),  # no list for that quarter
    _line("J2405", "ONDANSETRON 4 MG", 148.0, 4, day="2027-04-01"),
    _line("J2405", "ONDANSETRON 4 MG", 148.0, 4, day=None),
    _line("J2405", "ONDANSETRON 4 MG", 12.0, 4),                  # a few dollars isn't worth a call
])
def test_a_drug_line_with_any_doubt_says_nothing(line):
    assert _findings(line) == []


def test_a_line_that_could_mean_more_vials_is_judged_on_the_larger_amount():
    line = _line("J1745", "INFLIXIMAB 100 MG", 3000.0, 10, day="2027-01-12")  # 10 units, or ten 100 mg vials ($2,932.70)
    assert _findings(line) == []
    with get_db() as db:
        db.execute("INSERT INTO mue_limits VALUES ('J1745', 50, 'outpatient', '2027 Q1', '2027-01-01')")  # ten vials is over the daily limit
    assert _findings(line)[0]["medicare_rate"] == 293.27


@pytest.mark.parametrize("text,kind,amount", [
    ("CEFTRIAXONE 1 G", "mass", 1000), ("FENTANYL 100 MCG", "mass", 0.1), ("HEPARIN 5,000 UNITS", "units", 5000), ("SALINE 1000 ML", "volume", 1000),
    ("ONDANSETRON 4MG/2ML", "mass", 4), ("DRUG 5 MG 10 MG", "mass", None), ("DRUG 2 MG/HR", "mass", None), ("DRUG 5 MG X 2", "mass", None), ("DRUG", "mass", None)])
def test_reading_a_dose(text, kind, amount):
    assert stated_dose(text, kind) == amount


def test_unit_sizes_cms_prints():
    assert unit_size("0.1 ML") == ("volume", 0.1) and unit_size("1MG") == ("mass", 1) and unit_size("1 USP UNIT") == ("units", 1)
    assert all(unit_size(text) is None for text in ("up to 5 MG", "2.5 MG/0.5 MG", "1 VIAL", "", "300 MCG (1500 IU)"))


def test_a_dose_of_one_unit_agrees_with_any_quantity():
    assert agreed_units({"quantity": 8, "description": "ondansetron, per 1 mg"}, drug_limit("J2405", date(2026, 11, 1))) == (8, 8)


# Equipment

def test_equipment_uses_the_fee_where_the_patient_lives():
    fee = lambda code, zip_code, day, modifier="": matching_fee(_line(code, "x", 1, day=day, modifiers=[modifier] if modifier else []), zip_code)["fee"]
    assert fee("E0114", "78701", "2026-05-01", "NU") == 58.68 and fee("E0114", "78701", "2027-05-01", "NU") == 60.15
    assert (fee("L1833", "78701", "2026-05-01"), fee("L1833", "79831", "2026-05-01"), fee("L1833", "75201", "2026-05-01")) == (455.16, 627.47, 390.88)
    assert fee("E0601", "75201", "2027-01-20", "RR") == 55.77


def test_an_equipment_question_names_the_state_year_and_terms():
    [found] = _findings(_line("E0114", "Crutches", 480.0, modifiers=["NU"]))
    assert found["type"] == "equipment_price" and found["potential_savings"] == 0
    assert "2026 fee in Texas for one, bought new, is $58.68" in found["message"] and "worth asking" in found["message"]


@pytest.mark.parametrize("line,zip_code", [
    (_line("E0114", "Crutches", 480.0), "75201"),                                  # new or rented? The bill doesn't say
    (_line("E0601", "CPAP bought", 1900.0, day="2027-01-20", modifiers=["NU"]), "75201"),  # Medicare only rents these
    (_line("E0114", "Crutches", 480.0, modifiers=["NU", "RR"]), "75201"),
    (_line("L1833", "Knee brace", 1650.0, modifiers=["RR"]), "75201"),
    (_line("L1833", "Knee brace", 1650.0), ""),                                    # no ZIP code
    (_line("L1833", "Knee braces", 1650.0, modifiers=["LT", "RT"]), "75201"),      # two of them: 2.1x
    (_line("L8699", "Implant", 5000.0), "75201"), (_line("A4217", "Sterile water", 400.0), "75201"),
    (_line("E0935", "Knee motion machine", 900.0, modifiers=["RR"]), "75201"),     # a daily fee
])
def test_equipment_without_clear_terms_says_nothing(line, zip_code):
    assert _findings(line, zip_code) == []


# Surgery centers

@pytest.mark.parametrize("name,expected", [
    ("Summit Surgery Center", True), ("Lakeside Ambulatory Surgical Centre LLC", True), ("Summit Hospital Surgery Center", False),
    ("Northside Medical Center", False), ("UCHealth Surgery Center", False), ("Summit Orthopedics", False), ("", False), (None, False)])
def test_a_surgery_center_is_known_by_its_name(name, expected):
    assert is_surgery_center(name) is expected


def test_a_surgery_center_bill_gets_the_center_rate_and_a_hospital_bill_never_does():
    line = _line("29881", "Knee arthroscopy", 14500.0)
    [center] = _findings(dict(line), provider="Summit Surgery Center")
    assert center["medicare_rate"] == 2160.58 and center["rule_id"] == "RULE_SURGERY_CENTER_VS_MEDICARE" and "worth asking" in center["message"]
    for provider in ("Mercy General Hospital", "Mercy Hospital Surgery Center", None):
        [hospital] = _findings(dict(line), provider=provider)
        assert hospital["medicare_rate"] == 3858.58 and "surgery center" not in hospital["message"]


def test_an_er_visit_on_the_bill_means_it_is_not_a_surgery_center():
    bill = {"provider_name": "Summit Surgery Center", "line_items": [_line("29881", "Knee arthroscopy", 14500.0), _line("99283", "ER visit", 10.0)]}
    [found] = [f for f in analyze_bill(bill, "75201")["findings"] if f["type"] == "price_markup"]
    assert found["medicare_rate"] == 3858.58


def test_surgery_center_rates_follow_the_year_of_service():
    assert surgery_center_rate("29881", "2027-02-01") == {"rate": 1616.29, "year": 2027}
    assert [surgery_center_rate("29881", day)["rate"] for day in ("2026-02-01", "2025-02-01", None)] == [1644.87] * 3
    assert surgery_center_rate("99285") is None


# What people see

def test_price_questions_add_nothing_to_the_total_and_are_never_strong():
    found = _findings(_line("J2405", "ONDANSETRON 4 MG", 148.0, 4)) + _findings(_line("E0114", "Crutches", 480.0, modifiers=["NU"]))
    summary = group_findings_by_charge([{**f, "id": n, "finding_type": f["type"], "parsed_details": f} for n, f in enumerate(found)])
    assert summary["total_savings"] == 0 and summary["strong_count"] == 0
    bases = [charge["reasons"][0]["basis"] for charge in summary["charges"]]
    assert {b["source_name"] for b in bases} == {"CMS Medicare Part B drug payment limits", "CMS DMEPOS fee schedule"}
    assert {b["source_year"] for b in bases} == {"October to December 2026", 2026}


def test_with_no_lists_loaded_everything_works_as_before():
    with get_db() as db:
        for table in ("drug_price_limits", "equipment_fees", "equipment_zip_areas", "asc_medicare_rates"):
            db.execute(f"DELETE FROM {table}")
    assert _findings(_line("J2405", "ONDANSETRON 4 MG", 148.0, 4)) == [] and lookup("J2405") is None
    assert _findings(_line("29881", "Knee arthroscopy", 14500.0), provider="Summit Surgery Center")[0]["medicare_rate"] == 3858.58
    assert mcp_server.check_hospital_charge("J2405", 100.0)["found"] is False


def test_the_lookup_says_what_one_unit_is():
    assert "$0.084 for each 1 MG, October to December 2026" in lookup("J2405", date_of_service="2026-11-01")["summary"]
    for slug in ("cpt-code-lookup", "medicare-rate-lookup", "procedure-cost-estimator"):
        assert "$58.68 bought new (NU)" in run_tool(slug, {"cpt_code": "E0114", "zip_code": "78701"})["summary"]
    assert "add your ZIP code" in lookup("E0114")["summary"] and equipment_fees("E0114", "")[0]["fee"] is None


def test_the_assistant_tool_compares_only_with_printed_units():
    known = mcp_server.check_hospital_charge("J2405", 148.0, units=4, date="2026-11-03")
    assert known["medicare_total"] == 0.34 and known["times_medicare"] == 440.5 and known["one_unit_is"] == "1 MG"
    unknown = mcp_server.check_hospital_charge("J2405", 148.0, date="2026-11-03")
    assert "cannot_compare_yet" in unknown and "medicare_total" not in unknown and "times_medicare" not in unknown
    assert mcp_server.check_hospital_charge("E0114", 480.0, "78701", modifier="NU", date="2026-11-03")["medicare_total"] == 58.68
    assert "doesn't apply to a hospital's bill" in mcp_server.check_hospital_charge("29881", 14500.0)["at_a_surgery_center"]


def test_a_whole_bill_from_an_assistant_carries_the_official_prices():
    bill = mcp_server.check_hospital_bill([{"billing_code": "E0114", "amount": 480, "modifiers": ["NU"], "date": "2026-11-03"},
                                           {"billing_code": "J2405", "amount": 148, "date": "2026-11-03"}], "78701")
    crutches, drug = bill["drug_and_equipment_prices"]
    assert crutches["times_medicare"] == 8.2 and "cannot_compare_yet" in drug and bill["amount_in_question"] == 0


def test_pasted_lines_keep_equipment_modifiers():
    [line] = pasted_bill.read("11/03/2026 E0114-NU CRUTCHES $480.00")["line_items"]
    assert line["cpt_code"] == "E0114" and line["modifiers"] == ["NU"]


# Loading

def _drug_file(path, starts="January 1, 2027", rows=loader.MIN_DRUGS):
    lines = ["Payment Allowance Limits,,,,", f'"Effective {starts} through March 31, 2027",,,,', "HCPCS Code,Short Description,HCPCS Code Dosage,Payment Limit,Notes",
             "90371,Not a CMS code,1 ML,137.8,", "A9606,Radium,1 microCurie,N/A,", *[f'J{n:04d},"Drug, new",10  MG,"1,{n:03d}.5",' for n in range(rows)]]
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("section 508 version of January 2027 Medicare Part B Payment Limit File.csv", "\n".join(lines).encode("cp1252"))
        archive.writestr("section 508 version of January 2027 Drugs Not Payable Under Part B.csv", "x")


def test_a_drug_file_loads_once_and_leaves_out_cpt_codes(tmp_path, monkeypatch):
    _drug_file(tmp_path / "drugs.zip")
    monkeypatch.setattr(loader, "urlretrieve", lambda url, path: shutil.copy(tmp_path / "drugs.zip", path))
    assert loader._load_once(loader.load_drugs, "2027-01-01", "drugs.zip") is True
    assert loader._load_once(loader.load_drugs, "2027-01-01", "drugs.zip") is False
    assert (drug_limit("J0005", date(2027, 3, 31))["payment_limit"], drug_limit("J0005", date(2027, 3, 31))["dosage"]) == (1005.5, "10 MG")
    assert drug_limit("90371", date(2027, 2, 1)) is None and drug_limit("A9606", date(2027, 2, 1)) is None


@pytest.mark.parametrize("options", [{"rows": 5}, {"starts": "October 1, 2026"}])
def test_a_wrong_drug_file_is_refused_and_changes_nothing(tmp_path, monkeypatch, options):
    _drug_file(tmp_path / "drugs.zip", **options)
    monkeypatch.setattr(loader, "urlretrieve", lambda url, path: shutil.copy(tmp_path / "drugs.zip", path))
    assert loader._load_once(loader.load_drugs, "2027-01-01", "drugs.zip") is False
    assert drug_limit("J2405", date(2027, 2, 1))["payment_limit"] == 0.071
    with get_db() as db:
        assert db.execute("SELECT status FROM data_refresh_log WHERE source = 'cms_file:drugs.zip'").fetchone()["status"] == "error"


def test_equipment_and_surgery_center_files_load(tmp_path, monkeypatch):
    monkeypatch.setattr(loader, "MIN_EQUIPMENT", 1), monkeypatch.setattr(loader, "MIN_AREA_FEES", 1)
    monkeypatch.setattr(loader, "MIN_AREA_ZIPS", 1), monkeypatch.setattr(loader, "MIN_SURGERIES", 1)
    with zipfile.ZipFile(tmp_path / "dme.zip", "w") as archive:
        archive.writestr("DMEPOS27_JAN.csv", "Title,,\nHCPCS,Mod,Mod2,JURIS,CATG,Ceiling,Floor,TX (NR),TX (R),Description\nE0143,NU,,D,IN,0.00,0.00,61.80,106.44,Walker\n")
        archive.writestr("Former CBA Fee Schedule File - JAN2027.csv", 'HCPCS,Mod,Mod2,Mod3,CATG,"Dallas, TX",Description\nE0143,NU,,,IN,62.40,Walker\n')
        archive.writestr("Former CBA ZIP Code File - JAN2027.csv", 'CBA State,CBA ZIP Code,CBA Name Short,CBA Name,Year/Qtr\nTX,75201,"Dallas, TX","Dallas",202701\n')
        archive.writestr("DME Rural Zip Code Quarter 1 2027.csv", "STATE,DMEPOS RURAL ZIP CODE,YEAR/QTR\nTX,79831,202701\n")
    with zipfile.ZipFile(tmp_path / "dme.zip") as archive:
        assert loader.load_equipment(archive, 2027) == 1
    fees = [equipment_fees("E0143", zip_code, "2027-01-05")[0]["fee"] for zip_code in ("78701", "79831", "75201")]
    assert fees == [61.80, 106.44, 62.40]
    with zipfile.ZipFile(tmp_path / "asc.zip", "w") as archive:
        archive.writestr("508/CY 2027 ASC AA.csv", 'Title,,,\nHCPCS Code,,Short Descriptor,Final CY 2027 Payment Rate \n66984,,Words we must not keep,"$1,220.03 "\n0095T,,Packaged,\n')
    with zipfile.ZipFile(tmp_path / "asc.zip") as archive:
        assert loader.load_surgery_centers(archive, 2027) == 1
    with get_db() as db:
        row = db.execute("SELECT * FROM asc_medicare_rates WHERE cpt_code = '66984'").fetchone()
    assert row["medicare_asc_rate"] == 1220.03 and row["description"] is None
