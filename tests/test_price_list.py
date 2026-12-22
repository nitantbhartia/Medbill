import csv
import gzip
import os

import pytest
from fastapi.testclient import TestClient

import config
import price_list
import published_data
from db import get_db
from hospital_seo import get_city_hospitals, get_hospital_sitemap_paths
from main import app
from procedure_names import GROUP_OF, GROUPS, NAMES
from tests.test_price_screen import hospital
from tests.test_published_data import page_of

client = TestClient(app, follow_redirects=False)
IDS = ["100061", "100062", "100063", "100064", "100065", "100066"]


def write(folder, name, fields, rows):
    with gzip.open(folder / name, "wt", newline="") as f:
        out = csv.DictWriter(f, fields.split(), restval="")
        out.writeheader()
        out.writerows(rows)


def details(tmp_path, monkeypatch, rows):
    write(tmp_path, "hospital_details.csv.gz", "hospital lat lon beds same_as", rows)
    monkeypatch.setattr(config, "PUBLISHED_DATA_DIR", str(tmp_path))
    with get_db() as db:
        db.execute("DELETE FROM data_refresh_log WHERE source = ?", (published_data.DETAILS_SOURCE,))
    return published_data.load_hospital_details_once()


@pytest.fixture
def lists(monkeypatch, tmp_path):
    """Six hospitals that list an ER visit for $100 to $600; the first also has a lab test and an unknown code."""
    for facility_id in IDS:
        hospital(facility_id, c70551=5000)
    pages = [page_of(i) for i in IDS]
    rows = [{"hospital": p, "cpt_code": "99284", "gross": 100 * n, "cash": 50 * n} for n, p in enumerate(pages, start=1)]
    rows += [{"hospital": pages[0], "cpt_code": "85025", "gross": 40, "gross_high": 60, "insurer_low": 8, "insurer_high": 35.5},
             {"hospital": pages[0], "cpt_code": "00000", "gross": 5}, {"hospital": "fl/nowhere/none", "cpt_code": "99284", "gross": 5}]
    write(tmp_path, "price_lists.csv.gz", "hospital cpt_code gross gross_high cash insurer_low insurer_high", rows)
    write(tmp_path, "price_list_files.csv.gz", "hospital source_url updated_on",
          [{"hospital": p, "source_url": "https://example.org/prices.csv", "updated_on": "2999-01-01" if p == pages[1] else "2026-04-01"} for p in pages])
    monkeypatch.setattr(config, "PUBLISHED_DATA_DIR", str(tmp_path))
    with get_db() as db:
        db.execute("DELETE FROM data_refresh_log WHERE source = ?", (price_list.SOURCE,))
    assert price_list.load_price_lists_once() == 7
    yield pages
    with get_db() as db:
        for table in ("price_list", "price_list_files", "price_typical"):
            db.execute(f"DELETE FROM {table}")


def test_every_named_procedure_has_one_group():
    assert set(GROUP_OF) == set(NAMES) and set(GROUP_OF.values()) == set(GROUPS)
    assert all(NAMES.values()) and len(NAMES) > 450


def test_a_hospitals_list_is_grouped_and_compared_with_the_typical_price(lists):
    mine = price_list.for_hospital(IDS[0])
    assert [g["name"] for g in mine["groups"]] == ["Emergency and clinic visits", "Blood and urine tests"]
    visit, blood = mine["groups"][0]["rows"][0], mine["groups"][1]["rows"][0]
    assert visit["typical"] == 350 and visit["compare"] == {"kind": "below", "text": "71% below typical"}
    assert (blood["gross"], blood["gross_high"], blood["insurer_low"], blood["insurer_high"]) == (40, 60, 8, 35.5)
    assert blood["compare"] is None  # one hospital is not a typical price
    assert not mine["starts_later"] and price_list.for_hospital(IDS[1])["starts_later"]
    assert price_list.for_hospital("999999") is None


def test_loading_a_list_changes_no_grade(lists):
    with get_db() as db:
        assert db.execute("SELECT COUNT(*) FROM hospital_prices WHERE facility_id = ? AND cpt_code = '85025'", (IDS[0],)).fetchone()[0] == 0
    assert price_list.load_price_lists_once() is None  # once per version


def test_a_failed_load_keeps_the_last_lists(lists, monkeypatch, tmp_path):
    with get_db() as db:
        db.execute("DELETE FROM data_refresh_log WHERE source = ?", (price_list.SOURCE,))
    write(tmp_path, "price_lists.csv.gz", "hospital cpt_code gross gross_high cash insurer_low insurer_high",
          [{"hospital": lists[0], "cpt_code": "99284", "gross": "not a price"}])
    with pytest.raises(ValueError):
        price_list.load_price_lists_once()
    assert price_list.for_hospital(IDS[0])["count"] == 2


def test_hospital_page_shows_the_list(lists):
    html = client.get(f"/hospitals/{lists[0]}/").text
    assert "Full price list: 2 services" in html and "$40.00–$60.00" in html and "$8.00–$35.50" in html
    assert "which takes effect on" in client.get(f"/hospitals/{lists[1]}/").text


def test_procedure_prices_page(lists):
    html = client.get("/prices/99284/").text
    assert "ER visit, level 4: what hospitals charge" in html and "lists it at $350" in html
    assert "/prices/99284/" in client.get("/prices/").text
    assert client.get("/prices/85025/").status_code == 404  # too few hospitals for a typical price
    assert client.get("/prices/%3Cscript%3E/").status_code == 404
    assert "know that ZIP code" in client.get("/prices/99284/?zip=00000").text
    assert "/prices/99284/" in client.get("/sitemap-procedures.xml").text


def test_prices_near_a_zip_are_cheapest_first(lists):
    with get_db() as db:
        db.execute("INSERT OR REPLACE INTO zip_latlon (zip, lat, lon) VALUES ('33101', 25.77, -80.2)")
        db.execute("UPDATE hospitals SET lat = 25.8, lon = -80.2 WHERE facility_id IN (?, ?)", (IDS[2], IDS[0]))
        db.execute("UPDATE hospitals SET lat = 40, lon = -80.2 WHERE facility_id = ?", (IDS[1],))
    assert [r["facility_id"] for r in price_list.near_zip("99284", "33101")] == [IDS[0], IDS[2]]
    assert price_list.near_zip("99284", "99999") is None


def test_no_prices_yet_sends_the_directory_to_procedures():
    with get_db() as db:
        db.execute("DELETE FROM price_typical")
    assert client.get("/prices/").headers["location"] == "/procedures/"


def test_a_duplicate_page_sends_people_to_the_real_one_and_leaves_lists(monkeypatch, tmp_path):
    hospital("100071", c70551=5000)
    hospital("100072", c70551=5000)
    real, copy = page_of("100071"), page_of("100072")
    result = details(tmp_path, monkeypatch, [{"hospital": real, "lat": 26.1, "lon": -80.1, "beds": 90}, {"hospital": copy, "same_as": real}])
    assert result == {"placed": 1, "duplicates": 1}
    reply = client.get(f"/hospitals/{copy}/")
    assert reply.status_code == 301 and reply.headers["location"] == f"/hospitals/{real}/"
    assert client.get(f"/hospitals/{real}/").status_code == 200
    state, city, _ = copy.split("/")
    listed = {h["facility_id"] for h in get_city_hospitals(state, city, per_page=100)[0]}
    assert "100072" not in listed
    assert f"/hospitals/{copy}/" not in get_hospital_sitemap_paths()
    with get_db() as db:  # nothing is deleted
        assert db.execute("SELECT lat, bed_count FROM hospitals WHERE facility_id = '100071'").fetchone()[:] == (26.1, 90)
        assert db.execute("SELECT 1 FROM hospital_prices WHERE facility_id = '100072'").fetchone()
        db.execute("DELETE FROM hospital_duplicates")


def test_shipped_files_are_whole():
    folder = os.path.join(os.path.dirname(published_data.__file__), "data", "published")
    read = lambda name: csv.DictReader(gzip.open(os.path.join(folder, name), "rt"))
    files = {r["hospital"]: r for r in read("price_list_files.csv.gz")}
    assert len(files) > 1600 and all(r["source_url"].startswith("http") and r["updated_on"] >= "2025" for r in files.values())
    seen, count = set(), 0
    for r in read("price_lists.csv.gz"):
        count += 1
        gross = float(r["gross"])
        assert r["hospital"] in files and r["cpt_code"] in NAMES and gross >= 1, r
        assert (r["hospital"], r["cpt_code"]) not in seen, r
        seen.add((r["hospital"], r["cpt_code"]))
        assert not r["cash"] or 0 < float(r["cash"]) <= gross, r
        assert bool(r["insurer_low"]) == bool(r["insurer_high"]) and (not r["insurer_low"] or 0 < float(r["insurer_low"]) <= float(r["insurer_high"])), r
        assert not r["gross_high"] or gross < float(r["gross_high"]) <= gross * 2, r
    assert count > 400_000
    for r in read("hospital_details.csv.gz"):
        assert r["same_as"] != r["hospital"] and (not r["lat"] or (13 < float(r["lat"]) < 72 and -180 < float(r["lon"]) < 180)), r


def _page(facility_id: str) -> str:
    return client.get(f"/hospitals/{page_of(facility_id)}/").text


@pytest.fixture
def bare(lists):
    """A hospital with no prices at all, one mile or so from the six that have a list."""
    hospital("100070", c70551=5000)
    with get_db() as db:
        for table in ("hospital_prices", "hospital_procedure_prices", "procedure_prices", "billing_metrics"):
            db.execute(f"DELETE FROM {table} WHERE facility_id IN ('100070', '100061')")
        db.execute("UPDATE hospitals SET lat = 27.95, lon = -82.46 WHERE facility_id IN ('100061', '100062')")
        db.execute("UPDATE hospitals SET lat = 27.96, lon = -82.46, ownership = 'Proprietary', hospital_type = 'Acute Care Hospitals' WHERE facility_id = '100070'")
    yield "100070"
    with get_db() as db:
        db.execute("UPDATE hospitals SET ownership = NULL, hospital_type = NULL WHERE facility_id = '100070'")


def test_a_hospital_with_a_price_list_never_says_it_has_none(bare):
    text = _page("100061")
    assert 'id="full-price-list"' in text and "Services on its price list" in text
    for claim in ("No price data", "We don't have prices from this hospital", "haven't been able to process"):
        assert claim not in text


def test_a_hospital_without_prices_shows_what_others_charge_and_says_so(bare, monkeypatch):
    monkeypatch.setattr(config, "HOMEPAGE_PRICES", {"99284": "ER visit, level 4"})
    text = _page(bare)
    assert "We don't have prices from this hospital" in text and "These are other hospitals' prices" in text
    assert "What Florida hospitals typically charge" in text and "$350" in text and "Nearest hospitals with a price list" in text
    assert f'/hospitals/{page_of("100061")}/#full-price-list' in text
    assert "No price data" not in text


@pytest.mark.parametrize("owner", sorted(config.PRICE_POSTING_EXEMPT_OWNERS))
def test_a_federal_hospital_is_not_accused_of_hiding_its_prices(bare, owner):
    with get_db() as db:
        db.execute("UPDATE hospitals SET ownership = ? WHERE facility_id = ?", (owner, bare))
    text = _page(bare)
    assert "don't have to post their prices" in text and "Not required to post one" in text
    assert "Federal law requires it to post them" not in text and "Report it to CMS" not in text
    assert "typically charge" not in text  # a VA copay has nothing to do with another hospital's list price


def test_a_psychiatric_hospital_is_not_shown_scan_prices(bare, monkeypatch):
    monkeypatch.setattr(config, "HOMEPAGE_PRICES", {"99284": "ER visit, level 4"})
    with get_db() as db:
        db.execute("UPDATE hospitals SET hospital_type = 'Psychiatric' WHERE facility_id = ?", (bare,))
    text = _page(bare)
    assert "Ask for the daily rate" in text and "typically charge" not in text and "Nearest hospitals with a price list" not in text
