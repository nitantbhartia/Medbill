"""What each hospital in one city charges for the same services, for people who pay cash. Every figure is the hospital's own
posted cash price, with a link to its file, so a reader can check it."""

from __future__ import annotations

import statistics
from collections import defaultdict
from functools import lru_cache

import config
from db import get_db
from procedure_names import NAMES

PATH = "/city-prices/"
LEAD = "74177"  # the scan the page opens with: common, planned ahead, and posted by most hospitals


@lru_cache(maxsize=1)
def _cities() -> dict[str, dict]:
    from hospital_seo import _display_city, _display_name, state_display_name
    codes = config.CASH_REPORT_STATE_SERVICES
    with get_db() as db:
        rows = db.execute(
            "SELECT h.facility_id, h.name, h.city, h.state, h.state_slug, h.city_slug, h.slug, p.cpt_code, p.cash, p.gross, f.source_url, f.updated_on "
            "FROM price_list p JOIN listed_hospitals h ON h.facility_id = p.facility_id JOIN price_list_files f ON f.facility_id = p.facility_id "
            f"WHERE p.cash > 0 AND p.cash <= p.gross AND f.updated_on <= date('now') AND p.cpt_code IN ({','.join('?' * len(codes))}) "
            "ORDER BY h.facility_id", codes).fetchall()
    found: dict[str, dict] = defaultdict(lambda: defaultdict(dict))
    about = {}
    for r in rows:
        key = f"{r['state_slug']}/{r['city_slug']}"
        about.setdefault(key, {"city": _display_city(r["city"]), "state": state_display_name(r["state"]), "path": f"{PATH}{key}/"})
        # One file can serve several listings of the same hospital, so it counts once
        found[key][r["cpt_code"]].setdefault(r["source_url"], {
            "name": _display_name(r["name"], r["facility_id"]), "path": f"/hospitals/{key}/{r['slug']}/", "cash": r["cash"], "gross": r["gross"],
            "source_url": r["source_url"], "updated_on": r["updated_on"]})
    cities = {}
    for key, services in found.items():
        listed = []
        for code in codes:
            hospitals = sorted(services.get(code, {}).values(), key=lambda h: (h["cash"], h["name"]))
            if len(hospitals) >= config.CITY_PRICES_MIN_HOSPITALS:
                low, high = hospitals[0]["cash"], hospitals[-1]["cash"]
                listed.append({"code": code, "name": NAMES[code], "hospitals": hospitals, "low": low, "high": high, "times": high / low,
                               "typical": statistics.median(h["cash"] for h in hospitals)})
        if len(listed) >= config.CITY_PRICES_MIN_SERVICES:
            lead = next((s for s in listed if s["code"] == LEAD), None) or max(listed, key=lambda s: len(s["hospitals"]))
            cities[key] = {**about[key], "services": listed, "lead": lead, "hospitals": len({h["source_url"] for s in listed for h in s["hospitals"]}),
                           "newest": max(h["updated_on"] for s in listed for h in s["hospitals"])}
    return cities


def cities() -> list[dict]:
    """Every city with enough prices to compare, A to Z by state. Empty until the price lists are loaded."""
    found = _cities()
    if not found:
        _cities.cache_clear()
    return sorted(found.values(), key=lambda c: (c["state"], c["city"]))


def city(state_slug: str, city_slug: str) -> dict | None:
    return _cities().get(f"{state_slug}/{city_slug}") if cities() else None


def forget() -> None:
    """New price lists are in, so work the figures out again."""
    _cities.cache_clear()


def sitemap_paths() -> list[str]:
    found = cities()
    return [PATH, *(c["path"] for c in found)] if found else []
