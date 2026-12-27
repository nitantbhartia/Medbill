"""Which hospital charges more? A daily game built from hospitals' own price lists (/price-game/).

Five rounds a day, the same for everyone. Results stay in the player's browser."""

import random
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse

import config
import feature_flags
from db import get_db
from hospital_seo import _display_city, _display_name
from price_list import STALE_DAYS
from procedure_names import GROUP_OF, NAMES
from web_templates import Templates

router = APIRouter()
templates = Templates(directory="templates")
templates.env.globals["config"] = config
templates.env.globals["appeals_open"] = lambda: feature_flags.is_on("appeals")

ROUNDS = 5
DAY_STARTS_IN = ZoneInfo("America/New_York")
# Everyday services people know. A day uses each group (CT scans, X-rays...) at most once.
CODES = ("99283", "99284", "99285", "70450", "71250", "74177", "70551", "72148", "73721", "71046", "73130", "73610", "73630",
         "76700", "76805", "76856", "77067", "93005", "93306", "80053", "80061", "82306", "83036", "84443", "85025",
         "87635", "87804", "45378", "45380")
MIN_TYPICAL_HOSPITALS = 300
MIN_OF_TYPICAL, MAX_OF_TYPICAL = 0.2, 6  # outside this, a price is more likely a mistake in the file
MAX_SPREAD = 1.25  # a hospital's highest list price for the service, next to its lowest
MIN_TIMES_APART = 1.5

_puzzles: dict[date, dict] = {}  # today's only


def _money(price: float) -> str:
    return f"${price:,.2f}" if price < 100 else f"${price:,.0f}"


def _usable_prices(cpt_code: str, day: date) -> list[dict]:
    """Current, believable list prices for one service, leaving out those set aside as a surgeon's fee (price_screen).

    One hospital per price file: some are listed dozens of times under different billing ids. The 6-character Medicare id
    goes before the 10-digit ones."""
    with get_db() as db:
        return [dict(r) for r in db.execute(
            "SELECT h.facility_id, h.name, h.city, h.state, h.state_slug, h.city_slug, h.slug, p.gross, "
            "MIN(LENGTH(h.facility_id) || h.facility_id) FROM price_list p "
            "JOIN listed_hospitals h ON h.facility_id = p.facility_id "
            "JOIN price_list_files f ON f.facility_id = p.facility_id "
            "JOIN price_typical t ON t.scope = 'US' AND t.cpt_code = p.cpt_code "
            "WHERE p.cpt_code = ? AND t.hospitals >= ? AND f.updated_on BETWEEN ? AND ? "
            "AND (p.gross_high IS NULL OR p.gross_high <= p.gross * ?) AND p.gross BETWEEN t.typical * ? AND t.typical * ? "
            "AND NOT EXISTS (SELECT 1 FROM hospital_prices s WHERE s.facility_id = p.facility_id AND s.cpt_code = p.cpt_code "
            "AND s.set_aside_gross IS NOT NULL) GROUP BY f.source_url ORDER BY h.facility_id",
            (cpt_code, MIN_TYPICAL_HOSPITALS, (day - timedelta(days=STALE_DAYS)).isoformat(), day.isoformat(),
             MAX_SPREAD, MIN_OF_TYPICAL, MAX_OF_TYPICAL))]


def _pick_pair(prices: list[dict], rng: random.Random) -> list[dict] | None:
    """Two hospitals in different places whose prices are clearly apart, in random order."""
    for first in rng.sample(prices, len(prices)):
        others = [p for p in prices if (p["city"], p["state"]) != (first["city"], first["state"])
                  and max(p["gross"], first["gross"]) >= MIN_TIMES_APART * min(p["gross"], first["gross"])]
        if others:
            return rng.sample([first, rng.choice(others)], 2)
    return None


def _round(cpt_code: str, pair: list[dict]) -> dict:
    prices = [h["gross"] for h in pair]
    return {
        "service": NAMES[cpt_code],
        "service_url": f"/prices/{cpt_code}/",
        "higher": prices.index(max(prices)),
        "times": f"{max(prices) / min(prices):.1f}",
        "hospitals": [{
            "name": _display_name(h["name"], h["facility_id"]),
            "place": f"{_display_city(h['city'])}, {h['state']}",
            "price": _money(h["gross"]),
            "url": f"/hospitals/{h['state_slug']}/{h['city_slug']}/{h['slug']}/",
        } for h in pair],
    }


def build_puzzle(day: date) -> dict | None:
    """The day's five rounds, or None when there aren't enough prices to make them."""
    rng = random.Random(day.isoformat())
    rounds, used_groups, used_hospitals = [], set(), set()
    for cpt_code in rng.sample(CODES, len(CODES)):
        if GROUP_OF[cpt_code] in used_groups:
            continue
        pair = _pick_pair([p for p in _usable_prices(cpt_code, day) if p["facility_id"] not in used_hospitals], rng)
        if not pair:
            continue
        rounds.append(_round(cpt_code, pair))
        used_groups.add(GROUP_OF[cpt_code])
        used_hospitals.update(h["facility_id"] for h in pair)
        if len(rounds) == ROUNDS:
            return {"day": day.isoformat(), "yesterday": (day - timedelta(days=1)).isoformat(),
                    "date": f"{day:%b} {day.day}", "rounds": rounds}
    return None


def todays_puzzle() -> dict | None:
    day = datetime.now(DAY_STARTS_IN).date()
    if day not in _puzzles:
        puzzle = build_puzzle(day)
        if not puzzle:
            return None  # not kept, so the game opens as soon as the price lists have loaded
        _puzzles.clear()
        _puzzles[day] = puzzle
    return _puzzles.get(day)


@router.get("/price-game/", response_class=HTMLResponse)
def price_game_page(request: Request):
    puzzle = todays_puzzle()
    url = f"{config.APP_URL.rstrip('/')}/price-game/"
    return templates.TemplateResponse("price_game.html", {
        "request": request, "puzzle": puzzle, "share_url": f"{url}?utm_source=share&utm_medium=game",
        "canonical_url": url,
        "og_title": "Which Hospital Charges More? Daily Game | BillKarma",
        "meta_description": "Two real hospitals, one service. Pick the one with the higher list price. Five rounds a day, from hospitals' own price files.",
        "meta_robots": "index, follow" if puzzle else "noindex, follow",
    })
