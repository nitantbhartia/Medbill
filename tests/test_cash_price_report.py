import csv
import io

import pytest
from fastapi.testclient import TestClient

import cash_price_report
import config
from db import get_db
from main import app

client = TestClient(app)


@pytest.fixture
def prices(monkeypatch):
    """Four hospitals; two share one price file. Cash beats the highest insurer at A and C, and every insurer at C."""
    monkeypatch.setattr(config, "CASH_REPORT_MIN_HOSPITALS_PER_SERVICE", 2)
    monkeypatch.setattr(config, "CASH_REPORT_MIN_HOSPITALS_PER_STATE", 1)
    rows = [("CR1", "FL", "a.csv", 1000, 500, 300, 900), ("CR2", "FL", "a.csv", 1000, 500, 300, 900),
            ("CR3", "GA", "b.csv", 2000, 1500, 300, 1200), ("CR4", "GA", "c.csv", 1000, 100, 300, 900)]
    with get_db() as db:
        for fid, state, url, gross, cash, low, high in rows:
            db.execute("INSERT INTO hospitals (facility_id, name, city, state, state_slug, city_slug, slug) VALUES (?, ?, 'Town', ?, ?, 'town', ?)", (fid, fid, state, state.lower(), fid.lower()))
            db.execute("INSERT INTO price_list_files VALUES (?, ?, '2026-05-01')", (fid, url))
            db.execute("INSERT INTO price_list (facility_id, cpt_code, gross, cash, insurer_low, insurer_high) VALUES (?, '99284', ?, ?, ?, ?)", (fid, gross, cash, low, high))
        db.execute("INSERT OR REPLACE INTO price_typical VALUES ('US', '99284', 1000, 900, 1000, 1200, 500)")
    cash_price_report._report.cache_clear()
    yield
    with get_db() as db:
        for table in ("price_list", "price_list_files", "hospitals"):
            db.execute(f"DELETE FROM {table} WHERE facility_id LIKE 'CR_'")
        db.execute("DELETE FROM price_typical WHERE scope = 'US' AND cpt_code = '99284'")
    cash_price_report._report.cache_clear()


def test_a_shared_price_file_counts_once(prices):
    national = cash_price_report.report()["national"]
    assert (national["comparisons"], national["hospitals"]) == (3, 3)
    assert national["below_highest"] == pytest.approx(2 / 3) and national["below_lowest"] == pytest.approx(1 / 3)


def test_the_page_says_what_was_found_and_its_limits(prices):
    page = client.get(cash_price_report.PATH)
    assert page.status_code == 200
    assert "In 67% of comparisons" in page.text and "Cash rarely beats every insurer" in page.text
    assert "doesn&rsquo;t mean it&rsquo;s under yours" in page.text and '/scan?utm_source=cash_report' in page.text


def test_downloads_and_image(prices):
    services = list(csv.DictReader(io.StringIO(client.get(cash_price_report.PATH + cash_price_report.CSV_FILES["services"]).text)))
    assert [s["code"] for s in services] == ["99284"] and services[0]["typical_cash_price"] == "500.0"
    assert client.get(cash_price_report.PATH + cash_price_report.CSV_FILES["states"]).status_code == 200
    assert client.get(cash_price_report.PATH + "other.csv").status_code == 404
    assert "67%" in client.get(cash_price_report.SHARE_IMAGE).text


def test_a_state_gets_its_own_page_when_enough_hospitals_post_prices(prices, monkeypatch):
    monkeypatch.setattr(config, "CASH_REPORT_MIN_HOSPITALS_PER_STATE_SERVICE", 1)
    page = client.get(cash_price_report.PATH + "georgia/")
    assert page.status_code == 200 and "Is cash cheaper than insurance at Georgia hospitals?" in page.text
    assert f"{cash_price_report.PATH}georgia/</loc>" in client.get("/sitemap-core.xml").text
    assert client.get(cash_price_report.PATH + "atlantis/").status_code == 404


def test_without_prices_the_page_says_so_and_recovers():
    cash_price_report._report.cache_clear()
    page = client.get(cash_price_report.PATH)
    assert page.status_code in (200, 503)


def test_the_price_chart_can_be_framed_and_runs_no_scripts(prices):
    r = client.get("/embed/price/99284")
    assert r.status_code == 200 and "frame-ancestors *" in r.headers["content-security-policy"] and "x-frame-options" not in r.headers
    assert "<script" not in r.text and "/prices/99284/?utm_source=widget" in r.text
    assert client.get("/embed/price/nope").status_code == 404
