"""Public numbers about insurers and the state offices that help with appeals.

insurer_denials.csv comes from CMS's Transparency in Coverage public use file: what each HealthCare.gov insurer reported
about claims it denied and appeals it overturned. It covers marketplace plans only, so the app says so wherever it shows it.
state_help.csv lists each state's insurance regulator, its complaint page and how independent review works there.
Both are rebuilt by hand from the sources named in data/published/*_README.md.
"""

from __future__ import annotations

import csv
import re
from functools import lru_cache
from pathlib import Path

DATA = Path(__file__).parent / "data" / "published"
DENIALS = DATA / "insurer_denials.csv"
STATE_HELP = DATA / "state_help.csv"
SOURCE = "CMS Transparency in Coverage data for HealthCare.gov plans"
SOURCE_URL = "https://www.cms.gov/marketplace/resources/data/public-use-files"
MIN_CLAIMS = 1000  # fewer than this and a rate says little
FILLER = {"inc", "incorporated", "co", "company", "corp", "corporation", "llc", "of", "the", "and", "plan", "plans", "insurance",
          "health", "healthcare", "care", "services", "hmo", "ppo", "epo", "mutual", "group", "a", "dba", "inc."}


def _words(name: str | None) -> set[str]:
    return {word for word in re.sub(r"[^a-z0-9 ]", " ", (name or "").lower()).split() if word not in FILLER}


def _number(value: str | None) -> float | None:
    try:
        return float(value) if value not in (None, "") else None
    except ValueError:
        return None


@lru_cache(maxsize=1)
def _all_rows() -> tuple[dict, ...]:
    if not DENIALS.exists():
        return ()
    with DENIALS.open(newline="") as handle:
        return tuple(csv.DictReader(handle))


def rows_for_year(year: int) -> list[dict]:
    return [row for row in _all_rows() if row.get("year") == str(year)]


@lru_cache(maxsize=1)
def _rows() -> tuple[list[dict], int | None]:
    years = [int(row["year"]) for row in _all_rows() if (row.get("year") or "").isdigit()]
    latest = max(years) if years else None
    return (rows_for_year(latest) if latest else list(_all_rows())), latest


@lru_cache(maxsize=4)
def national_for(year: int) -> dict | None:
    """Every issuer's counts for the year pooled as published, suppressed cells counted as 0 (as KFF does)."""
    rows = rows_for_year(year)
    claims = sum(_number(row.get("in_network_claims")) or 0 for row in rows)
    denied = sum(_number(row.get("in_network_denied")) or 0 for row in rows)
    appealed = sum(_number(row.get("internal_appeals_filed")) or 0 for row in rows)
    overturned = sum(_number(row.get("internal_appeals_overturned")) or 0 for row in rows)
    if not claims:
        return None
    return {"year": year, "denial_rate": round(denied / claims, 4), "appeal_rate": round(appealed / denied, 4) if denied else None,
            "overturn_rate": round(overturned / appealed, 4) if appealed else None, "insurers": sum(1 for row in rows if _number(row.get("in_network_claims"))),
            "claims": int(claims), "denied": int(denied), "appeals_filed": int(appealed), "appeals_overturned": int(overturned)}


def national() -> dict | None:
    _, year = _rows()
    return national_for(year) if year else None


def _score(row: dict, words: set[str]) -> float:
    theirs = _words(row.get("issuer_name")) | _words(row.get("marketplace_brand"))
    return len(words & theirs) / len(words | theirs) if words and theirs else 0


def for_insurer(name: str | None, state: str | None) -> dict | None:
    """This insurer's marketplace numbers in its state, or None when we can't tell which insurer it is."""
    rows, year = _rows()
    words = _words(name)
    if not rows or not words:
        return None
    candidates = [row for row in rows if not state or row.get("state", "").upper() == state.upper()]
    scored = sorted(((round(_score(row, words), 3), row) for row in candidates), key=lambda pair: -pair[0])
    if not scored or scored[0][0] < 0.5 or (len(scored) > 1 and scored[1][0] == scored[0][0] and state is None):
        return None  # a tie across states means we don't know which one
    row = scored[0][1]
    claims, denied = _number(row.get("in_network_claims")), _number(row.get("in_network_denied"))
    appealed, overturned = _number(row.get("internal_appeals_filed")), _number(row.get("internal_appeals_overturned"))
    if not claims or claims < MIN_CLAIMS or denied is None or not row.get("in_network_denial_rate"):
        return None  # a blank rate with counts present was withheld in the data file as a likely reporting error
    rate = denied / claims
    overall = national()
    comparison = None
    if overall:
        comparison = "higher" if rate > overall["denial_rate"] * 1.15 else "lower" if rate < overall["denial_rate"] * 0.85 else "about the same"
    return {
        "insurer": row.get("marketplace_brand") or row.get("issuer_name"),
        "issuer_name": row.get("issuer_name"),
        "state": row.get("state"),
        "year": year,
        "in_network_claims": int(claims),
        "denial_rate": round(rate, 4),
        "appeals_filed": int(appealed) if appealed is not None else None,
        "appeals_overturned": int(overturned) if overturned is not None else None,
        "overturn_rate": round(overturned / appealed, 4) if appealed and overturned is not None and appealed >= 20 else None,
        "national_denial_rate": overall["denial_rate"] if overall else None,
        "comparison": comparison,
        "scope": "Its HealthCare.gov plans",
        "source": SOURCE,
        "source_url": SOURCE_URL,
    }


@lru_cache(maxsize=1)
def _states() -> dict[str, dict]:
    if not STATE_HELP.exists():
        return {}
    with STATE_HELP.open(newline="") as handle:
        return {row["state"].upper(): row for row in csv.DictReader(handle) if row.get("state")}


def state_help(state: str | None) -> dict | None:
    row = _states().get((state or "").upper())
    if not row:
        return None
    return {
        "state": row["state"].upper(),
        "regulator": row.get("regulator_name") or None,
        "phone": row.get("consumer_phone") or None,
        "complaint_url": row.get("complaint_url") or None,
        "external_review_url": row.get("external_review_url") or None,
        "external_review_process": REVIEW_PROCESS.get((row.get("external_review_process") or "").strip().lower()),
        "consumer_assistance": _other_helper(row.get("consumer_assistance_program")),
    }


REVIEW_PROCESS = {
    "state": "If your plan says no again, the state runs the independent review for plans it oversees.",
    "federal": "If your plan says no again, independent review here runs through the federal process on HealthCare.gov.",
}


def _other_helper(text: str | None) -> str | None:
    """A free helper that isn't the insurance office itself (CMS lists the office in many states; that adds nothing)."""
    text = " ".join((text or "").split())
    if not text or "CMS-listed CAP" in text:
        return None
    return f"Free one-on-one help: {text}."


def all_states() -> list[str]:
    return sorted(_states())
