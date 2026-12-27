"""The free-care finder: search for a hospital, then see the limits it reported and how to apply."""

from __future__ import annotations

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, RedirectResponse

import assistance_application
import config
import feature_flags
import free_care
import hospital_corrections
import slim_launch
from hospital_seo import find_hospitals
from published_data import same_hospital_path
from web_templates import Templates

router = APIRouter()
templates = Templates(directory="templates")
templates.env.globals["config"] = config
templates.env.globals["free_page"] = slim_launch.free_page
templates.env.globals["appeals_open"] = lambda: feature_flags.is_on("appeals")


@router.get(free_care.PATH, response_class=HTMLResponse)
def finder(request: Request, q: str = ""):
    query = q.strip()[:config.MAX_NAME_LEN]
    return templates.TemplateResponse("free_care.html", {
        "request": request, "query": query, "hospitals": find_hospitals(query), "covered": free_care.hospitals_covered(),
        "canonical_url": f"{config.APP_URL.rstrip('/')}{free_care.PATH}",
        "page_title": "Free Hospital Care: Find Your Hospital's Income Limits | BillKarma",
        "og_title": "Could your hospital bill be cut or erased?",
        "meta_description": "Look up the income limits your nonprofit hospital reported to the IRS for free and discounted care, and how to apply. Works for insured people too.",
        **({"meta_robots": "noindex, follow"} if query else {}),
    })


@router.get(free_care.PATH + "{state_slug}/{city_slug}/{slug}/", response_class=HTMLResponse)
def hospital_limits(request: Request, state_slug: str, city_slug: str, slug: str):
    hospital = free_care.hospital_at(state_slug, city_slug, slug)
    if not hospital:
        moved = same_hospital_path(state_slug, city_slug, slug)
        if moved:
            return RedirectResponse(moved, status_code=301)
        return templates.TemplateResponse("error.html", {"request": request, "message": "Hospital not found"}, status_code=404)
    facility_id = hospital["facility_id"]
    closed = hospital_corrections.for_facility(facility_id)
    return templates.TemplateResponse("free_care_hospital.html", {
        "request": request, "h": hospital, "closed_on": closed and closed["closed_on"], "links": assistance_application.links(facility_id),
        "free_care": free_care.check(facility_id, hospital["state"], hospital["ownership"], hospital["is_nonprofit"]),
        "application_period_link": free_care.APPLICATION_PERIOD_LINK,
        "page_title": f"{hospital['name']}: Free Care Income Limits | BillKarma",
        "meta_description": f"The income limits {hospital['name']} reported to the IRS for free and discounted care, and how to apply.",
        "meta_robots": "noindex, follow",  # the hospital's own page carries the same facts and is the one to index
    })
