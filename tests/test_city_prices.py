"""City pages compare hospitals' own posted cash prices, and only where there is enough to compare."""
from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

import city_prices
import config
from db import get_db

CODES = config.CASH_REPORT_STATE_SERVICES[:6]


@pytest.fixture
def client():
    import main
    with get_db() as db:
        for table in ("price_list", "price_list_files", "hospitals"):
            db.execute(f"DELETE FROM {table}")
        for i, (city, day) in enumerate([("Houston", "2026-04-01")] * 3 + [("Houston", "2099-01-01"), ("Houston", "2026-04-01"), ("Waco", "2026-04-01")]):
            db.execute("INSERT INTO hospitals (facility_id, name, city, state, zip, state_slug, city_slug, slug) VALUES (?, ?, ?, 'TX', '77030', 'tx', ?, ?)",
                       (f"45000{i}", f"Test Hospital {i}", city, city.lower(), f"test-{i}"))
            file = 0 if i == 4 else i  # the fifth listing posts the first one's file
            db.execute("INSERT INTO price_list_files VALUES (?, ?, ?)", (f"45000{i}", f"https://example.org/{file}.csv", day))
            for code in CODES:
                db.execute("INSERT INTO price_list VALUES (?, ?, 9000, NULL, ?, NULL, NULL)", (f"45000{i}", code, 1000 * (i + 1)))
    city_prices.forget()
    yield TestClient(main.app)
    city_prices.forget()


def test_a_city_compares_each_price_file_once_and_waits_for_future_ones(client):
    found = city_prices.city("tx", "houston")
    lead = found["lead"]
    assert [h["cash"] for h in lead["hospitals"]] == [1000, 2000, 3000] and found["hospitals"] == 3
    assert city_prices.city("tx", "waco") is None  # one hospital has nothing to be compared with


def test_the_pages_show_the_range_its_sources_and_limits(client):
    page = client.get("/city-prices/tx/houston/")
    assert page.status_code == 200
    for text in ("What Houston hospitals charge for the same care", "$1,000", "$3,000", "https://example.org/1.csv", "Doctors often bill separately"):
        assert text in page.text
    assert "https://example.org/3.csv" not in page.text
    assert "/city-prices/tx/houston/" in client.get("/city-prices/").text
    assert client.get("/city-prices/tx/waco/").status_code == 404
    assert "/city-prices/tx/houston/" in client.get("/sitemap-core.xml").text
