"""Official corrections to hospital listings: phones, a moved address, a short name, and closed hospitals."""

import csv
import re
from datetime import date

import hospital_corrections
from db import get_db
from hospital_seo import upsert_hospital_row


def _row(facility_id, **extra):
    with get_db() as conn:
        conn.execute("DELETE FROM hospitals WHERE facility_id = ?", (facility_id,))
    upsert_hospital_row({"facility_id": facility_id, "name": "Test Hospital Fris", "address": "1 Main St",
                         "city": "Frisco", "state": "TX", "zip": "75034", **extra})


def test_every_published_correction_is_well_formed():
    with open(hospital_corrections.FILE, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) >= 7
    for row in rows:
        assert row["source_url"].startswith("https://"), row
        assert row["note"], row
        assert any(row[k] for k in ("name", "address", "zip", "phone", "closed_on")), row
        if row["phone"]:
            assert re.fullmatch(r"\(\d{3}\) \d{3}-\d{4}", row["phone"]), row
        if row["zip"]:
            assert re.fullmatch(r"\d{5}", row["zip"]), row
        if row["closed_on"]:
            assert date.fromisoformat(row["closed_on"]) < date.today()


def test_apply_fills_a_missing_phone_and_fixes_the_name_but_keeps_a_known_phone(monkeypatch):
    _row("9990000001")
    _row("9990000002", phone="(469) 555-0100")
    fixes = {
        "9990000001": {"name": "Test Hospital Frisco", "address": "", "zip": "", "phone": "(214) 618-0500", "closed_on": ""},
        "9990000002": {"name": "", "address": "", "zip": "", "phone": "(214) 618-0500", "closed_on": ""},
    }
    monkeypatch.setattr(hospital_corrections, "_by_facility", lambda: fixes)
    monkeypatch.setattr(hospital_corrections, "_apply_pages", lambda: 0)
    assert hospital_corrections.apply() == 1  # the second already had a phone, and no name fix
    with get_db() as conn:
        rows = {r["facility_id"]: (r["name"], r["phone"]) for r in conn.execute(
            "SELECT facility_id, name, phone FROM hospitals WHERE facility_id IN ('9990000001', '9990000002')")}
    assert rows == {"9990000001": ("Test Hospital Frisco", "(214) 618-0500"),
                    "9990000002": ("Test Hospital Fris", "(469) 555-0100")}
    assert hospital_corrections.apply() == 0  # nothing left to change


def test_a_closed_hospital_page_says_so_and_lists_no_old_number(monkeypatch):
    from fastapi.testclient import TestClient
    from main import app
    _row("9990000003", phone="(404) 265-4000")
    monkeypatch.setattr(hospital_corrections, "corrections", lambda: {"9990000003": {
        "name": "", "address": "", "zip": "", "phone": "", "closed_on": "2022-11-01",
        "source_url": "https://wellstar.org/for-patients/amc-update", "note": "Closed."}})
    hospital_corrections.apply()
    with get_db() as conn:
        assert conn.execute("SELECT phone FROM hospitals WHERE facility_id = '9990000003'").fetchone()[0] is None
        path = conn.execute("SELECT state_slug, city_slug, slug FROM hospitals WHERE facility_id = '9990000003'").fetchone()
    page = TestClient(app).get(f"/hospitals/{path[0]}/{path[1]}/{path[2]}/")
    assert page.status_code == 200
    assert "This hospital closed on November 1, 2022." in page.text
    assert "(404) 265-4000" not in page.text
    assert "/guides/hospital-closed-who-do-i-pay/" in page.text


def test_an_older_address_row_does_not_hide_that_the_hospital_closed(monkeypatch):
    page = {"facility_id": "1306921911", "action": "closed", "closed_on": "2022-12-31", "address": "", "source_url": "https://www.wfyi.org/health"}
    monkeypatch.setattr(hospital_corrections, "_resolve_pages", lambda: {"1306921911": page})
    monkeypatch.setitem(hospital_corrections._page_rows, "at", 0.0)
    row = hospital_corrections.for_facility("1306921911")  # its other row, in hospital_corrections.csv, only has an address
    assert row["closed_on"].year == 2022 and row["address"] == "5454 Hohman Ave" and "wfyi" in row["source_url"]
    assert "1306921911" in hospital_corrections.closed_ids()
    hospital_corrections._page_rows.update(at=0.0, rows={})


def test_the_registry_never_refills_a_closed_hospitals_phone(monkeypatch):
    import npi_phones
    _row("1528093960")
    monkeypatch.setattr(hospital_corrections, "closed_ids", lambda: {"1528093960"})
    asked = []
    npi_phones.backfill(limit=500, lookup=lambda n: asked.append(n) or {"phone": "(404) 265-4000"}, pause=0)
    assert "1528093960" not in asked


def test_corrected_name_survives_a_reload_of_the_price_data():
    """A reload upserts the price file's name over the corrected one; the page and lookups still show the correction."""
    from hospital_seo import _display_name
    fid = next(f for f, row in hospital_corrections.corrections().items() if row.get("name"))
    assert _display_name("Medical City Fris", fid) == hospital_corrections.corrections()[fid]["name"]
    assert _display_name("Some Other Hospital", "0000000000") == "Some Other Hospital"
