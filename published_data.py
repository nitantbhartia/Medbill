"""Loads the data files shipped in data/published, each once per version.

hospital_prices.csv.gz  list prices copied from hospitals' own standard-charges files, one clear price per procedure
zip_locations.csv.gz    ZIP code centers from the US Census Bureau's 2024 ZCTA gazetteer

Both are prepared offline: hospitals' files run to hundreds of megabytes each, too much for the web server to read."""

from __future__ import annotations

import csv
import gzip
import json
import logging
import os
from collections import defaultdict

import config
from db import get_db
from hospital_etl import upsert_facility_procedure_price
from hospital_seo import (
    generate_and_save_hospital_content,
    log_refresh,
    recompute_billing_metrics,
    recompute_facility_billing_metrics,
)

log = logging.getLogger(__name__)

PRICES_SOURCE = "published_hospital_prices_2026_12b"  # b: big systems in NYC, Dallas, Atlanta and Florida added
ZIP_SOURCE = "zip_locations_census_2024"


def _read(name: str) -> list[dict]:
    with gzip.open(os.path.join(config.PUBLISHED_DATA_DIR, name), "rt", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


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
    loaded, unknown = set(), []
    for hospital, prices in by_hospital.items():
        facility_id = ids.get(hospital)
        if not facility_id:
            unknown.append(hospital)
            continue
        with get_db() as db:
            negotiated = {r["cpt_code"]: dict(r) for r in db.execute(
                "SELECT cpt_code, min_negotiated_rate, max_negotiated_rate, avg_negotiated_rate FROM hospital_prices "
                "WHERE facility_id = ? AND data_year = ?", (facility_id, config.PUBLISHED_PRICES_YEAR))}
        for p in prices:
            upsert_facility_procedure_price(facility_id, {**negotiated.get(p["cpt_code"], {}), **p, "cash_price": p["cash_price"] or None, "cpt_modifier": None},
                                            "hospital", data_year=config.PUBLISHED_PRICES_YEAR)
            with get_db() as db:
                db.execute("UPDATE hospital_prices SET source_url = ?, source_updated_on = ? WHERE facility_id = ? AND cpt_code = ? AND data_year = ?",
                           (p["source_url"], p["updated_on"], facility_id, p["cpt_code"], config.PUBLISHED_PRICES_YEAR))
        loaded.add(facility_id)
    recompute_billing_metrics()
    recompute_facility_billing_metrics()
    generate_and_save_hospital_content(only_facility_ids=loaded)
    result = {"hospitals": len(loaded), "prices": sum(map(len, by_hospital.values())), "unknown": unknown}
    log_refresh(PRICES_SOURCE, len(loaded), "success", json.dumps(result))
    log.warning("Published hospital prices loaded: %s", json.dumps(result))
    return result
