"""Hospital data that was missing or malformed: phones for NPI-listed hospitals, ZIPs read as numbers."""

import db
import npi_phones
from db import get_db
from hospital_seo import normalize_zip, upsert_hospital_row


def _hospital(facility_id, phone=None, zip_code="33021", fresh=True):
    if fresh:
        with get_db() as conn:
            conn.execute("DELETE FROM hospitals WHERE facility_id = ?", (facility_id,))
    upsert_hospital_row({"facility_id": facility_id, "name": f"Test Hospital {facility_id}", "address": "1 Main St",
                         "city": "Hollywood", "state": "FL", "zip": zip_code, "phone": phone})


def test_registry_phone_prefers_the_practice_location():
    result = {"addresses": [{"address_purpose": "MAILING", "telephone_number": "727-000-1111"},
                            {"address_purpose": "LOCATION", "telephone_number": "727-834-4900"}]}
    assert npi_phones.location_phone(result) == "(727) 834-4900"
    assert npi_phones.location_phone({"addresses": [{"address_purpose": "LOCATION", "telephone_number": "555"}]}) is None
    assert npi_phones.format_phone("1-800-985-3059") == "(800) 985-3059"


def test_backfill_fills_npi_hospitals_once_and_leaves_known_phones():
    _hospital("1891741849")
    _hospital("1992759419")
    _hospital("1093769077", phone="(408) 259-5000")
    asked = []
    lookup = lambda npi: asked.append(npi) or ("727-834-4900" if npi == "1891741849" else None)  # noqa: E731
    npi_phones.backfill(limit=50, lookup=lambda n: npi_phones.format_phone(lookup(n)), pause=0)
    assert "1093769077" not in asked
    with get_db() as conn:
        phones = dict(conn.execute("SELECT facility_id, phone FROM hospitals WHERE facility_id IN ('1891741849', '1992759419')").fetchall())
    assert phones == {"1891741849": "(727) 834-4900", "1992759419": None}
    asked.clear()
    npi_phones.backfill(limit=50, lookup=lambda n: npi_phones.format_phone(lookup(n)), pause=0)
    assert "1992759419" not in asked  # the registry had nothing; not asked again this month


def test_reloading_a_hospital_without_a_phone_keeps_the_phone_we_found():
    _hospital("1508920356", phone="(262) 555-0101")
    _hospital("1508920356", phone=None, fresh=False)  # the next load of the price data, which has no phones
    with get_db() as conn:
        assert conn.execute("SELECT phone FROM hospitals WHERE facility_id = '1508920356'").fetchone()[0] == "(262) 555-0101"


def test_zips_read_as_numbers_or_missing_a_zero_are_written_properly():
    assert normalize_zip("34655.0") == "34655"
    assert normalize_zip("7030") == "07030"
    assert normalize_zip("346551808") == "34655-1808"
    assert normalize_zip("67206-1262") == "67206-1262"
    _hospital("1023051034", zip_code="80237.0")
    _hospital("1891741849")
    with get_db() as conn:
        conn.execute("UPDATE hospitals SET zip = '80237.0' WHERE facility_id = '1023051034'")
        conn.execute("UPDATE hospitals SET zip = '7030' WHERE facility_id = '1891741849'")
    db.init_db()
    with get_db() as conn:
        zips = dict(conn.execute("SELECT facility_id, zip FROM hospitals WHERE facility_id IN ('1023051034', '1891741849')").fetchall())
    assert zips == {"1023051034": "80237", "1891741849": "07030"}
