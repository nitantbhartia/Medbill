"""Geographic helpers for locality and benchmark region selection."""

import re

from db import get_db

# Conservative fallback when no mapping exists in DB.
ZIP_DIGIT_TO_REGION = {
    "0": "northeast",
    "1": "northeast",
    "2": "southeast",
    "3": "southeast",
    "4": "midwest",
    "5": "midwest",
    "6": "midwest",
    "7": "southeast",
    "8": "west",
    "9": "west",
}


def extract_zip(text: str | None) -> str | None:
    """Extract a 5-digit ZIP code from free text."""
    if not text:
        return None
    match = re.search(r"\b(\d{5})\b", text)
    return match.group(1) if match else None


def _lookup_zip_mapping(zip_code: str | None) -> dict | None:
    """Lookup best zip prefix match: 5-digit, then 3-digit, then 1-digit."""
    if not zip_code:
        return None
    zip_code = str(zip_code).strip()
    if len(zip_code) < 1:
        return None

    prefixes = [zip_code[:5], zip_code[:3], zip_code[:1]]
    with get_db() as db:
        for prefix in prefixes:
            row = db.execute(
                "SELECT locality, state, region FROM zip_locality_map WHERE zip_prefix = ?",
                (prefix,),
            ).fetchone()
            if row:
                return dict(row)
    return None


def get_preferred_zip(user_zip: str | None = None, provider_address: str | None = None) -> str | None:
    """Prefer provider ZIP when available, then user ZIP."""
    return extract_zip(provider_address) or (str(user_zip).strip() if user_zip else None)


def get_medicare_locality(user_zip: str | None = None, provider_address: str | None = None) -> str:
    """Resolve Medicare locality using ZIP mapping, then legacy state lookup."""
    preferred_zip = get_preferred_zip(user_zip, provider_address)
    mapping = _lookup_zip_mapping(preferred_zip)
    if mapping and mapping.get("locality"):
        return mapping["locality"]

    # Legacy fallback for backwards compatibility.
    if user_zip:
        with get_db() as db:
            row = db.execute(
                "SELECT DISTINCT locality FROM medicare_rates "
                "WHERE state = (SELECT state FROM users WHERE zip_code = ? LIMIT 1) LIMIT 1",
                (user_zip,),
            ).fetchone()
            if row and row["locality"]:
                return row["locality"]

    return "0000000"


def get_region(user_zip: str | None = None, provider_address: str | None = None) -> str:
    """Resolve benchmark region from ZIP mapping with digit-based fallback."""
    preferred_zip = get_preferred_zip(user_zip, provider_address)
    mapping = _lookup_zip_mapping(preferred_zip)
    if mapping and mapping.get("region"):
        return mapping["region"]

    if not preferred_zip:
        return "national"
    return ZIP_DIGIT_TO_REGION.get(preferred_zip[0], "national")


def state_of_zip(zip_code: str | None) -> str | None:
    clean = (zip_code or "").strip()[:5]
    if len(clean) != 5 or not clean.isdigit():
        return None
    prefix = clean[:3]
    with get_db() as db:
        # Prefer explicit ZIP centroid mapping when available.
        row = db.execute(
            "SELECT state FROM zip_latlon WHERE zip = ? AND state IS NOT NULL AND trim(state) <> '' LIMIT 1",
            (clean,),
        ).fetchone()
        if row and row["state"]:
            return str(row["state"]).strip().upper()

        # Fallback to ZIP prefix -> state mapping used by locality benchmarks.
        row = db.execute(
            "SELECT state FROM zip_locality_map WHERE zip_prefix = ? AND state IS NOT NULL AND trim(state) <> '' LIMIT 1",
            (prefix,),
        ).fetchone()
        if row and row["state"]:
            return str(row["state"]).strip().upper()

        # Last resort: infer from facilities/hospitals that carry this exact ZIP.
        row = db.execute(
            """
            SELECT state, COUNT(*) AS cnt
            FROM (
                SELECT UPPER(state) AS state
                FROM facilities
                WHERE zip IS NOT NULL
                  AND substr(zip, 1, 5) = ?
                  AND state IS NOT NULL
                  AND trim(state) <> ''
                UNION ALL
                SELECT UPPER(state) AS state
                FROM hospitals
                WHERE zip IS NOT NULL
                  AND substr(zip, 1, 5) = ?
                  AND state IS NOT NULL
                  AND trim(state) <> ''
            ) s
            GROUP BY state
            ORDER BY cnt DESC, state ASC
            LIMIT 1
            """,
            (clean, clean),
        ).fetchone()
        if row and row["state"]:
            return str(row["state"]).strip().upper()

        # No hospital has this exact ZIP, as in most downtowns. ZIPs that share their first three digits are almost always
        # in one state; where the facilities we know disagree, say nothing rather than guess.
        states = db.execute(
            "SELECT DISTINCT UPPER(TRIM(state)) AS state FROM ("
            "SELECT state FROM facilities WHERE zip LIKE ? UNION SELECT state FROM hospitals WHERE zip LIKE ?"
            ") WHERE TRIM(COALESCE(state, '')) <> '' LIMIT 2",
            (prefix + "%", prefix + "%"),
        ).fetchall()
        if len(states) == 1:
            return states[0]["state"]
    return None
