"""One page per city comparing its hospitals' posted cash prices, and the list of cities."""

from __future__ import annotations

from datetime import date

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse

import city_prices
import config
import feature_flags
from web_templates import Templates

router = APIRouter()
templates = Templates(directory="templates")
templates.env.globals["config"] = config
templates.env.globals["appeals_open"] = lambda: feature_flags.is_on("appeals")


def _say(day: str) -> str:
    found = date.fromisoformat(day)
    return f"{found:%B} {found.day}, {found.year}"


templates.env.filters["say_date"] = _say


@router.get(city_prices.PATH, response_class=HTMLResponse)
def city_list(request: Request):
    found = city_prices.cities()
    if not found:
        return templates.TemplateResponse("error.html", {"request": request, "message": "These prices are being refreshed. Please try again soon.",
                                                         "meta_robots": "noindex, follow"}, status_code=503)
    return templates.TemplateResponse("city_prices.html", {
        "request": request, "cities": found, "canonical_url": f"{config.APP_URL.rstrip('/')}{city_prices.PATH}",
        "page_title": "Hospital Prices by City: Same Care, Different Price | BillKarma", "og_title": "The same hospital care, a very different price",
        "meta_description": f"Compare hospitals' own posted cash prices for scans, ER visits and lab tests in {len(found)} US cities.",
    })


@router.get(city_prices.PATH + "{state_slug}/{city_slug}/", response_class=HTMLResponse)
def city_page(request: Request, state_slug: str, city_slug: str):
    found = city_prices.city(state_slug, city_slug)
    if not found:
        return templates.TemplateResponse("error.html", {"request": request, "message": "We don't have enough hospital prices to compare in that city.",
                                                         "meta_robots": "noindex, follow"}, status_code=404)
    lead = found["lead"]
    return templates.TemplateResponse("city_prices_city.html", {
        "request": request, "c": found, "lead": lead, "index_path": city_prices.PATH,
        "canonical_url": f"{config.APP_URL.rstrip('/')}{found['path']}",
        "page_title": f"Hospital Prices in {found['city']}, {found['state']}: Same Care Compared | BillKarma",
        "og_title": f"What {found['city']} hospitals charge for the same care",
        "meta_description": (f"{lead['name']}: ${lead['low']:,.0f} to ${lead['high']:,.0f} in cash at {len(lead['hospitals'])} {found['city']} hospitals. "
                             f"Compare {len(found['services'])} common services, from hospitals' own price files."),
    })
