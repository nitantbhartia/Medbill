"""Corrections to hospital listings from an official source, one row each in data/published/hospital_corrections.csv:
a phone the price files and the NPI registry don't have, an address that moved, a name the price file cut short, or the
date a hospital closed. Every row names its source."""

from __future__ import annotations

import csv
import functools
import os
import time
from datetime import date

import config
from db import get_db

FILE = os.path.join(config.PUBLISHED_DATA_DIR, "hospital_corrections.csv")
# The same kind of row, but found by page address ("ma/boston/carney-hospital-boston"), from the December 2026 review of every
# listing against CMS and the NPI registry. `action`: fix, closed, same (another page is this hospital) or hide (not a hospital).
PAGE_FILE = os.path.join(config.PUBLISHED_DATA_DIR, "hospital_page_fixes.csv")
ADDED_FILE = os.path.join(config.PUBLISHED_DATA_DIR, "hospitals_added.csv")
# Exact points from the Census geocoder for hospitals whose own ZIP code is only for mail, so the ZIP map has no place for it.
POINTS_FILE = os.path.join(config.PUBLISHED_DATA_DIR, "hospital_map_points.csv")
DUMMY_PHONE_ENDING = "0000000"
_page_rows: dict = {"at": 0.0, "rows": {}}


def _rows(path: str) -> list[dict]:
    try:
        with open(path, newline="", encoding="utf-8") as f:
            return [{k: (v or "").strip() for k, v in row.items()} for row in csv.DictReader(f)]
    except FileNotFoundError:
        return []


@functools.lru_cache(maxsize=1)
def _by_facility() -> dict[str, dict]:
    return {row["facility_id"]: row for row in _rows(FILE) if row.get("facility_id")}


def _resolve_pages() -> dict[str, dict]:
    """Page rows by facility ID. The IDs come from the table, so this waits for it to fill."""
    wanted = {row["page"]: row for row in _rows(PAGE_FILE)}
    with get_db() as db:
        found = db.execute("SELECT facility_id, state_slug || '/' || city_slug || '/' || slug AS page FROM hospitals").fetchall()
    return {row["facility_id"]: {**wanted[row["page"]], "facility_id": row["facility_id"]} for row in found if row["page"] in wanted}


def corrections() -> dict[str, dict]:
    """Every correction by facility ID. Looked up for each name on a page, so the pages are matched at most every ten minutes."""
    if time.monotonic() - _page_rows["at"] > config.HOSPITAL_FIXES_SECONDS or not _page_rows["at"]:
        _page_rows.update(at=time.monotonic(), rows=_resolve_pages())
    merged = dict(_page_rows["rows"])
    for facility_id, row in _by_facility().items():  # a hospital can have a row in each file: the page review is newer, but its blanks don't count
        merged[facility_id] = {**row, **{k: v for k, v in merged.get(facility_id, {}).items() if v}}
    return merged


def for_facility(facility_id: str | None) -> dict | None:
    row = corrections().get(facility_id or "")
    if not row:
        return None
    closed = row.get("closed_on")
    return {**row, "closed_on": date.fromisoformat(closed) if closed else None}


def closed_ids() -> set[str]:
    return {facility_id for facility_id, row in corrections().items() if row.get("closed_on")}


def _place(db, facility_id: str, zip_code: str) -> None:
    db.execute("UPDATE hospitals SET lat = z.lat, lon = z.lon FROM zip_latlon z WHERE z.zip = ? AND hospitals.facility_id = ?", (zip_code, facility_id))


def _place_unmapped(db) -> int:
    """A hospital without a point never shows as "near you". Use its exact one, or the middle of its city's other hospitals."""
    points = {row["page"]: row for row in _rows(POINTS_FILE)}
    placed = 0
    for row in db.execute("SELECT facility_id, city, state, state_slug || '/' || city_slug || '/' || slug AS page FROM hospitals WHERE lat IS NULL").fetchall():
        point = points.get(row["page"]) or db.execute(
            "SELECT AVG(lat) AS lat, AVG(lon) AS lon FROM hospitals WHERE LOWER(city) = LOWER(?) AND state = ? AND lat IS NOT NULL", (row["city"], row["state"])).fetchone()
        if point["lat"] is not None:
            placed += db.execute("UPDATE hospitals SET lat = ?, lon = ? WHERE facility_id = ?", (float(point["lat"]), float(point["lon"]), row["facility_id"])).rowcount
    return placed


def _add_missing() -> int:
    """Hospitals in Medicare's current directory that the price data never had, the big cancer centers among them."""
    from hospital_seo import upsert_hospital_row
    with get_db() as db:
        known = {row["facility_id"] for row in db.execute("SELECT facility_id FROM hospitals")}
    if not known:
        return 0  # the directory itself hasn't loaded yet
    new = [row for row in _rows(ADDED_FILE) if row["facility_id"] not in known]
    for row in new:
        upsert_hospital_row(row)
    with get_db() as db:
        for row in new:
            _place(db, row["facility_id"], row["zip"])
    return len(new)


def _apply_pages() -> int:
    """Hide what isn't a hospital, send second pages on to the first, and overwrite details an official source contradicts."""
    changed = _add_missing()
    _page_rows.update(at=time.monotonic(), rows=_resolve_pages())
    with get_db() as db:
        for facility_id, row in _page_rows["rows"].items():
            if row["action"] in ("same", "hide"):
                changed += db.execute("INSERT INTO hospital_duplicates (facility_id, same_as) VALUES (?, ?) ON CONFLICT(facility_id) DO UPDATE "
                                      "SET same_as = excluded.same_as WHERE same_as != excluded.same_as", (facility_id, row["same_as"])).rowcount
            elif row["action"] == "fix":
                # "-" means the number we had is wrong and the right one couldn't be confirmed: better none than somebody else's
                new = {k: None if row[k] == "-" else row[k] for k in ("address", "zip", "phone", "hospital_type") if row[k]}
                if new:
                    changed += db.execute(f"UPDATE hospitals SET {', '.join(f'{k} = ?' for k in new)} WHERE facility_id = ? AND ({' OR '.join(f'{k} IS NOT ?' for k in new)})",
                                          (*new.values(), facility_id, *new.values())).rowcount
                if row["zip"]:
                    _place(db, facility_id, row["zip"])
        changed += _place_unmapped(db)
        changed += db.execute("UPDATE hospitals SET phone = NULL WHERE REPLACE(REPLACE(REPLACE(phone, '-', ''), ' ', ''), ')', '') LIKE ?",
                              (f"%{DUMMY_PHONE_ENDING}",)).rowcount
    return changed


def apply() -> int:
    """Write the corrections into the hospitals table. Run again after every reload of the price data, which would
    otherwise bring back the old values; a phone is only filled where the listing has none. A closed hospital's
    phone is cleared, so no page, search snippet or lookup offers a dead line."""
    changed = _apply_pages()
    with get_db() as db:
        closed = closed_ids()
        for facility_id in closed:
            changed += db.execute("UPDATE hospitals SET phone = NULL WHERE facility_id = ? AND COALESCE(phone, '') != ''",
                                  (facility_id,)).rowcount
        for facility_id, row in _by_facility().items():
            if facility_id in closed:
                continue
            cur = db.execute(
                "UPDATE hospitals SET name = COALESCE(NULLIF(?, ''), name), address = COALESCE(NULLIF(?, ''), address), "
                "zip = COALESCE(NULLIF(?, ''), zip), "
                "phone = CASE WHEN COALESCE(phone, '') = '' THEN NULLIF(?, '') ELSE phone END "
                "WHERE facility_id = ? AND (name IS NOT COALESCE(NULLIF(?, ''), name) OR address IS NOT COALESCE(NULLIF(?, ''), address) "
                "OR zip IS NOT COALESCE(NULLIF(?, ''), zip) OR (COALESCE(phone, '') = '' AND ? != ''))",
                (row["name"], row["address"], row["zip"], row["phone"], facility_id,
                 row["name"], row["address"], row["zip"], row["phone"]))
            changed += cur.rowcount
    return changed
