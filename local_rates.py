"""Medicare rates for one place: doctor fees by locality, and ambulance fees by where the patient was picked up.

A locality is one of the 109 areas Medicare prices separately, written as CMS's contractor and locality numbers together
("0111205" is San Francisco). Doctor fees are worked out on request, the way CMS does it:
  (work x work index + practice expense x practice index + malpractice x malpractice index) x conversion factor
The files in data/published come from scripts/build_local_rates.py. Without them every lookup here returns None and callers
use the national rate, as before."""

from __future__ import annotations

import csv
import gzip
import logging
import os

import config
from db import get_db

log = logging.getLogger(__name__)

NATIONAL = "0000000"
VERSION = "local_medicare_rates_rvu26a_rvu27a_zip_nov2026"
TABLES = {  # table: its file. Columns are in the same order in both.
    "local_relative_values": "local_relative_values.csv.gz",
    "local_cost_indices": "local_cost_indices.csv.gz",
    "local_zip_codes": "local_zip_codes.csv.gz",
    "ambulance_fees": "ambulance_fees.csv.gz",
}


def load_once() -> dict | None:
    """Load the four files once per VERSION, all or nothing. Returns rows per table, or None if they were already loaded."""
    from hospital_seo import log_refresh

    with get_db() as db:
        if db.execute("SELECT 1 FROM data_refresh_log WHERE source = ? AND status = 'success' LIMIT 1", (VERSION,)).fetchone():
            return None
    rows = {}
    for table, name in TABLES.items():
        with gzip.open(os.path.join(config.PUBLISHED_DATA_DIR, name), "rt", newline="", encoding="utf-8") as f:
            rows[table] = [[cell or None for cell in row] for row in csv.reader(f)][1:]
    with get_db() as db:
        for table, values in rows.items():
            db.execute(f"DELETE FROM {table}")
            db.executemany(f"INSERT INTO {table} VALUES ({', '.join('?' * len(values[0]))})", values)
    loaded = {table: len(values) for table, values in rows.items()}
    log_refresh(VERSION, sum(loaded.values()), "success")
    log.warning("Local Medicare rates loaded: %s", loaded)
    return loaded


def locality_of(zip_code: str | None) -> str | None:
    """The ZIP code's locality, NATIONAL when CMS splits it between two, or None when CMS doesn't list it."""
    with get_db() as db:
        row = db.execute("SELECT locality FROM local_zip_codes WHERE zip = ?", ((zip_code or "").strip()[:5],)).fetchone()
    return row["locality"] if row else None


def doctor_rate(code: str, locality: str, year: int, setting: str, national_rate: float) -> float | None:
    """Medicare's local doctor fee. setting: "office" or "facility". None when the code has no relative values (lab tests and
    drugs have one national fee), or when they don't add up to the national rate we hold, so one CMS release is never
    mixed with another."""
    if locality == NATIONAL:
        return None
    with get_db() as db:
        row = db.execute(
            f"SELECT v.work AS work, v.{setting} AS practice, v.malpractice AS malpractice, v.conversion_factor AS factor, "
            "i.work AS work_index, i.practice AS practice_index, i.malpractice AS malpractice_index "
            "FROM local_relative_values v JOIN local_cost_indices i ON i.year = v.year AND i.locality = ? "
            "WHERE v.code = ? AND v.year = ?", (locality, code, year)).fetchone()
    if not row or abs((row["work"] + row["practice"] + row["malpractice"]) * row["factor"] - national_rate) > 0.02:
        return None
    return round((row["work"] * row["work_index"] + row["practice"] * row["practice_index"]
                  + row["malpractice"] * row["malpractice_index"]) * row["factor"], 2)


def ambulance_fee(code: str, zip_code: str | None, wanted_year: int, newest_year: int) -> dict | None:
    """What Medicare pays for this ambulance code when the patient is picked up in this ZIP code: {"rate", "first_miles_rate",
    "density", "year"}. first_miles_rate is the higher rate for rural ground miles 1 to 17, else None."""
    with get_db() as db:
        row = db.execute(
            "SELECT f.*, CASE WHEN f.year <= 2026 THEN z.density_2026 ELSE z.density_2027 END AS density "
            "FROM local_zip_codes z JOIN ambulance_fees f ON f.locality = z.locality AND f.code = ? AND f.year <= ? "
            "WHERE z.zip = ? ORDER BY ABS(f.year - ?) LIMIT 1", (code, newest_year, (zip_code or "").strip()[:5], wanted_year)).fetchone()
    if not row or not row["density"]:
        return None
    if row["density"] == "U":
        return {"rate": row["urban"], "first_miles_rate": None, "density": "urban", "year": row["year"]}
    super_rural = row["density"] == "B"
    first_miles = row["rural_miles_1_17"] if row["rural_miles_1_17"] and row["rural_miles_1_17"] > row["rural"] else None
    return {"rate": (row["super_rural"] if super_rural else None) or row["rural"], "first_miles_rate": first_miles,
            "density": "super-rural" if super_rural else "rural", "year": row["year"]}
