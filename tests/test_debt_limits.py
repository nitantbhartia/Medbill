"""The calculator, tools, state pages, map and guides must give the same time limits."""
import html
import re
from datetime import date
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

import debt_fighter
import main
import state_rights
from debt_limits import DEBT_LIMITS, STATE_NAMES, limit_status, years_label
from tests.test_guide_claims import DEAD_OR_WRONG, NOT_EXPANDED
from tools_engine import _run_debt_sol_checker

ROOT = Path(main.__file__).parent
CODES = {name: code for code, name in STATE_NAMES.items()}
TODAY = date(2026, 12, 15)
client = TestClient(main.app)


def plain(markup):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", markup))).strip()


def guide_limits(filename):
    """Return {state code: {years named in the two limit columns}} from a guide's 50-state table."""
    limits = {}
    for row in re.findall(r"<tr>(.*?)</tr>", (ROOT / filename).read_text(), re.DOTALL):
        cells = [plain(c) for c in re.findall(r"<td[^>]*>(.*?)</td>", row, re.DOTALL)]
        if len(cells) >= 3 and cells[0] in CODES and "year" in cells[1] + cells[2]:
            limits[CODES[cells[0]]] = {int(n) for n in re.findall(r"\b(\d+)(?= ?(?:years?|\(|$))", f"{cells[1]} {cells[2]}")}
    return limits


def test_table_covers_every_state_with_a_source():
    assert set(DEBT_LIMITS) == set(STATE_NAMES) and len(STATE_NAMES) == 51
    for limit in DEBT_LIMITS.values():
        assert 2 <= limit["shortest"] <= limit["longest"] <= 10
        assert limit["law"] and limit["url"].startswith("http")


@pytest.mark.parametrize("filename", [
    "guide_medical_bill_statute_limitations_debt.py", "guide_medical_debt_statute.py"])
def test_guides_stay_inside_the_shared_table(filename):
    guide = guide_limits(filename)
    assert len(guide) >= 45
    for code, years in guide.items():
        limit = DEBT_LIMITS[code]
        assert years and all(limit["shortest"] <= y <= limit["longest"] for y in years), (code, years)


def test_no_other_module_keeps_its_own_table():
    table = re.compile(r'"AL": ?(?:\d+,|\(\d+, "[^F]|\{"(?:years|sol)")')
    others = [p.name for p in ROOT.glob("*.py") if p.name != "debt_limits.py" and table.search(p.read_text())]
    assert others == []


@pytest.mark.parametrize("code,label", [("NY", "3 to 6"), ("AR", "2"), ("VA", "3"), ("FL", "3 to 5"), ("DC", "3")])
def test_every_surface_shows_the_same_limit(code, label):
    assert years_label(code) == label
    api = client.post("/api/sol-check", json={"state": code, "start_date": "2024-03-01"}).json()["data"]
    assert api["sol_years_label"] == label
    assert _run_debt_sol_checker({"state": code, "date_of_service": "2024-03-01"})[2]["statute_years"] == label
    assert state_rights.get_map_facts()[code]["sol"] == label
    slug = STATE_NAMES[code].lower().replace(" ", "-")
    assert f"medical debt is {label} years" in plain(client.get(f"/rights/{slug}/").text)


def test_status_is_past_only_when_no_limit_could_still_apply():
    assert limit_status("NY", date(2025, 1, 1), TODAY) == "within"
    assert limit_status("NY", date(2022, 1, 1), TODAY) == "depends"
    assert limit_status("NY", date(2020, 1, 1), TODAY) == "past"
    assert limit_status("AR", date(2024, 12, 15), TODAY) == "past"
    # These clocks can start after the date of service.
    assert limit_status("FL", date(2010, 1, 1), TODAY) == "depends"
    assert limit_status("VA", date(2010, 1, 1), TODAY) == "depends"


@pytest.mark.parametrize("code", sorted(DEBT_LIMITS))
def test_ambiguous_limits_are_never_called_expired(code):
    limit = DEBT_LIMITS[code]
    if limit["shortest"] == limit["longest"]:
        return
    start = date(date.today().year - limit["shortest"], 1, 1)
    assert debt_fighter.check_sol(code, start.isoformat())["expired"] is False


def test_unconfirmed_payment_rule_is_shown_as_unconfirmed():
    data = debt_fighter.check_sol("PA", "2024-01-01")
    assert "could not confirm" in data["payment_text"]
    assert data["partial_resets_sol"] is True


def test_tool_does_not_guess_without_a_valid_state_or_date():
    assert _run_debt_sol_checker({"state": "Narnia", "date_of_service": "2020-01-01"})[0] == "unknown"
    assert _run_debt_sol_checker({"state": "Arkansas", "date_of_service": ""})[0] == "unknown"


def test_leap_day_is_handled():
    assert debt_fighter.check_sol("DE", "2024-02-29")["expiry_date"] == "2027-02-28"


def test_letters_never_claim_the_debt_is_expired():
    source = (ROOT / "debt_fighter.py").read_text()
    assert not re.search(r"not collectible|time-barred|statute of limitations has (?:expired|passed)", source)


def test_state_facts_drop_the_disproved_laws():
    text = (ROOT / "state_rights.py").read_text() + (ROOT / "main.py").read_text()
    laws = [s for s in DEAD_OR_WRONG if not s.startswith("cms.gov")]
    assert [s for s in laws if s in text] == []
    assert {STATE_NAMES[c] for c in state_rights.NO_MEDICAID_EXPANSION} == set(NOT_EXPANDED)


def test_map_shows_facts_without_the_old_grades():
    page = client.get("/map/")
    assert page.status_code == 200
    assert not re.search(r'"(?:score|grade)":|[Ss]tates [Rr]anked|/ 100|longer SOL', page.text)
    assert len(state_rights.get_map_facts()) == 51


@pytest.mark.parametrize("path", ["main.py", "templates/confirm.html", "templates/chargemaster.html", "templates/landing.html"])
def test_itemized_bill_wording_names_the_federal_records_right(path):
    text = (ROOT / path).read_text()
    assert not re.search(r"right to an itemized|required to provide it|you have a right to it|must give you the itemized", text)
    assert "right to copies of your billing records" in text


@pytest.mark.parametrize("path", ["templates/settle_debt.html", "templates/statute_of_limitations.html", "templates/rights_index.html",
                                  "templates/rights_state.html", "templates/state_map.html"])
def test_pages_do_not_show_the_old_range(path):
    assert not re.search(r"3(?:&ndash;| to )10", (ROOT / path).read_text())


def test_old_range_is_gone_from_spanish_guide_glossary_and_catalog():
    for name in ("es_guides_debt.py", "glossary.py", "tools_catalog.py"):
        assert not re.search(r"from 3 to 10 years|normalmente de 3 a 6 años", (ROOT / name).read_text())


def test_advisor_and_autopilot_use_the_shared_table():
    for name in ("advisor.py", "autopilot.py"):
        assert "from debt_limits import" in (ROOT / name).read_text()



def test_unreachable_lookup_page_stays_removed():
    """Its template held a second table and said any payment always restarts the clock."""
    assert not (ROOT / "templates/sol_lookup.html").exists()
    assert client.get("/tools/sol-lookup/").status_code == 404


def test_every_state_has_a_garnishment_rule():
    assert set(state_rights.WAGE_GARNISHMENT) == set(STATE_NAMES)
