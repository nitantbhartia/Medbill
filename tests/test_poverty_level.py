"""Every page and calculator must use the poverty figures in config.py."""

import re
from pathlib import Path

import pytest

import config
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
