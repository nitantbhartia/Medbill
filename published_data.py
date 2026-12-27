"""Loads the data files shipped in data/published, each once per version.

hospital_prices.csv.gz  list prices copied from hospitals' own standard-charges files, one clear price per procedure
price_lists.csv.gz      the same hospitals' full lists, about 460 procedures (loaded by price_list.py)
withdrawn_prices.csv.gz hospitals whose earlier prices turned out to be another hospital's, so they come off the site
hospital_details.csv.gz exact map positions and facts from the federal hospital directory, and which of our pages are the same hospital
assistance_filings.csv.gz what each nonprofit hospital told the IRS its free-care limits are (see assistance_filings_README.md)
zip_locations.csv.gz    ZIP code centers from the US Census Bureau's 2024 ZCTA gazetteer

Both are prepared offline: hospitals' files run to hundreds of megabytes each, too much for the web server to read."""

from __future__ import annotations

import csv
import gzip
import json
import logging
import os
from collections import defaultdict
from functools import lru_cache

import config
from assistance_policies import IRS_SOURCE
from db import get_db
from hospital_etl import get_latest_opps_rate, upsert_facility_procedure_price
from hospital_seo import (
    generate_and_save_hospital_content,
    log_refresh,
    recompute_billing_metrics,
    recompute_facility_billing_metrics,
)

log = logging.getLogger(__name__)

<<<<<<< HEAD
PRICES_SOURCE = "published_hospital_prices_2026_12o"  # o: 21 more hospitals
=======
PRICES_SOURCE = "published_hospital_prices_2026_12o"  # o: 21 more hospitals
>>>>>>> overnight-prices
DETAILS_SOURCE = "hospital_details_2026_12e"
SAVED_AS = {"updated_on": "source_updated_on"}  # the file's column names that differ from the table's
ASSISTANCE_SOURCE = "irs_schedule_h_2026_12a"
ZIP_SOURCE = "zip_locations_census_2024"


def _rows(name: str):
    """One row at a time: the big files would not fit comfortably in the server's memory."""
    with gzip.open(os.path.join(config.PUBLISHED_DATA_DIR, name), "rt", newline="", encoding="utf-8") as f:
        yield from csv.DictReader(f)


def _read(name: str) -> list[dict]:
    return list(_rows(name))


def _done(source: str) -> bool:
    with get_db() as db:
        return db.execute("SELECT 1 FROM data_refresh_log WHERE source = ? AND status = 'success' LIMIT 1", (source,)).fetchone() is not None


def load_zip_locations_once() -> int | None:
    """ZIP centers for the distance search, and a ZIP-center position for hospitals that have none of their own."""
    if _done(ZIP_SOURCE):
        return None
    rows = [(r["ZIP"], float(r["LAT"]), float(r["LON"])) for r in _read("zip_locations.csv.gz")]
    with get_db() as db:
        db.executemany("INSERT INTO zip_latlon (zip, lat, lon) VALUES (?, ?, ?) "
                       "ON CONFLICT(zip) DO UPDATE SET lat = excluded.lat, lon = excluded.lon", rows)
        placed = 0
        for table in ("hospitals", "facilities"):
            placed += db.execute(
                f"UPDATE {table} SET lat = (SELECT lat FROM zip_latlon z WHERE z.zip = substr({table}.zip, 1, 5)), "
                f"lon = (SELECT lon FROM zip_latlon z WHERE z.zip = substr({table}.zip, 1, 5)) "
                f"WHERE (lat IS NULL OR lon IS NULL) AND substr(zip, 1, 5) IN (SELECT zip FROM zip_latlon)").rowcount
    log_refresh(ZIP_SOURCE, len(rows), "success", f"facility positions filled={placed}")
    log.warning("ZIP locations loaded: %s ZIPs, %s facility positions filled from their ZIP", len(rows), placed)
    return len(rows)


def load_hospital_details_once() -> dict | None:
    """Exact map positions and website, for hospitals the federal directory has, and pages that are the same hospital."""
    if _done(DETAILS_SOURCE):
        return None
    rows = _read("hospital_details.csv.gz")
    with get_db() as db:
        ids = {f"{r['state_slug']}/{r['city_slug']}/{r['slug']}": r["facility_id"]
               for r in db.execute("SELECT facility_id, state_slug, city_slug, slug FROM hospitals")}
        placed = [(float(r["lat"]), float(r["lon"]), ids[r["hospital"]]) for r in rows if r["lat"] and r["hospital"] in ids]
        for table in ("hospitals", "facilities"):
            db.executemany(f"UPDATE {table} SET lat = ?, lon = ? WHERE facility_id = ?", placed)
        db.executemany("UPDATE hospitals SET bed_count = COALESCE(bed_count, ?) WHERE facility_id = ?",
                       [(int(r["beds"]), ids[r["hospital"]]) for r in rows if r["beds"] and r["hospital"] in ids])
        same = [(ids[r["hospital"]], r["same_as"]) for r in rows if r["same_as"] and r["hospital"] in ids and r["same_as"] in ids]
        db.execute("DELETE FROM hospital_duplicates")
        db.executemany("INSERT INTO hospital_duplicates (facility_id, same_as) VALUES (?, ?)", same)
    result = {"placed": len(placed), "duplicates": len(same)}
    log_refresh(DETAILS_SOURCE, len(placed), "success", json.dumps(result))
    log.warning("Hospital details loaded: %s", json.dumps(result))
    return result


def load_assistance_filings_once() -> int | None:
    """Each hospital's free-care limits from its newest IRS Schedule H, beside the policies read from California's files."""
    if _done(ASSISTANCE_SOURCE):
        return None
    with get_db() as db:
        found = {f"{r['state_slug']}/{r['city_slug']}/{r['slug']}": r for r in db.execute(
            "SELECT facility_id, name, city, zip, state_slug, city_slug, slug FROM hospitals")}
        rows = [(found[r["hospital"]], r) for r in _rows("assistance_filings.csv.gz") if r["hospital"] in found]
        db.execute("DELETE FROM hospital_assistance_policies WHERE source = ?", (IRS_SOURCE,))
        db.executemany(
            "INSERT INTO hospital_assistance_policies (facility_id, hospital_name, city, zip, source, source_url, document_sha256, effective_date, "
            "free_care_max_fpl, discount_max_fpl, application_form_url, evidence) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            [(h["facility_id"], h["name"], h["city"], h["zip"], IRS_SOURCE, r["policy_url"], r["object_id"], r["period_end"],
              r["free_fpl"] or None, r["discount_fpl"] or None, r["application_url"] or None,
              json.dumps({k: r[k] for k in ("tax_year", "filer", "ein", "object_id", "looks_at")})) for h, r in rows])
    log_refresh(ASSISTANCE_SOURCE, len(rows), "success")
    log.warning("IRS assistance filings loaded for %s hospitals", len(rows))
    return len(rows)


def same_hospital_path(state_slug: str, city_slug: str, slug: str) -> str | None:
    """Where to send a page that is the same hospital as another one."""
    with get_db() as db:
        row = db.execute("SELECT d.same_as FROM hospital_duplicates d JOIN hospitals h ON h.facility_id = d.facility_id "
                         "WHERE h.state_slug = ? AND h.city_slug = ? AND h.slug = ?", (state_slug, city_slug, slug)).fetchone()
    if not row:
        return None
    return f"/hospitals/{row['same_as']}/" if row["same_as"] else f"/hospitals/{state_slug}/"  # not a hospital after all: its state's list


def _drop_replaced_prices(facility_id: str, source_urls: set[str]) -> None:
    """Keep only the prices that came from these files. With none given, every price that came from a file goes."""
    marks = ", ".join("?" * len(source_urls))
    with get_db() as db:
        old = [r["cpt_code"] for r in db.execute(
            f"SELECT cpt_code FROM hospital_prices WHERE facility_id = ? AND data_year = ? AND source_url IS NOT NULL AND source_url NOT IN ({marks})",
            (facility_id, config.PUBLISHED_PRICES_YEAR, *source_urls))]
        for code in old:
            for table in ("hospital_prices", "procedure_prices"):
                db.execute(f"DELETE FROM {table} WHERE facility_id = ? AND cpt_code = ? AND data_year = ?", (facility_id, code, config.PUBLISHED_PRICES_YEAR))
            db.execute("DELETE FROM hospital_procedure_prices WHERE facility_id = ? AND cpt_code = ?", (facility_id, code))


def _unchanged(facility_id: str, prices: list[dict], medicare_rate) -> bool:
    """Every price is already saved as published, so writing it again would only slow the load down. A hospital with a price
    set aside is always written again, because the regrade decides afresh."""
    with get_db() as db:
        saved = {r["cpt_code"]: r for r in db.execute(
            "SELECT * FROM hospital_prices WHERE facility_id = ? AND data_year = ? AND source_url IS NOT NULL", (facility_id, config.PUBLISHED_PRICES_YEAR))}
    if saved.keys() != {p["cpt_code"] for p in prices} or any(r["set_aside_gross"] or r["set_aside_cash"] for r in saved.values()):
        return False
    if any(_number(r["medicare_rate"]) != _number(medicare_rate(code)) for code, r in saved.items()):
        return False  # Medicare's rate moved, so the comparison has to be worked out again
    same = lambda old, new: str(old or "") == new or (_number(new) is not None and _number(new) == _number(old))
    # A blank insurer rate keeps the one we have. A blank list or cash price means the hospital took it down.
    return all(same(saved[p["cpt_code"]][SAVED_AS.get(key, key)], value) for p in prices for key, value in p.items()
               if key != "hospital" and (value or key in ("gross_charge", "cash_price")))


def _number(value) -> float | None:
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def load_hospital_prices_once() -> dict | None:
    """Save each hospital's published prices, then regrade. A hospital is found by its page address on this site."""
    if _done(PRICES_SOURCE):
        return None
    by_hospital = defaultdict(list)
    for row in _read("hospital_prices.csv.gz"):
        by_hospital[row["hospital"]].append(row)
    with get_db() as db:
        ids = {f"{r['state_slug']}/{r['city_slug']}/{r['slug']}": r["facility_id"]
               for r in db.execute("SELECT facility_id, state_slug, city_slug, slug FROM hospitals")}
    loaded, unknown, unchanged = set(), [], 0
    medicare_rate = lru_cache(maxsize=None)(get_latest_opps_rate)
    for hospital, prices in by_hospital.items():
        facility_id = ids.get(hospital)
        if not facility_id:
            unknown.append(hospital)
            continue
        if _unchanged(facility_id, prices, medicare_rate):
            unchanged += 1
            continue
        with get_db() as db:
            negotiated = {r["cpt_code"]: dict(r) for r in db.execute(
                "SELECT cpt_code, min_negotiated_rate, max_negotiated_rate, avg_negotiated_rate FROM hospital_prices "
                "WHERE facility_id = ? AND data_year = ?", (facility_id, config.PUBLISHED_PRICES_YEAR))}
        for p in prices:
            upsert_facility_procedure_price(facility_id, {**negotiated.get(p["cpt_code"], {}), **{k: v for k, v in p.items() if v}, "cpt_modifier": None},
                                            "hospital", data_year=config.PUBLISHED_PRICES_YEAR)
            with get_db() as db:
                db.execute("UPDATE hospital_prices SET source_url = ?, source_updated_on = ? WHERE facility_id = ? AND cpt_code = ? AND data_year = ?",
                           (p["source_url"], p["updated_on"], facility_id, p["cpt_code"], config.PUBLISHED_PRICES_YEAR))
        _drop_replaced_prices(facility_id, {p["source_url"] for p in prices})
        loaded.add(facility_id)
    withdrawn = {ids[h] for h in (r["hospital"] for r in _read("withdrawn_prices.csv.gz")) if h in ids and h not in by_hospital}
    for facility_id in withdrawn:
        _drop_replaced_prices(facility_id, set())
    recompute_billing_metrics()
    recompute_facility_billing_metrics()
    generate_and_save_hospital_content(only_facility_ids=loaded | withdrawn)
    result = {"hospitals": len(loaded) + unchanged, "changed": len(loaded), "prices": sum(map(len, by_hospital.values())), "withdrawn": len(withdrawn), "unknown": unknown}
    log_refresh(PRICES_SOURCE, len(loaded) + unchanged, "success", json.dumps(result))
    log.warning("Published hospital prices loaded: %s", json.dumps(result))
    return result
