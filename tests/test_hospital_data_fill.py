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
    npi_phones.backfill(limit=50, lookup=lambda n: {"phone": npi_phones.format_phone(lookup(n))}, pause=0)
    assert "1093769077" not in asked
    with get_db() as conn:
        phones = dict(conn.execute("SELECT facility_id, phone FROM hospitals WHERE facility_id IN ('1891741849', '1992759419')").fetchall())
    assert phones == {"1891741849": "(727) 834-4900", "1992759419": None}
    asked.clear()
    npi_phones.backfill(limit=50, lookup=lambda n: {"phone": npi_phones.format_phone(lookup(n))}, pause=0)
    assert "1992759419" not in asked  # the registry had nothing; not asked again this month


def test_reloading_a_hospital_without_a_phone_keeps_the_phone_we_found():
    _hospital("1508920356", phone="(262) 555-0101")
    _hospital("1508920356", phone=None, fresh=False)  # the next load of the price data, which has no phones
    with get_db() as conn:
        assert conn.execute("SELECT phone FROM hospitals WHERE facility_id = '1508920356'").fetchone()[0] == "(262) 555-0101"


def test_zips_read_as_numbers_or_missing_a_zero_are_written_properly():
    assert normalize_zip("34655.0") == "34655"
    assert normalize_zip("7030", "NJ") == "07030"
    assert normalize_zip("6701", "AL") == "6701"  # lost a digit, not a zero: the registry pass fixes it
    assert normalize_zip("346551808") == "34655-1808"
    assert normalize_zip("67206-1262") == "67206-1262"
    _hospital("1023051034", zip_code="80237.0")
    _hospital("1891741849")
    _hospital("1871655993")
    with get_db() as conn:
        conn.execute("UPDATE hospitals SET zip = '80237.0' WHERE facility_id = '1023051034'")
        conn.execute("UPDATE hospitals SET zip = '7030', state = 'NJ' WHERE facility_id = '1891741849'")
        conn.execute("UPDATE hospitals SET zip = '06701', state = 'AL' WHERE facility_id = '1871655993'")  # padded by mistake
        conn.execute("UPDATE hospitals SET zip = '483822201' WHERE facility_id = '1023051034'")
    db.init_db()
    with get_db() as conn:
        zips = dict(conn.execute("SELECT facility_id, zip FROM hospitals WHERE facility_id IN ('1023051034', '1891741849', '1871655993')").fetchall())
    assert zips == {"1023051034": "48382-2201", "1891741849": "07030", "1871655993": "6701"}
    npi_phones.backfill(limit=50, lookup=lambda n: {"zip": "36701", "phone": None, "state": "AL"}, pause=0)
    with get_db() as conn:
        rows = dict(conn.execute("SELECT facility_id, zip FROM hospitals WHERE facility_id IN ('1023051034', '1871655993')").fetchall())
    assert rows == {"1023051034": "48382-2201", "1871655993": "36701"}  # only the broken ZIP is replaced


def test_a_well_formed_zip_in_the_wrong_place_is_corrected_only_when_the_registry_agrees_on_the_state():
    _hospital("1942396585", zip_code="85250")
    _hospital("1902123581", zip_code="57212")
    with get_db() as conn:
        conn.execute("UPDATE hospitals SET state = 'WY' WHERE facility_id = '1942396585'")
        conn.execute("UPDATE hospitals SET state = 'TX' WHERE facility_id = '1902123581'")
    registry = {"1942396585": {"zip": "82520", "state": "WY", "phone": "(307) 332-4420"},
                "1902123581": {"zip": "57212", "state": "SD", "phone": "(605) 983-3283"}}
    npi_phones.backfill(limit=50, lookup=lambda n: registry.get(n, {}), pause=0)
    with get_db() as conn:
        rows = {r[0]: (r[1], r[2]) for r in conn.execute(
            "SELECT facility_id, zip, phone FROM hospitals WHERE facility_id IN ('1942396585', '1902123581')").fetchall()}
    assert rows["1942396585"] == ("82520", "(307) 332-4420")
    assert rows["1902123581"][0] == "57212"


def test_the_phone_batch_runs_soon_after_start(monkeypatch):
    import daily_jobs
    calls = []
    ticks = iter(range(3))

    def fake_sleep(_):
        if next(ticks, None) is None:
            raise SystemExit
    monkeypatch.setattr(daily_jobs.time, "sleep", fake_sleep)
    monkeypatch.setattr(daily_jobs.mail_tracking, "retry_cancellations", lambda: None)
    monkeypatch.setattr(daily_jobs, "_hospital_phones", lambda: calls.append(1))
    try:
        daily_jobs._mail_loop()
    except SystemExit:
        pass
    assert calls == [1]  # the first tick, not after an hour, and only once


def test_a_deactivated_npi_is_looked_up_under_its_matched_npi(monkeypatch):
    _hospital("1447353941", zip_code="")
    with get_db() as conn:  # already asked this month under its own (deactivated) NPI
        conn.execute("UPDATE hospitals SET phone_checked_at = CURRENT_TIMESTAMP WHERE facility_id = '1447353941'")
    monkeypatch.setattr(npi_phones, "matched_npis", lambda: {"1447353941": "1184967523"})
    asked = []
    registry = {"1184967523": {"phone": "(205) 838-5286", "zip": "35121", "state": "FL"}}
    npi_phones.backfill(limit=50, lookup=lambda n: asked.append(n) or registry.get(n, {}), pause=0)
    assert asked[0] == "1184967523"
    with get_db() as conn:
        row = conn.execute("SELECT phone, zip FROM hospitals WHERE facility_id = '1447353941'").fetchone()
    assert tuple(row) == ("(205) 838-5286", "35121")


def test_the_published_matches_are_well_formed():
    import re
    npi_phones.matched_npis.cache_clear()
    matches = npi_phones.matched_npis()
    assert len(matches) >= 13
    assert all(re.fullmatch(r"\d{10}", k) and re.fullmatch(r"\d{10}", v) and k != v for k, v in matches.items())
