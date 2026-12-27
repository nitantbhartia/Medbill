import csv
import io

import pytest
from fastapi.testclient import TestClient

import config
import price_file_tracker
import price_list
from db import get_db
from main import app

client = TestClient(app)
FILES = [("PF1", "FL", "a.csv", "2026-06-01"), ("PF2", "FL", "a.csv", "2026-06-01"), ("PF3", "FL", "b.csv", "2026-10-01"),
         ("PF4", "GA", "c.csv", "2025-01-14"), ("PF5", "GA", "d.csv", "2027-01-01"), ("PF6", "GA", "e.csv", "2099-01-01"),
         ("PF7", "GA", "f.csv", "2026-04-01"), ("PF8", "GA", "g.csv", "not a date")]


@pytest.fixture
def files(monkeypatch):
    monkeypatch.setattr(config, "PRICE_FILE_TRACKER_MIN_FILES_PER_STATE", 1)
    monkeypatch.setattr(price_list, "READ_THROUGH", "2026-12-22")
    with get_db() as db:
        for fid, state, url, day in FILES:
            db.execute("INSERT INTO hospitals (facility_id, name, city, state, state_slug, city_slug, slug) VALUES (?, ?, 'Town', ?, ?, 'town', ?)",
                       (fid, f"{fid} Hospital", state, state.lower(), fid.lower()))
            db.execute("INSERT INTO price_list_files VALUES (?, ?, ?)", (fid, f"https://hospital.example/{url}", day))
    price_file_tracker.forget()
    yield
    with get_db() as db:
        for table in ("price_list_files", "hospitals"):
            db.execute(f"DELETE FROM {table} WHERE facility_id LIKE 'PF_'")
    price_file_tracker.forget()


def test_a_shared_file_counts_once_and_only_usable_dates_have_an_age(files):
    n = price_file_tracker.tracker()["national"]
    assert (n["files"], n["pages"], n["dated"], n["later"], n["unconfirmed"]) == (7, 8, 3, 1, 3)
    assert n["median_days"] == 204  # June 1 to December 22


def test_an_old_or_impossible_date_is_never_pinned_on_a_hospital(files):
    page = client.get(price_file_tracker.PATH + "georgia/").text
    assert page.count("Not confirmed</a>") == 3 and "Dated ahead" in page
    assert "January 14, 2025" not in page and "2099" not in page
    rows = {r["hospital"]: r for r in csv.DictReader(io.StringIO(client.get(price_file_tracker.PATH + price_file_tracker.CSV_FILES["hospitals"]).text))}
    assert rows["PF4 Hospital"]["file_date"] == "" and rows["PF4 Hospital"]["date_status"] == "not confirmed"
    assert rows["PF1 Hospital"]["age_days_when_collected"] == "204" and rows["PF1 Hospital"]["pages_sharing_this_file"] == "2"


def test_the_pages_say_what_they_cannot_show_and_accuse_nobody(files):
    national, state = client.get(price_file_tracker.PATH), client.get(price_file_tracker.PATH + "florida/")
    assert national.status_code == state.status_code == 200
    assert '/hospitals/fl/town/pf1/' in state.text and 'href="https://hospital.example/a.csv"' in state.text
    for page in (national.text.lower(), state.text.lower()):
        assert "corrections@billkarma.app" in page and "our collection is incomplete" in page
        for word in ("non-compliant", "noncompliant", "violat", "breaking the law", "hiding", "failed to", "out of date"):
            assert word not in page


def test_sitemap_image_downloads_and_unknown_states(files):
    assert f"{price_file_tracker.PATH}georgia/</loc>" in client.get("/sitemap-core.xml").text
    assert client.get("/og/hospital-price-file-tracker.png").headers["content-type"] == "image/png"
    assert "FL,Florida,2,2," in client.get(price_file_tracker.PATH + price_file_tracker.CSV_FILES["states"]).text
    assert client.get(price_file_tracker.PATH + "atlantis/").status_code == client.get(price_file_tracker.PATH + "other.csv").status_code == 404


def test_figures_wait_for_new_price_lists_and_then_refresh(files):
    before = price_file_tracker.tracker()["national"]["files"]
    with get_db() as db:
        db.execute("DELETE FROM price_list_files WHERE facility_id = 'PF7'")
    assert price_file_tracker.tracker()["national"]["files"] == before
    price_file_tracker.forget()
    assert price_file_tracker.tracker()["national"]["files"] == before - 1
