"""Phone numbers for hospitals listed by NPI (from the price-transparency data, which has no phone column).

The CMS NPI Registry is public. Each daily run fills a batch, so the whole list fills over a few days without leaning on
the registry. A hospital the registry has no number for isn't asked again for a month."""

from __future__ import annotations

import csv
import functools
import json
import logging
import os
import re
import time
import urllib.parse
import urllib.request

import config
from db import get_db

log = logging.getLogger(__name__)
REGISTRY = "https://npiregistry.cms.hhs.gov/api/"


def format_phone(raw: str | None) -> str | None:
    digits = re.sub(r"[^0-9]", "", raw or "")
    if len(digits) == 11 and digits.startswith("1"):
        digits = digits[1:]
    if len(digits) != 10 or digits[0] in "01":
        return None
    return f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"


VALID_ZIP = ("(COALESCE(zip, '') GLOB '[0-9][0-9][0-9][0-9][0-9]' "
             "OR COALESCE(zip, '') GLOB '[0-9][0-9][0-9][0-9][0-9]-[0-9][0-9][0-9][0-9]')")


def _location(result: dict) -> dict:
    return next((a for a in result.get("addresses") or [] if a.get("address_purpose") == "LOCATION"), None) or {}


def location_zip(result: dict) -> str | None:
    digits = "".join(c for c in _location(result).get("postal_code") or "" if c.isdigit())
    return digits[:5] if len(digits) >= 5 else None


def location_phone(result: dict) -> str | None:
    """The practice location's phone; the mailing address's only when there is no location phone."""
    by_purpose = {a.get("address_purpose"): a for a in result.get("addresses") or []}
    for purpose in ("LOCATION", "MAILING"):
        phone = format_phone((by_purpose.get(purpose) or {}).get("telephone_number"))
        if phone:
            return phone
    return None


def _lookup(npi: str) -> dict:
    url = REGISTRY + "?" + urllib.parse.urlencode({"version": "2.1", "number": npi})
    request = urllib.request.Request(url, headers={"User-Agent": config.PRICE_FILE_USER_AGENT})
    with urllib.request.urlopen(request, timeout=20) as response:
        results = json.loads(response.read().decode("utf-8")).get("results") or []
    if not results:
        return {}
    return {"phone": location_phone(results[0]), "zip": location_zip(results[0]), "state": (_location(results[0]).get("state") or "").upper()}


MATCHES_FILE = os.path.join(config.PUBLISHED_DATA_DIR, "hospital_npi_matches.csv")


@functools.lru_cache(maxsize=1)
def matched_npis() -> dict[str, str]:
    """Listings whose own NPI the registry no longer has (deactivated), each matched by hand to the hospital's current
    registry record at the same street address. The file says what each match was made on."""
    try:
        with open(MATCHES_FILE, newline="", encoding="utf-8") as f:
            return {row["facility_id"]: row["npi"] for row in csv.DictReader(f) if row.get("facility_id") and row.get("npi")}
    except FileNotFoundError:
        return {}


def backfill(limit: int | None = None, lookup=_lookup, pause: float = 0.25) -> dict:
    limit = limit or config.NPI_PHONE_BATCH
    matches = matched_npis()
    matched_ids = ",".join("?" * len(matches)) or "NULL"
    import hospital_corrections
    closed = sorted(hospital_corrections.closed_ids())  # a closed hospital's registry number is a dead line
    closed_ids = ",".join("?" * len(closed)) or "NULL"
    with get_db() as db:
        # A matched listing is asked again whenever it still has no phone, without the month's wait: the match is new.
        rows = db.execute(
            f"SELECT facility_id, state, zip, {VALID_ZIP} AS zip_ok FROM hospitals WHERE (phone IS NULL OR phone = '' OR NOT {VALID_ZIP}) "
            "AND length(facility_id) = 10 "
            "AND facility_id NOT GLOB '*[^0-9]*' "
            f"AND facility_id NOT IN ({closed_ids}) "
            f"AND (phone_checked_at IS NULL OR phone_checked_at < datetime('now', '-30 days') OR facility_id IN ({matched_ids})) "
            f"ORDER BY facility_id IN ({matched_ids}) DESC, phone_checked_at IS NOT NULL, facility_id LIMIT ?",
            (*closed, *matches, *matches, limit)).fetchall()
    found = checked = 0
    for row in rows:
        try:
            found_here = lookup(matches.get(row["facility_id"], row["facility_id"])) or {}
        except Exception:
            log.warning("NPI registry lookup failed for %s", row["facility_id"], exc_info=True)
            break  # the registry is down or refusing: stop, and try again tomorrow
        checked += 1
        phone = found_here.get("phone")
        found += bool(phone)
        # The registry's ZIP replaces ours when ours isn't a ZIP at all ("6701", blank), or when the registry puts the
        # hospital in the same state at a different ZIP (a typo like 85250 for 82520). A different state means the
        # listing itself is doubtful, so nothing is changed.
        registry_zip, same_state = found_here.get("zip"), found_here.get("state") == (row["state"] or "").upper()
        new_zip = registry_zip if registry_zip and (not row["zip_ok"] or (same_state and (row["zip"] or "")[:5] != registry_zip)) else None
        with get_db() as db:
            db.execute("UPDATE hospitals SET phone = COALESCE(?, phone), zip = COALESCE(?, zip), phone_checked_at = CURRENT_TIMESTAMP "
                       "WHERE facility_id = ?", (phone, new_zip, row["facility_id"]))
        if pause:
            time.sleep(pause)
    return {"checked": checked, "found": found}
