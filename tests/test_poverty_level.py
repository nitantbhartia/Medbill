"""Every page and calculator must use the poverty figures in config.py."""

import re
from pathlib import Path

import pytest

import config
import debt_fighter
from savings_estimator import _check_charity_care
from tools_engine import _run_financial_assistance

ROOT = Path(__file__).resolve().parent.parent
# 100%, 138%, 200% and 400% for one person in 2023, 2024 and 2025.
OLD_AMOUNTS = re.compile(r"\$(14,580|20,120|29,160|58,320|15,060|20,78[0-3]|30,120|60,240|15,650|21,597|31,300|62,600)\b")
# Marketplace savings for 2026 coverage legally use the 2025 figures.
USES_PRIOR_YEAR = {"guide_aca_marketplace_subsidies.py", "guide_aca_subsidy_cliff_2026.py", "guide_fpl_income_limits_2026.py"}
TABLE_ROW = re.compile(r"<td>(\d) (?:person|people)</td>((?:\s*<td>\$[\d,]+</td>){6})")


def test_config_matches_the_year_the_pages_name():
    assert (config.FPL_YEAR, config.FPL_ONE_PERSON, config.FPL_EACH_ADDITIONAL_PERSON) == (2026, 15960, 5680)


@pytest.mark.parametrize("path", sorted(ROOT.glob("*guide*.py")), ids=lambda p: p.name)
def test_guides_do_not_show_old_poverty_amounts(path):
    if path.name in USES_PRIOR_YEAR:
        return
    stale = [line.strip()[:120] for line in path.read_text().splitlines()
             if re.search("fpl|poverty|pobreza", line, re.I) and OLD_AMOUNTS.search(line)]
    assert not stale


def test_family_of_four_at_200_percent():
    assert _check_charity_care(None, 66000, 4)["fpl_percent"] == 200
    assert _run_financial_assistance({"income": 66000, "household_size": 4})[2]["fpl_percent"] == 200


def test_income_limits_guide_table_is_calculated_from_config():
    rows = TABLE_ROW.findall((ROOT / "guide_fpl_income_limits_2026.py").read_text())
    assert len(rows) == 8
    for size, cells in rows:
        base = config.FPL_ONE_PERSON + config.FPL_EACH_ADDITIONAL_PERSON * (int(size) - 1)
        shown = [int(amount.replace(",", "")) for amount in re.findall(r"\$([\d,]+)", cells)]
        assert shown == [round(base * percent / 100) for percent in (100, 138, 150, 200, 250, 400)]


@pytest.mark.parametrize("state, one_person, family_of_four", [("AK", 19950, 41250), ("HI", 18360, 37950), ("TX", 15960, 33000), (None, 15960, 33000)])
def test_alaska_and_hawaii_have_their_own_limits(state, one_person, family_of_four):
    assert (debt_fighter.get_fpl(1, state), debt_fighter.get_fpl(4, state)) == (one_person, family_of_four)


def test_calculators_use_the_hospitals_state(monkeypatch):
    hospital = {"name": "Harbor View Medical Center", "state": "AK", "is_nonprofit": 1}
    monkeypatch.setattr("tools_engine._hospital_by_name", lambda name: hospital)
    assert _check_charity_care(hospital, 82500, 4)["fpl_percent"] == 200
    assert _run_financial_assistance({"income": 82500, "household_size": 4, "hospital_name": "Harbor View"})[2]["fpl_percent"] == 200


@pytest.mark.parametrize("address, phrase", [
    ("12 Spruce St, Anchorage, AK 99501", "200% of the 2026 Federal Poverty Level for Alaska for my household size"),
    ("12 Palm St, Honolulu, HI 96813-1234", "217% of the 2026 Federal Poverty Level for Hawaii for my household size"),
    ("99501 Oak St, Austin, TX 78701", "250% of the 2026 Federal Poverty Level for my household size"),
    ("no address given", "250% of the 2026 Federal Poverty Level for my household size"),
])
def test_hardship_letter_uses_the_patients_state(address, phrase):
    letter = debt_fighter.generate_charity_care_letter("Dana Reyes", address, "Harbor View Medical Center", "1 Main St", "A-100", "1350", 82500, 4)
    assert phrase in letter["letter_text"]
