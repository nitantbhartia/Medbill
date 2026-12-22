"""CMS moved the conversion factor in the 2027 fee file; the loader finds columns by name so both years read."""
import csv

from cms_loader import build_medicare_rates_csv_from_rvu

OLD = "HCPCS,MOD,DESCRIPTION,CODE,PAYMENT,RVU,PE RVU,INDICATOR,PE RVU,INDICATOR,RVU,TOTAL,TOTAL,IND,DAYS,OP,OP,OP,PROC,SURG,SURG,SURG,SURG,IND,BASE,FACTOR,PROCEDURES".split(",")
NEW = "HCPCS,MOD,DESCRIPTION,CODE,PAYMENT,RVU,PE RVU,INDICATOR,PE RVU,INDICATOR,RVU,TOTAL,TOTAL,IND,DAYS,OP,OP,OP,PROC,SURG,SURG,SURG,SURG,BASE,PROCEDURES,FLAG,INDICATOR,FACTOR,AMOUNT,AMOUNT,AMOUNT,FACTOR".split(",")


def _rates(tmp_path, header, factor_at, second=None):
    row = [""] * len(header)
    row[0], row[2], row[11], row[12], row[factor_at] = "99284", "ER visit", "3.54", "3.00", "33.40"
    if second:
        row[second] = "99.99"
    with open(tmp_path / "in.csv", "w", newline="") as f:
        csv.writer(f).writerows([["", "", "title"], header, row])
    assert build_medicare_rates_csv_from_rvu(str(tmp_path / "in.csv"), str(tmp_path / "out.csv"), 2027) == 1
    return next(csv.DictReader(open(tmp_path / "out.csv")))


def test_the_2026_layout(tmp_path):
    out = _rates(tmp_path, OLD, 25)
    assert (out["NON_FACILITY_RATE"], out["FACILITY_RATE"]) == ("118.24", "100.20")


def test_the_2027_layout_uses_the_factor_for_all_doctors(tmp_path):
    out = _rates(tmp_path, NEW, 27, second=31)
    assert (out["NON_FACILITY_RATE"], out["FACILITY_RATE"]) == ("118.24", "100.20")
