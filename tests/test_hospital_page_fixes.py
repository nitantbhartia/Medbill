"""The December 2026 review of every hospital listing: wrong details fixed, second pages sent on, non-hospitals hidden."""
import csv
import re
from datetime import date

import pytest
from fastapi.testclient import TestClient

import hospital_corrections as hc
from db import get_db
from hospital_seo import _display_name, upsert_hospital_row

ROWS = list(csv.DictReader(open(hc.PAGE_FILE, encoding="utf-8")))
ADDED = list(csv.DictReader(open(hc.ADDED_FILE, encoding="utf-8")))


@pytest.fixture
def rows(monkeypatch):
    """Four listings with one fix each, resolved from page addresses."""
    names = {"fix": "Fixme Hospital", "same": "Second Page Hospital", "hide": "Doctor Office", "closed": "Gone Hospital", "real": "Real Hospital"}
    for i, (key, name) in enumerate(names.items()):
        upsert_hospital_row({"facility_id": f"ZZZZZ{i}", "name": name, "address": "1 Old St", "city": "Fixville", "state": "OH", "zip": "44101",
                             "phone": "(216) 555-0100", "slug": key})
    blank = {k: "" for k in ROWS[0]}
    page = lambda key: f"{_state()}/fixville/{key}"
    wanted = [{**blank, "page": page("fix"), "action": "fix", "address": "2 New St", "phone": "-", "name": "Fixed Hospital"},
              {**blank, "page": page("same"), "action": "same", "same_as": page("real")}, {**blank, "page": page("hide"), "action": "hide"},
              {**blank, "page": page("closed"), "action": "closed", "closed_on": "2025-04-30", "source_url": "https://example.com/news"}]
    real = hc._rows
    monkeypatch.setattr(hc, "_rows", lambda path: wanted if path == hc.PAGE_FILE else [] if path == hc.ADDED_FILE else real(path))
    hc.apply()
    yield page
    with get_db() as db:
        db.execute("DELETE FROM hospital_duplicates WHERE facility_id LIKE 'ZZZZZ%'")
        db.execute("DELETE FROM hospitals WHERE facility_id LIKE 'ZZZZZ%'")
    hc._page_rows.update(at=0.0, rows={})


def _state() -> str:
    with get_db() as db:
        return db.execute("SELECT state_slug FROM hospitals WHERE facility_id LIKE 'ZZZZZ0'").fetchone()[0]


def _get(page: str):
    from main import app
    return TestClient(app).get(f"/hospitals/{page}/", follow_redirects=False)


def test_a_wrong_address_is_replaced_and_an_unconfirmed_phone_removed(rows):
    with get_db() as db:
        row = db.execute("SELECT address, phone FROM hospitals WHERE facility_id = 'ZZZZZ0'").fetchone()
    assert (row["address"], row["phone"]) == ("2 New St", None)
    assert _display_name("Fixme Hospital", "ZZZZZ0") == "Fixed Hospital"


def test_a_second_page_goes_to_the_first_and_a_non_hospital_to_its_state(rows):
    assert _get(rows("same")).headers["location"].endswith(f"/hospitals/{rows('real')}/")
    hidden = _get(rows("hide"))
    assert hidden.status_code in (301, 308) and hidden.headers["location"].endswith(f"/hospitals/{_state()}/")
    with get_db() as db:
        listed = {r[0] for r in db.execute("SELECT facility_id FROM listed_hospitals WHERE facility_id LIKE 'ZZZZZ%'")}
    assert listed == {"ZZZZZ0", "ZZZZZ3", "ZZZZZ4"}


def test_a_closed_hospital_says_so(rows):
    assert "closed on April 30, 2025" in _get(rows("closed")).text


def test_applying_again_changes_nothing(rows):
    assert hc.apply() == 0


def test_the_shipped_file_is_consistent():
    pages = [r["page"] for r in ROWS]
    assert len(pages) == len(set(pages)) > 300
    action = {r["page"]: r["action"] for r in ROWS}
    for r in ROWS:
        assert re.fullmatch(r"[a-z]{2}/[a-z0-9-]+/[a-z0-9-]+", r["page"]), r["page"]
        assert r["action"] in ("fix", "same", "hide", "closed")
        assert (r["action"] == "same") == bool(r["same_as"])
        assert action.get(r["same_as"], "fix") not in ("same", "hide"), r["page"]
        assert not r["phone"] or r["phone"] == "-" or re.fullmatch(r"\(\d{3}\) \d{3}-\d{4}", r["phone"]), r["phone"]
        if r["action"] == "closed":
            assert date.fromisoformat(r["closed_on"]) <= date(2026, 12, 22) and r["source_url"].startswith("https://")
    for r in ADDED:
        assert re.fullmatch(r"\d{6}", r["facility_id"]) and re.fullmatch(r"\d{5}", r["zip"]) and r["source_url"].startswith("https://")


@pytest.mark.parametrize("name", ["Medical Center of Waco", "Baylor Medical Center Frisco"])
def test_a_city_ending_in_co_keeps_its_name(name):
    assert _display_name(name) == name


def test_a_typical_cash_price_never_exceeds_the_typical_list_price():
    import price_list
    assert price_list._typical([(88, 293)] * 6)[4] is None
    assert price_list._typical([(100, 60)] * 6)[4] == 60


def test_an_out_of_date_code_says_so():
    import price_list
    from procedure_names import NAMES
    assert price_list.RETIRED_CODES <= set(NAMES)


def test_a_hospital_with_a_mail_only_zip_gets_a_place_on_the_map(rows):
    with get_db() as db:
        db.execute("UPDATE hospitals SET lat = NULL, lon = NULL WHERE facility_id = 'ZZZZZ4'")
        db.execute("UPDATE hospitals SET lat = 41.5, lon = -81.7 WHERE facility_id = 'ZZZZZ0'")
    hc.apply()
    with get_db() as db:
        assert db.execute("SELECT lat IS NOT NULL FROM hospitals WHERE facility_id = 'ZZZZZ4'").fetchone()[0]
