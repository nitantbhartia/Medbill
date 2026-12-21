"""Corrections to hospital listings from an official source, one row each in data/published/hospital_corrections.csv:
a phone the price files and the NPI registry don't have, an address that moved, a name the price file cut short, or the
date a hospital closed. Every row names its source."""

from __future__ import annotations

import csv
import functools
import os
from datetime import date

import config
from db import get_db

FILE = os.path.join(config.PUBLISHED_DATA_DIR, "hospital_corrections.csv")


@functools.lru_cache(maxsize=1)
def corrections() -> dict[str, dict]:
    try:
        with open(FILE, newline="", encoding="utf-8") as f:
            return {row["facility_id"]: {k: (v or "").strip() for k, v in row.items()} for row in csv.DictReader(f) if row.get("facility_id")}
    except FileNotFoundError:
        return {}


def for_facility(facility_id: str | None) -> dict | None:
    row = corrections().get(facility_id or "")
    if not row:
        return None
    closed = row.get("closed_on")
    return {**row, "closed_on": date.fromisoformat(closed) if closed else None}


def closed_ids() -> set[str]:
    return {facility_id for facility_id, row in corrections().items() if row.get("closed_on")}


def apply() -> int:
    """Write the corrections into the hospitals table. Run again after every reload of the price data, which would
    otherwise bring back the old values; a phone is only filled where the listing has none. A closed hospital's
    phone is cleared, so no page, search snippet or lookup offers a dead line."""
    changed = 0
    with get_db() as db:
        for facility_id in closed_ids():
            changed += db.execute("UPDATE hospitals SET phone = NULL WHERE facility_id = ? AND COALESCE(phone, '') != ''",
                                  (facility_id,)).rowcount
        for facility_id, row in corrections().items():
            if row.get("closed_on"):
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
