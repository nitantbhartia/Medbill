"""A bill's charges against the cash prices the same hospital posts (the app's "Their own price")."""

import pytest
from fastapi.testclient import TestClient

import mobile_auth
import own_price
import report
from db import get_db
from main import app

client = TestClient(app)


def device():
    data = client.post("/api/m/device", json={"app_version": "2.0.0"}).json()["data"]
    return {"Authorization": f"Bearer {data['token']}"}


def item(line_id, code, charged, owed=None, units=1, description="Service"):
    return {"id": line_id, "cpt_code": code, "description": description, "date_of_service": "2026-11-02",
            "quantity": units, "charged_amount": charged, "patient_responsibility": owed}


POSTED = {
    "72148": {"cash_price": 753.25, "gross_charge": 3013.0, "min_negotiated_rate": 600.0, "data_year": 2026,
              "source_url": "https://example-hospital.org/standard-charges.json", "source_updated_on": "2026-07-01"},
    "99213": {"cash_price": 73.43, "gross_charge": 293.71, "min_negotiated_rate": None, "data_year": 2026,
              "source_url": None, "source_updated_on": None},
    "80053": {"cash_price": 40.0, "gross_charge": 150.0, "min_negotiated_rate": None, "data_year": 2025,
              "source_url": None, "source_updated_on": None},
    "85025": {"cash_price": 30.0, "gross_charge": 20.0, "min_negotiated_rate": None, "data_year": 2026,
              "source_url": None, "source_updated_on": None},
}


@pytest.fixture
def bill(monkeypatch):
    lines = [
        item(1, "72148", 2840.0, owed=2840.0, description="MRI lumbar spine without contrast"),
        item(2, "99213", 600.0, owed=0.0, description="Office visit"),  # insurance covered it: not the patient's to pay
        item(3, "80053", 120.0, owed=None, units=2, description="Metabolic panel"),  # no share shown: the charge
        item(4, "J1100", 90.0, owed=90.0),  # drug code: priced per dose, skipped
        item(5, "85025", 35.0, owed=35.0, description="Blood count"),  # $5 over: too small to count
        item(6, "99999", 500.0, owed=500.0),  # no posted price
        item(7, "85025", 400.0, owed=400.0, units=20),  # too many units to match
    ]
    monkeypatch.setattr(own_price, "get_bill_results", lambda bill_id: {"bill": {"provider_name": "Scripps Mercy", "zip_code": "92103"},
                                                                         "line_items": lines, "findings": []} if bill_id == 1 else None)
    monkeypatch.setattr(own_price, "find_hospital_match", lambda name, zip_code: {
        "facility_id": "050077", "name": "SCRIPPS MERCY HOSPITAL", "city": "SAN DIEGO", "state": "CA", "phone": "(619) 294-8111"})
    monkeypatch.setattr(own_price, "posted_price", lambda facility_id, code: dict(POSTED[code]) if code in POSTED else None)
    return lines


def test_each_line_against_the_hospitals_own_cash_price(bill):
    found = own_price.compare(1)
    assert found["hospital"]["facility_id"] == "050077"
    by_code = {(line["code"], line["units"]): line for line in found["lines"]}
    assert set(by_code) == {("72148", 1), ("80053", 2), ("85025", 1)}
    mri = by_code[("72148", 1)]
    assert (mri["asked"], mri["cash_price"], mri["gap"], mri["asked_is_owed"]) == (2840.0, 753.25, 2086.75, True)
    panel = by_code[("80053", 2)]
    assert (panel["asked"], panel["cash_price"], panel["list_price"], panel["gap"], panel["asked_is_owed"]) == (120.0, 80.0, 300.0, 40.0, False)
    assert by_code[("85025", 1)]["gap"] == 0.0
    assert by_code[("85025", 1)]["above_list"] is True, "charged $35 against a $20 posted list price"
    assert found["lines"][0]["code"] == "72148", "biggest gap first"
    assert (found["over"], found["asked_total"], found["cash_total"], found["savings"]) == (2, 2960.0, 833.25, 2126.75)
    assert found["source_url"] == "https://example-hospital.org/standard-charges.json"
    assert found["data_year"] == 2026


def test_no_matching_hospital_means_nothing_to_compare(bill, monkeypatch):
    monkeypatch.setattr(own_price, "find_hospital_match", lambda name, zip_code: None)
    found = own_price.compare(1)
    assert found["hospital"] is None and found["lines"] == [] and found["savings"] == 0.0
    assert own_price.compare(2) is None


def test_a_locked_bill_shows_the_totals_and_only_the_biggest_gap(bill):
    locked = own_price.view(1, unlocked=False)
    assert locked["locked"] is True and locked["hidden"] == 1
    assert [line["code"] for line in locked["lines"]] == ["72148"]
    assert locked["savings"] == 2126.75
    assert "line_id" not in locked["lines"][0]
    unlocked = own_price.view(1, unlocked=True)
    assert unlocked["hidden"] == 0 and len(unlocked["lines"]) == 3


def test_posted_price_prefers_a_row_with_a_cash_price_then_the_newest():
    with get_db() as db:
        db.execute("INSERT INTO hospitals (facility_id, name, city, state, zip, slug, state_slug, city_slug) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                   ("050077", "SCRIPPS MERCY HOSPITAL", "SAN DIEGO", "CA", "92103", "scripps-mercy", "ca", "san-diego"))
        rows = [("050077", "72148", 3100.0, None, 2026), ("050077", "72148", 3013.0, 753.25, 2025), ("050077", "72148", 2900.0, 700.0, 2024)]
        for facility, code, gross, cash, year in rows:
            db.execute("INSERT INTO hospital_prices (facility_id, cpt_code, gross_charge, cash_price, data_year) VALUES (?, ?, ?, ?, ?)",
                       (facility, code, gross, cash, year))
        db.execute("INSERT INTO procedure_prices (facility_id, cpt_code, gross_charge, cash_price, data_year) VALUES (?, ?, ?, ?, ?)",
                   ("050077", "99213", 293.71, 73.43, 2026))
    assert own_price.posted_price("050077", "72148")["cash_price"] == 753.25
    assert own_price.posted_price("050077", "72148")["data_year"] == 2025
    assert own_price.posted_price("050077", "99213")["cash_price"] == 73.43, "falls back to the other price table"
    assert own_price.posted_price("050077", "70450") is None


def test_the_route_needs_the_bills_device(bill, monkeypatch):
    assert client.get("/api/m/bills/1/own-prices").status_code == 401
    assert client.get("/api/m/bills/1/own-prices", headers=device()).status_code == 403
    monkeypatch.setattr(mobile_auth, "require_device_bill_access", lambda device_id, bill_id: None)
    monkeypatch.setattr(report, "is_unlocked", lambda bill_id: False)
    data = client.get("/api/m/bills/1/own-prices", headers=device()).json()["data"]
    assert data["locked"] is True and data["hidden"] == 1 and len(data["lines"]) == 1
    assert client.get("/api/m/bills/2/own-prices", headers=device()).status_code == 404


def add_list_price(db, facility_id="059901", code="70551", cash=700.0, updated_on="2026-06-01"):
    db.execute("INSERT OR REPLACE INTO price_list_files VALUES (?, 'https://example.org/prices.csv', ?)", (facility_id, updated_on))
    db.execute("INSERT OR REPLACE INTO price_list (facility_id, cpt_code, gross, gross_high, cash) VALUES (?, ?, 2000, 2200, ?)", (facility_id, code, cash))


@pytest.fixture
def full_list():
    def clean():
        with get_db() as db:
            for table in ("price_list", "price_list_files", "hospital_prices"):
                db.execute(f"DELETE FROM {table} WHERE facility_id = '059901'")
            db.execute("DELETE FROM hospitals WHERE facility_id = '059901'")
    clean()
    with get_db() as db:
        db.execute("INSERT INTO hospitals (facility_id, name, city, state, state_slug, city_slug, slug) VALUES ('059901', 'List Hospital', 'Reno', 'NV', 'nv', 'reno', 'list-hospital')")
    yield
    clean()


def test_the_full_price_list_fills_in_codes_the_small_table_lacks(full_list):
    with get_db() as db:
        add_list_price(db)
    found = own_price.posted_price("059901", "70551")
    assert (found["cash_price"], found["gross_charge"], found["data_year"]) == (700.0, 2200.0, 2026)
    assert (found["source_url"], found["source_updated_on"]) == ("https://example.org/prices.csv", "2026-06-01")
    assert own_price.posted_price("059901", "70552") is None


def test_a_price_we_set_aside_or_one_not_in_force_yet_is_not_quoted(full_list):
    with get_db() as db:
        add_list_price(db)
        db.execute("INSERT INTO hospital_prices (facility_id, cpt_code, data_year, set_aside_gross, set_aside_cash) VALUES ('059901', '70551', 2026, 2000, 700)")
        add_list_price(db, code="70552")
    assert not own_price.posted_price("059901", "70551")["cash_price"]
    assert own_price.posted_price("059901", "70552")["cash_price"] == 700.0
    with get_db() as db:
        add_list_price(db, code="70552", updated_on="2099-01-01")
    assert own_price.posted_price("059901", "70552") is None



def test_the_letter_names_each_higher_charge_and_the_totals(bill):
    text = own_price.letter(own_price.compare(1))
    assert "- 72148 MRI lumbar spine without contrast on November 2, 2026: I am asked to pay $2,840.00. Your posted cash price is $753.25." in text
    assert "- 80053 Metabolic panel (2 units) on November 2, 2026: I am asked to pay $120.00. Your posted cash price is $80.00." in text
    assert "$833.25 in place of $2,960.00" in text and "85025" not in text, "a line at the posted price isn't asked about"
