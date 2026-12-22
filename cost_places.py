"""What hospitals in a city or state list for one procedure, worked out from the hospitals' own price files (price_list).

Behind the /costs/ pages and the city and state comparisons. Nothing here is estimated: a place with too few priced
hospitals has no typical price."""

from __future__ import annotations

import statistics
from collections import defaultdict

import config
from db import get_db
from price_list import MIN_HOSPITALS

CITIES = {
    "new-york": {"name": "New York", "state": "NY", "zip": "10001", "state_slug": "new-york"},
    "los-angeles": {"name": "Los Angeles", "state": "CA", "zip": "90001", "state_slug": "california"},
    "chicago": {"name": "Chicago", "state": "IL", "zip": "60601", "state_slug": "illinois"},
    "houston": {"name": "Houston", "state": "TX", "zip": "77001", "state_slug": "texas"},
    "phoenix": {"name": "Phoenix", "state": "AZ", "zip": "85001", "state_slug": "arizona"},
    "philadelphia": {"name": "Philadelphia", "state": "PA", "zip": "19101", "state_slug": "pennsylvania"},
    "san-antonio": {"name": "San Antonio", "state": "TX", "zip": "78201", "state_slug": "texas"},
    "san-diego": {"name": "San Diego", "state": "CA", "zip": "92101", "state_slug": "california"},
    "dallas": {"name": "Dallas", "state": "TX", "zip": "75201", "state_slug": "texas"},
    "san-jose": {"name": "San Jose", "state": "CA", "zip": "95101", "state_slug": "california"},
    "austin": {"name": "Austin", "state": "TX", "zip": "78701", "state_slug": "texas"},
    "jacksonville": {"name": "Jacksonville", "state": "FL", "zip": "32099", "state_slug": "florida"},
    "fort-worth": {"name": "Fort Worth", "state": "TX", "zip": "76101", "state_slug": "texas"},
    "columbus": {"name": "Columbus", "state": "OH", "zip": "43085", "state_slug": "ohio"},
    "charlotte": {"name": "Charlotte", "state": "NC", "zip": "28201", "state_slug": "north-carolina"},
    "indianapolis": {"name": "Indianapolis", "state": "IN", "zip": "46201", "state_slug": "indiana"},
    "san-francisco": {"name": "San Francisco", "state": "CA", "zip": "94102", "state_slug": "california"},
    "seattle": {"name": "Seattle", "state": "WA", "zip": "98101", "state_slug": "washington"},
    "denver": {"name": "Denver", "state": "CO", "zip": "80201", "state_slug": "colorado"},
    "nashville": {"name": "Nashville", "state": "TN", "zip": "37201", "state_slug": "tennessee"},
    "oklahoma-city": {"name": "Oklahoma City", "state": "OK", "zip": "73101", "state_slug": "oklahoma"},
    "el-paso": {"name": "El Paso", "state": "TX", "zip": "79901", "state_slug": "texas"},
    "washington-dc": {"name": "Washington", "state": "DC", "zip": "20001", "state_slug": "district-of-columbia"},
    "las-vegas": {"name": "Las Vegas", "state": "NV", "zip": "89101", "state_slug": "nevada"},
    "louisville": {"name": "Louisville", "state": "KY", "zip": "40201", "state_slug": "kentucky"},
    "memphis": {"name": "Memphis", "state": "TN", "zip": "38101", "state_slug": "tennessee"},
    "portland": {"name": "Portland", "state": "OR", "zip": "97201", "state_slug": "oregon"},
    "baltimore": {"name": "Baltimore", "state": "MD", "zip": "21201", "state_slug": "maryland"},
    "milwaukee": {"name": "Milwaukee", "state": "WI", "zip": "53201", "state_slug": "wisconsin"},
    "albuquerque": {"name": "Albuquerque", "state": "NM", "zip": "87101", "state_slug": "new-mexico"},
    "tucson": {"name": "Tucson", "state": "AZ", "zip": "85701", "state_slug": "arizona"},
    "fresno": {"name": "Fresno", "state": "CA", "zip": "93701", "state_slug": "california"},
    "mesa": {"name": "Mesa", "state": "AZ", "zip": "85201", "state_slug": "arizona"},
    "sacramento": {"name": "Sacramento", "state": "CA", "zip": "95814", "state_slug": "california"},
    "atlanta": {"name": "Atlanta", "state": "GA", "zip": "30301", "state_slug": "georgia"},
    "kansas-city": {"name": "Kansas City", "state": "MO", "zip": "64101", "state_slug": "missouri"},
    "omaha": {"name": "Omaha", "state": "NE", "zip": "68101", "state_slug": "nebraska"},
    "raleigh": {"name": "Raleigh", "state": "NC", "zip": "27601", "state_slug": "north-carolina"},
    "miami": {"name": "Miami", "state": "FL", "zip": "33101", "state_slug": "florida"},
    "minneapolis": {"name": "Minneapolis", "state": "MN", "zip": "55401", "state_slug": "minnesota"},
    "cleveland": {"name": "Cleveland", "state": "OH", "zip": "44101", "state_slug": "ohio"},
    "wichita": {"name": "Wichita", "state": "KS", "zip": "67201", "state_slug": "kansas"},
    "tampa": {"name": "Tampa", "state": "FL", "zip": "33601", "state_slug": "florida"},
    "new-orleans": {"name": "New Orleans", "state": "LA", "zip": "70112", "state_slug": "louisiana"},
    "pittsburgh": {"name": "Pittsburgh", "state": "PA", "zip": "15201", "state_slug": "pennsylvania"},
    "cincinnati": {"name": "Cincinnati", "state": "OH", "zip": "45201", "state_slug": "ohio"},
    "st-louis": {"name": "St. Louis", "state": "MO", "zip": "63101", "state_slug": "missouri"},
    "richmond": {"name": "Richmond", "state": "VA", "zip": "23218", "state_slug": "virginia"},
    "orlando": {"name": "Orlando", "state": "FL", "zip": "32801", "state_slug": "florida"},
    "boston": {"name": "Boston", "state": "MA", "zip": "02101", "state_slug": "massachusetts"},
}

PROCEDURES = {
    "knee-replacement": {"cpt": "27447", "name": "Knee Replacement"},
    "hip-replacement": {"cpt": "27130", "name": "Hip Replacement"},
    "colonoscopy": {"cpt": "45378", "name": "Colonoscopy"},
    "appendectomy": {"cpt": "44970", "name": "Appendectomy"},
    "mri-brain": {"cpt": "70551", "name": "MRI of the Brain"},
    "ct-abdomen": {"cpt": "74177", "name": "CT Scan Abdomen/Pelvis"},
    "mammogram": {"cpt": "77067", "name": "Mammogram (Screening)"},
    "cataract-surgery": {"cpt": "66984", "name": "Cataract Surgery"},
    "gallbladder-removal": {"cpt": "47562", "name": "Gallbladder Removal"},
    "spinal-fusion": {"cpt": "22612", "name": "Spinal Fusion"},
    "hernia-repair": {"cpt": "49505", "name": "Hernia Repair"},
    "tonsillectomy": {"cpt": "42821", "name": "Tonsillectomy"},
    "echocardiogram": {"cpt": "93306", "name": "Echocardiogram"},
    "sleep-study": {"cpt": "95810", "name": "Sleep Study"},
    "basic-metabolic-panel": {"cpt": "80048", "name": "Basic Metabolic Panel"},
    "er-visit": {"cpt": "99284", "name": "ER Visit (Level 4)"},
}


def _states() -> dict[str, dict]:
    from hospital_seo import state_display_name
    states: dict[str, dict] = {}
    for slug, city in CITIES.items():
        state = states.setdefault(city["state_slug"], {"name": state_display_name(city["state"]), "abbr": city["state"],
                                                       "state_slug": city["state_slug"], "cities": []})
        state["cities"].append({"slug": slug, **city})
    return states


STATES = _states()
# "washington-dc" is the page's name for the city the hospital table calls "washington"
_HOSPITAL_CITY_SLUGS = {"washington-dc": "washington"}


def city_positions() -> dict[str, tuple[float, float]]:
    """Where each city is: the middle of its hospitals' own positions. A city's ZIP can be a PO box that is on no map."""
    wanted = {(city["state"].lower(), _HOSPITAL_CITY_SLUGS.get(slug, slug)): slug for slug, city in CITIES.items()}
    found = defaultdict(list)
    with get_db() as db:
        for row in db.execute("SELECT state_slug, city_slug, lat, lon FROM listed_hospitals WHERE lat IS NOT NULL AND lon IS NOT NULL"):
            slug = wanted.get((row["state_slug"], row["city_slug"]))
            if slug:
                found[slug].append((row["lat"], row["lon"]))
    return {slug: (statistics.median(p[0] for p in points), statistics.median(p[1] for p in points)) for slug, points in found.items()}


def _priced(cpt_code: str) -> list[dict]:
    """Every listed hospital with a position and a price for this procedure, cheapest first."""
    with get_db() as db:
        return [dict(row) for row in db.execute(
            "SELECT h.facility_id, h.name, h.city, h.state, h.state_slug, h.city_slug, h.slug, h.lat, h.lon, "
            "p.gross, p.gross_high, p.cash, p.insurer_low, p.insurer_high "
            "FROM price_list p JOIN listed_hospitals h ON h.facility_id = p.facility_id "
            "WHERE p.cpt_code = ? AND h.lat IS NOT NULL AND h.lon IS NOT NULL ORDER BY p.gross", (cpt_code,))]


def _within_reach(rows: list[dict], here: tuple[float, float]) -> list[dict]:
    from procedure_pages import _haversine_miles
    near = []
    for row in rows:
        if abs(row["lat"] - here[0]) > 1:  # a degree is 69 miles, far past the radius
            continue
        miles = _haversine_miles(*here, row["lat"], row["lon"])
        if miles <= config.CITY_PRICE_RADIUS_MILES:
            near.append({**row, "miles": round(miles, 1)})
    return near


def _typical(rows: list[dict]) -> float | None:
    return round(statistics.median(row["gross"] for row in rows), 2) if len(rows) >= MIN_HOSPITALS else None


def near_city(cpt_code: str, city_slug: str) -> dict:
    """Hospitals really near this city that price the procedure, and their typical price when there are enough of them."""
    from hospital_seo import _display_city, _display_name
    here = city_positions().get(city_slug)
    near = _within_reach(_priced(cpt_code), here) if here else []
    shown = [{**row, "name": _display_name(row["name"], row["facility_id"]), "city": _display_city(row["city"])}
             for row in near[:config.PRICE_LIST_NEAR_SHOWN]]
    return {"hospitals": shown, "count": len(near), "typical": _typical(near)}


def cities_ranked(cpt_code: str) -> list[dict]:
    """The big cities with enough priced hospitals nearby, lowest typical list price first."""
    rows, positions = _priced(cpt_code), city_positions()
    ranked = []
    for slug, city in CITIES.items():
        near = _within_reach(rows, positions[slug]) if slug in positions else []
        typical = _typical(near)
        if typical:
            ranked.append({"slug": slug, "name": city["name"], "state": city["state"], "typical": typical, "hospitals": len(near)})
    return sorted(ranked, key=lambda c: c["typical"])


def typical_in(scope: str, cpt_code: str) -> dict | None:
    """The typical price in a state ("TX") or the country ("US")."""
    with get_db() as db:
        row = db.execute("SELECT * FROM price_typical WHERE scope = ? AND cpt_code = ?", (scope, cpt_code)).fetchone()
    return dict(row) if row else None


def has_price_page(cpt_code: str) -> bool:
    return typical_in("US", cpt_code) is not None


def states_ranked() -> list[dict]:
    """States by how their typical list prices compare with the country's, highest first: the middle of the ratios across
    every service enough of the state's hospitals price."""
    from hospital_seo import US_STATE_NAMES
    ratios = defaultdict(list)
    with get_db() as db:
        for row in db.execute("SELECT s.scope, s.typical / us.typical AS ratio FROM price_typical s "
                              "JOIN price_typical us ON us.scope = 'US' AND us.cpt_code = s.cpt_code WHERE s.scope != 'US' AND us.typical > 0"):
            ratios[row["scope"]].append(row["ratio"])
        hospitals = dict(db.execute("SELECT h.state, COUNT(*) FROM price_list_files f JOIN hospitals h ON h.facility_id = f.facility_id GROUP BY h.state").fetchall())
    ranked = [{"abbr": abbr, "name": US_STATE_NAMES[abbr], "ratio": round(statistics.median(found), 2), "services": len(found),
               "hospitals": hospitals.get(abbr, 0)}
              for abbr, found in ratios.items() if abbr in US_STATE_NAMES and len(found) >= config.STATE_PRICE_MIN_SERVICES]
    return sorted(ranked, key=lambda s: -s["ratio"])
