"""Posted surgery prices that are really a surgeon's fee must not show up as a hospital's price."""

from tests.test_hospital_pages import client  # noqa: F401  (sets up app + in-memory DB)

import pytest

import db as _db
from db import get_db
from hospital_etl import rebenchmark_hospital_prices, upsert_hospital_price
from hospital_seo import recompute_benchmarks, upsert_hospital_row
from price_screen import screen_prices

RATES = {"27447": 13116.76, "27130": 13116.76, "47562": 6176.47, "45378": 950.1, "20610": 224.0, "70553": 356.43, "93005": 60.0}


@pytest.fixture(autouse=True)
def fresh():
    _db._connection = None
    _db.init_db()
    with get_db() as db:
        for code, rate in RATES.items():
            db.execute("INSERT OR REPLACE INTO hospital_opps_rates (cpt_code, national_payment_rate, effective_year) VALUES (?, ?, 2026)", (code, rate))


def hospital(facility_id, **prices):
    upsert_hospital_row({"facility_id": facility_id, "name": f"Hospital {facility_id}", "city": "Tampa", "state": "FL",
                         "state_slug": "fl", "city_slug": "tampa", "slug": f"h-{facility_id}"})
    for code, gross in prices.items():
        upsert_hospital_price(facility_id, {"cpt_code": code[1:], "gross_charge": gross, "cash_price": gross / 2}, data_year=2026)


def shown(facility_id):
    with get_db() as db:
        return {r["cpt_code"]: r["gross_charge"] for r in db.execute(
            "SELECT cpt_code, gross_charge FROM hospital_prices WHERE facility_id = ? AND gross_charge IS NOT NULL", (facility_id,))}


def test_a_list_of_surgeons_fees_is_set_aside_but_the_hospitals_own_prices_stay():
    hospital("100001", c27447=4332, c27130=4338, c47562=2149, c45378=1004, c20610=1700, c70553=8424)
    assert screen_prices() == 4
    assert shown("100001") == {"20610": 1700, "70553": 8424}


def test_one_odd_price_does_not_take_the_others_with_it():
    hospital("100002", c27447=4332, c27130=52000, c47562=21000, c45378=1004)
    screen_prices()
    assert set(shown("100002")) == {"27130", "47562", "45378"}


def test_low_prices_that_are_not_surgery_stay():
    hospital("100003", c93005=30, c70553=200)
    assert screen_prices() == 0 and len(shown("100003")) == 2


def test_nothing_is_lost_and_repeating_it_changes_nothing():
    hospital("100004", c27447=4332)
    assert screen_prices() == screen_prices() == 1
    with get_db() as db:
        row = db.execute("SELECT * FROM hospital_prices WHERE facility_id = '100004'").fetchone()
        assert (row["set_aside_gross"], row["set_aside_cash"], row["cash_price"], row["markup_vs_medicare"]) == (4332, 2166, None, None)
        db.execute("UPDATE hospital_opps_rates SET national_payment_rate = 2000 WHERE cpt_code = '27447'")
    rebenchmark_hospital_prices()
    assert screen_prices() == 0
    with get_db() as db:
        row = db.execute("SELECT * FROM hospital_prices WHERE facility_id = '100004'").fetchone()
    assert (row["gross_charge"], row["cash_price"], row["set_aside_gross"], round(row["markup_vs_medicare"], 2)) == (4332, 2166, None, 2.17)


def test_a_new_file_replaces_a_set_aside_price():
    hospital("100005", c27447=4332)
    screen_prices()
    upsert_hospital_price("100005", {"cpt_code": "27447", "gross_charge": 61000}, data_year=2026)
    assert screen_prices() == 0 and shown("100005") == {"27447": 61000}


def test_a_restart_does_not_bring_it_back():
    hospital("100006", c27447=4332)
    recompute_benchmarks()
    _db.init_db()
    assert shown("100006") == {}


def test_its_page_sends_people_to_the_hospital_and_search_skips_it():
    hospital("100007", c27447=4332)
    hospital("100008", c27447=33917)
    recompute_benchmarks()
    gone = client.get("/hospitals/fl/tampa/h-100007/27447/", follow_redirects=False)
    assert gone.status_code == 302 and gone.headers["location"].endswith("/hospitals/fl/tampa/h-100007/")
    kept = client.get("/hospitals/fl/tampa/h-100008/27447/")
    assert kept.status_code == 200 and "4,332" not in kept.text


def test_a_hospital_left_with_a_few_scans_gets_no_grade():
    """Its remaining prices are real, but scans carry higher markups, so a grade from them would be unfair."""
    from hospital_seo import recompute_billing_metrics, recompute_facility_billing_metrics
    with get_db() as db:
        for code in ("70551", "70552", "72148", "72141", "72146"):
            db.execute("INSERT OR REPLACE INTO hospital_opps_rates (cpt_code, national_payment_rate, effective_year) VALUES (?, 240, 2026)", (code,))
        for code in ("22551", "22630", "23472", "44970"):
            db.execute("INSERT OR REPLACE INTO hospital_opps_rates (cpt_code, national_payment_rate, effective_year) VALUES (?, 15000, 2026)", (code,))
    scans = dict(c70551=6000, c70552=6000, c72148=6000, c72141=6000, c72146=6000)
    hospital("100009", c27447=4332, c27130=4338, c22551=5577, c22630=5146, c23472=4636, c44970=1955, **scans)
    hospital("100010", **scans)
    recompute_billing_metrics()
    recompute_facility_billing_metrics()
    with get_db() as db:
        grades = {r["facility_id"]: (r["billing_grade"], r["ungraded_reason"]) for r in db.execute("SELECT * FROM billing_metrics")}
    assert grades["100009"] == ("N/A", "mostly_surgeons_fees") and grades["100010"][0] == "F"
