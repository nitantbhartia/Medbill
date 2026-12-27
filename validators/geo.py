"""Geographic helpers for locality and benchmark region selection."""

import re

import local_rates
from db import get_db
from validators.zip_states import state_of_prefix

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
    """The ZIP code in an address: the last 5-digit number, because a street number can have five digits too."""
    found = re.findall(r"\b\d{5}\b", text or "")
    return found[-1] if found else None


# A mailbox is where payments go, not where anyone is treated.
MAIL_ADDRESS = re.compile(r"\bP\.?\s*O\.?\s*Box\b|\bremit|\block\s*box\b", re.I)


def service_zip(user_zip: str | None = None, provider_address: str | None = None, hospital_zip: str | None = None) -> str | None:
    """The ZIP code where care was given, which is the one Medicare prices by. Best evidence first: the hospital we matched
    the bill to, then the address printed on the bill, then the ZIP code the person gave. A mailbox is ignored. An address in
    another state than the person's ZIP code may be a billing office, or they may have been traveling. We can't tell which,
    so the answer is None and the national rate is used."""
    if hospital_zip:
        return hospital_zip[:5]
    given = extract_zip(user_zip)
    given = None if given == "00000" else given
    printed = None if MAIL_ADDRESS.search(provider_address or "") else extract_zip(provider_address)
    if given and printed and state_of_zip(given) != state_of_zip(printed):
        return None
    return printed or given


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


def get_medicare_locality(user_zip: str | None = None, provider_address: str | None = None, hospital_zip: str | None = None) -> str:
    """The Medicare locality where care was given (see service_zip), from CMS's ZIP code file. "0000000" is national."""
    locality = local_rates.locality_of(service_zip(user_zip, provider_address, hospital_zip))
    if locality:
        return locality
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
    return state_of_prefix(clean)  # no hospital has this exact ZIP, as in most downtowns
