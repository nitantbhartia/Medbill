import csv
import gzip

import pytest

import config
import published_data
from db import get_db
from procedure_pages import get_providers_near_zip_for_cpt, get_zip_latlon
from tests.test_price_screen import hospital

FIELDS = ["hospital", "cpt_code", "description", "gross_charge", "cash_price", "source_url", "updated_on"]
URL = "https://example.org/standardcharges.csv"


@pytest.fixture(autouse=True)
def fresh(monkeypatch, tmp_path):
    with get_db() as db:
        db.execute("DELETE FROM data_refresh_log WHERE source IN (?, ?)", (published_data.PRICES_SOURCE, published_data.ZIP_SOURCE))
        for code, rate in (("70551", 240), ("70553", 350), ("74177", 360), ("99284", 420), ("99285", 600), ("71046", 90), ("27447", 13000)):
            db.execute("INSERT OR REPLACE INTO hospital_opps_rates (cpt_code, national_payment_rate, effective_year) VALUES (?, ?, 2026)", (code, rate))


def publish(monkeypatch, tmp_path, rows, withdrawn=()):
    with gzip.open(tmp_path / "hospital_prices.csv.gz", "wt", newline="") as f:
        writer = csv.DictWriter(f, FIELDS)
        writer.writeheader()
        writer.writerows({"description": "X", "cash_price": "", "source_url": URL, "updated_on": "2026-04-01", **r} for r in rows)
    with gzip.open(tmp_path / "withdrawn_prices.csv.gz", "wt") as f:
        f.write("\n".join(["hospital", *withdrawn]) + "\n")
    monkeypatch.setattr(config, "PUBLISHED_DATA_DIR", str(tmp_path))


def page_of(facility_id):
    with get_db() as db:
        r = db.execute("SELECT state_slug, city_slug, slug FROM hospitals WHERE facility_id = ?", (facility_id,)).fetchone()
    return f"{r['state_slug']}/{r['city_slug']}/{r['slug']}"


def test_prices_load_once_with_their_source_and_grade_the_hospital(monkeypatch, tmp_path):
    hospital("100021", c70551=5000)
    with get_db() as db:
        db.execute("UPDATE hospital_prices SET avg_negotiated_rate = 700 WHERE facility_id = '100021'")
    page = page_of("100021")
    prices = {"70551": 1200, "70553": 1750, "74177": 1800, "99284": 2100, "99285": 3000, "71046": 450}
    publish(monkeypatch, tmp_path, [{"hospital": page, "cpt_code": c, "gross_charge": g} for c, g in prices.items()]
            + [{"hospital": "fl/nowhere/none", "cpt_code": "70551", "gross_charge": 10}])

    result = published_data.load_hospital_prices_once()

    assert result["hospitals"] == 1 and result["unknown"] == ["fl/nowhere/none"]
    with get_db() as db:
        scan = db.execute("SELECT * FROM hospital_prices WHERE facility_id = '100021' AND cpt_code = '70551'").fetchone()
        grade = db.execute("SELECT billing_grade FROM billing_metrics WHERE facility_id = '100021'").fetchone()["billing_grade"]
    assert (scan["gross_charge"], scan["source_url"], scan["source_updated_on"]) == (1200, URL, "2026-04-01")
    assert scan["avg_negotiated_rate"] == 700  # the insurers' rate we already had is kept
    assert grade == "D"  # five times Medicare
    assert published_data.load_hospital_prices_once() is None


def test_a_surgeons_fee_in_a_file_stays_out_of_search(monkeypatch, tmp_path):
    hospital("100022", c70551=5000)
    publish(monkeypatch, tmp_path, [{"hospital": page_of("100022"), "cpt_code": "27447", "gross_charge": 4300}])
    published_data.load_hospital_prices_once()
    with get_db() as db:
        shown = [db.execute(f"SELECT gross_charge FROM {t} WHERE facility_id = '100022' AND cpt_code = '27447'").fetchone()["gross_charge"]
                 for t in ("hospital_prices", "procedure_prices")]
    assert shown == [None, None]


def test_shipped_zip_file_gives_a_distance_search():
    hospital("100023", c70551=1500)
    with get_db() as db:
        db.execute("UPDATE hospitals SET zip = '33602', lat = NULL, lon = NULL WHERE facility_id = '100023'")
        db.execute("UPDATE facilities SET zip = '33602', lat = NULL, lon = NULL WHERE facility_id = '100023'")
    assert published_data.load_zip_locations_once() > 33000
    lat, lon = get_zip_latlon("33602")
    assert 27.8 < lat < 28.1 and -82.6 < lon < -82.3
    near = get_providers_near_zip_for_cpt("70551", "33606", limit=50)
    assert any(p["gross_charge"] == 1500 and p["distance_miles"] < 5 for p in near)
    far = get_providers_near_zip_for_cpt("70551", "98101", limit=50)
    assert not any(p["gross_charge"] == 1500 for p in far)


def test_a_zip_without_its_own_hospital_still_finds_its_state():
    from validators.geo import state_of_zip
    with get_db() as db:
        db.execute("DELETE FROM zip_latlon")
        db.execute("DELETE FROM zip_locality_map")
    found = {z: state_of_zip(z) for z in ("30304", "75299", "73344", "02112", "80299", "86599", "00999", "00099")}
    assert found == {"30304": "GA", "75299": "TX", "73344": "TX", "02112": "MA", "80299": "CO", "86599": "AZ", "00999": "PR", "00099": None}


def test_prices_from_a_replaced_file_do_not_linger(monkeypatch, tmp_path):
    hospital("100029", c70551=5000)
    page = page_of("100029")
    publish(monkeypatch, tmp_path, [{"hospital": page, "cpt_code": c, "gross_charge": 900, "source_url": "https://example.org/wrong.csv"} for c in ("70551", "74177")])
    published_data.load_hospital_prices_once()
    with get_db() as db:
        db.execute("DELETE FROM data_refresh_log WHERE source = ?", (published_data.PRICES_SOURCE,))
    publish(monkeypatch, tmp_path, [{"hospital": page, "cpt_code": "70551", "gross_charge": 1200}])
    published_data.load_hospital_prices_once()
    with get_db() as db:
        for table in ("hospital_prices", "procedure_prices"):
            rows = db.execute(f"SELECT cpt_code, gross_charge FROM {table} WHERE facility_id = '100029' AND data_year = 2026").fetchall()
            assert [tuple(r) for r in rows] == [("70551", 1200)]


def test_another_hospitals_prices_come_off_the_page_and_its_grade(monkeypatch, tmp_path):
    hospital("100030", c70551=5000)
    page = page_of("100030")
    wrong = [{"hospital": page, "cpt_code": c, "gross_charge": 3000, "source_url": "https://example.org/childrens.csv"}
             for c in ("70551", "70553", "74177", "99284", "99285", "71046")]
    publish(monkeypatch, tmp_path, wrong)
    published_data.load_hospital_prices_once()
    with get_db() as db:
        assert db.execute("SELECT billing_grade FROM billing_metrics WHERE facility_id = '100030'").fetchone()["billing_grade"] != "N/A"
        db.execute("DELETE FROM data_refresh_log WHERE source = ?", (published_data.PRICES_SOURCE,))
    publish(monkeypatch, tmp_path, [], withdrawn=[page])
    assert published_data.load_hospital_prices_once()["withdrawn"] == 1
    with get_db() as db:
        for table in ("hospital_prices", "procedure_prices"):
            assert not db.execute(f"SELECT 1 FROM {table} WHERE facility_id = '100030' AND data_year = 2026").fetchall()
        assert db.execute("SELECT billing_grade FROM billing_metrics WHERE facility_id = '100030'").fetchone()["billing_grade"] == "N/A"


def test_only_hospitals_whose_prices_changed_are_written_again(monkeypatch, tmp_path):
    hospital("100021", c70551=5000)
    row = {"hospital": page_of("100021"), "cpt_code": "70551", "gross_charge": 1200, "cash_price": 600}

    def load(**change):
        publish(monkeypatch, tmp_path, [{**row, **change}])
        with get_db() as db:
            db.execute("DELETE FROM data_refresh_log WHERE source = ?", (published_data.PRICES_SOURCE,))
        return published_data.load_hospital_prices_once()

    assert load()["changed"] == 1
    again = load()
    assert (again["changed"], again["hospitals"]) == (0, 1)
    assert load(gross_charge=1300)["changed"] == 1
    assert load(gross_charge=1300, updated_on="2026-08-01")["changed"] == 1
    assert load(gross_charge=1300, updated_on="2026-08-01", cash_price="")["changed"] == 1, "the hospital took its cash price down"
    with get_db() as db:
        assert db.execute("SELECT cash_price FROM hospital_prices WHERE facility_id = '100021' AND cpt_code = '70551'").fetchone()["cash_price"] is None
        db.execute("UPDATE hospital_opps_rates SET national_payment_rate = 250 WHERE cpt_code = '70551'")
    assert load(gross_charge=1300, updated_on="2026-08-01", cash_price="")["changed"] == 1, "Medicare's rate moved"
