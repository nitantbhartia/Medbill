"""The free-care finder: what a hospital told the IRS its income limits are, and how to ask it for help.

Nonprofit hospitals report their limits on Form 990, Schedule H, Part V. They are kept with the other assistance policies
(assistance_policies.IRS_SOURCE). Income never reaches the server: the page gets the dollar limits and compares in the browser."""

from __future__ import annotations

import json

import config
from assistance_policies import IRS_SOURCE
from db import get_db
from debt_fighter import STATE_NAMES, get_fpl
from hospital_seo import _display_city, _display_name

PATH = "/free-care/"
FILING_LINK = "https://projects.propublica.org/nonprofits/organizations/{ein}"  # lists the filings by tax year
APPLICATION_PERIOD_LINK = "https://www.ecfr.gov/current/title-26/section-1.501(r)-1#p-1.501(r)-1(b)(3)"


def filing(facility_id: str | None) -> dict | None:
    """The limits this hospital reported in its newest IRS filing."""
    with get_db() as db:
        row = db.execute("SELECT free_care_max_fpl, discount_max_fpl, source_url, application_form_url, evidence FROM hospital_assistance_policies "
                         "WHERE facility_id = ? AND source = ? ORDER BY id DESC LIMIT 1", (facility_id, IRS_SOURCE)).fetchone()
    if not row:
        return None
    details = json.loads(row["evidence"])
    return {"free": row["free_care_max_fpl"], "discount": row["discount_max_fpl"], "policy_url": row["source_url"] or None,
            "application_url": row["application_form_url"], "tax_year": details["tax_year"], "filer": details["filer"],
            "looks_at": details["looks_at"].split(";") if details["looks_at"] else [], "filing_url": FILING_LINK.format(**details)}


def reported_limits(facility_id: str | None) -> dict | None:
    """For other pages: the reported limits as percentages of the poverty level, or None when we have none. Either limit can be None."""
    found = filing(facility_id)
    if not found or not (found["free"] or found["discount"]):
        return None
    with get_db() as db:
        row = db.execute("SELECT state_slug, city_slug, slug FROM listed_hospitals WHERE facility_id = ?", (facility_id,)).fetchone()
    if not row:
        return None
    return {"free_percent": found["free"], "discount_percent": found["discount"], "tax_year": found["tax_year"], "source_url": found["filing_url"],
            "page_url": f"{PATH}{row['state_slug']}/{row['city_slug']}/{row['slug']}/"}


def yearly_limits(found: dict | None, state: str | None) -> list[dict]:
    """The poverty guideline and this hospital's limits in dollars a year, for each household size on the page."""
    rows = []
    for size in range(1, config.FREE_CARE_HOUSEHOLD_SIZES + 1):
        guideline = get_fpl(size, state)
        rows.append({"size": size, "guideline": guideline,
                     **{key: guideline * found[key] // 100 if found and found[key] else None for key in ("free", "discount")}})
    return rows


def ownership_kind(ownership: str | None, is_nonprofit) -> str | None:
    """Who runs it decides whether it files: nonprofit, government or for_profit. None when we don't know."""
    text = (ownership or "").lower()
    if is_nonprofit or "voluntary" in text or "nonprofit" in text:
        return "nonprofit"
    if any(word in text for word in ("government", "veterans", "defense", "tribal")):
        return "government"
    return "for_profit" if any(word in text for word in ("proprietary", "for-profit", "physician")) else None


def check(facility_id: str, state: str | None, ownership: str | None, is_nonprofit) -> dict:
    """Everything the income check on a page needs."""
    found = filing(facility_id)
    return {"filing": found, "limits": yearly_limits(found, state), "year": config.FPL_YEAR, "kind": "puerto_rico" if state == "PR" else ownership_kind(ownership, is_nonprofit),
            "guideline_place": STATE_NAMES[state] if state in config.FPL_BY_STATE else None}


def hospital_at(state_slug: str, city_slug: str, slug: str) -> dict | None:
    with get_db() as db:
        row = db.execute("SELECT facility_id, name, city, state, phone, ownership, is_nonprofit, state_slug, city_slug, slug FROM listed_hospitals "
                         "WHERE state_slug = ? AND city_slug = ? AND slug = ?", (state_slug, city_slug, slug)).fetchone()
    if not row:
        return None
    return {**row, "name": _display_name(row["name"], row["facility_id"]), "city": _display_city(row["city"])}


def hospitals_covered() -> int:
    with get_db() as db:
        return db.execute("SELECT COUNT(DISTINCT facility_id) FROM hospital_assistance_policies WHERE source = ?", (IRS_SOURCE,)).fetchone()[0]
