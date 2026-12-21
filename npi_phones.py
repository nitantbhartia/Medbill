"""Phone numbers for hospitals listed by NPI (from the price-transparency data, which has no phone column).

The CMS NPI Registry is public. Each daily run fills a batch, so the whole list fills over a few days without leaning on
the registry. A hospital the registry has no number for isn't asked again for a month."""

from __future__ import annotations

import json
import logging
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


def location_phone(result: dict) -> str | None:
    """The practice location's phone; the mailing address's only when there is no location phone."""
    by_purpose = {a.get("address_purpose"): a for a in result.get("addresses") or []}
    for purpose in ("LOCATION", "MAILING"):
        phone = format_phone((by_purpose.get(purpose) or {}).get("telephone_number"))
        if phone:
            return phone
    return None


def _lookup(npi: str) -> str | None:
    url = REGISTRY + "?" + urllib.parse.urlencode({"version": "2.1", "number": npi})
    request = urllib.request.Request(url, headers={"User-Agent": config.PRICE_FILE_USER_AGENT})
    with urllib.request.urlopen(request, timeout=20) as response:
        results = json.loads(response.read().decode("utf-8")).get("results") or []
    return location_phone(results[0]) if results else None


def backfill(limit: int | None = None, lookup=_lookup, pause: float = 0.25) -> dict:
    limit = limit or config.NPI_PHONE_BATCH
    with get_db() as db:
        rows = db.execute(
            "SELECT facility_id FROM hospitals WHERE (phone IS NULL OR phone = '') AND length(facility_id) = 10 "
            "AND facility_id NOT GLOB '*[^0-9]*' "
            "AND (phone_checked_at IS NULL OR phone_checked_at < datetime('now', '-30 days')) "
            "ORDER BY phone_checked_at IS NOT NULL, facility_id LIMIT ?", (limit,)).fetchall()
    found = checked = 0
    for row in rows:
        try:
            phone = lookup(row["facility_id"])
        except Exception:
            log.warning("NPI registry lookup failed for %s", row["facility_id"], exc_info=True)
            break  # the registry is down or refusing: stop, and try again tomorrow
        checked += 1
        found += bool(phone)
        with get_db() as db:
            db.execute("UPDATE hospitals SET phone = COALESCE(?, phone), phone_checked_at = CURRENT_TIMESTAMP WHERE facility_id = ?",
                       (phone, row["facility_id"]))
        if pause:
            time.sleep(pause)
    return {"checked": checked, "found": found}
