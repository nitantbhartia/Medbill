"""The hospital price file tracker: national page, state pages and downloads."""

from __future__ import annotations

from datetime import date

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import HTMLResponse, Response

import config
import feature_flags
import price_file_tracker
from web_templates import Templates


def _say(day: str) -> str:
    found = date.fromisoformat(day)
    return f"{found:%B} {found.day}, {found.year}"


router = APIRouter()
templates = Templates(directory="templates")
templates.env.globals["config"] = config
templates.env.globals["appeals_open"] = lambda: feature_flags.is_on("appeals")
templates.env.filters["say_date"] = _say
templates.env.filters["say_month"] = lambda month: f"{date.fromisoformat(month + '-01'):%B %Y}"


def _base() -> str:
    return config.APP_URL.rstrip("/")


def _missing(request: Request, message: str, status_code: int):
    return templates.TemplateResponse("error.html", {"request": request, "message": message, "meta_robots": "noindex, follow"}, status_code=status_code)


@router.get(price_file_tracker.PATH, response_class=HTMLResponse)
def tracker_page(request: Request):
    found = price_file_tracker.tracker()
    if not found:
        return _missing(request, "This tracker is being refreshed. Please try again soon.", 503)
    national = found["national"]
    return templates.TemplateResponse("price_file_tracker.html", {
        "request": request, "t": found, "n": national, "site": _base(), "csv_files": price_file_tracker.CSV_FILES, "title": price_file_tracker.TITLE,
        "canonical_url": f"{_base()}{price_file_tracker.PATH}", "page_title": f"{price_file_tracker.TITLE}: How Recent Are They? | BillKarma",
        "og_title": f"{price_file_tracker.TITLE}: how recent are hospitals' published prices?",
        "meta_description": (f"The date on {national['dated']:,} hospital price files, by state and hospital. The typical file was "
                             f"{national['months']} months old when we collected it. Free CSV and a link to each file."),
        "og_image": f"{_base()}/og/hospital-price-file-tracker.png",
    })


@router.get(price_file_tracker.PATH + "{state}/", response_class=HTMLResponse)
def tracker_state(request: Request, state: str):
    found = price_file_tracker.state_tracker(state)
    if not found:
        return _missing(request, "We don't hold enough hospital price files for that state to show it.", 404)
    return templates.TemplateResponse("price_file_tracker_state.html", {
        "request": request, "s": found, "n": price_file_tracker.tracker()["national"], "read_through": price_file_tracker.tracker()["read_through"],
        "tracker_path": price_file_tracker.PATH, "title": price_file_tracker.TITLE, "csv_files": price_file_tracker.CSV_FILES,
        "canonical_url": f"{_base()}{price_file_tracker.PATH}{found['slug']}/",
        "page_title": f"{found['name']} Hospital Price Files: Dates and Links | BillKarma", "og_title": f"How recent are {found['name']} hospitals' price files?",
        "meta_description": (f"How recent {found['files']} {found['name']} hospital price files are, with a link to the hospital's own file "
                             "and its prices in plain English."),
        "og_image": f"{_base()}/og/hospital-price-file-tracker.png",
    })


@router.get(price_file_tracker.PATH + "{filename}")
def tracker_csv(filename: str):
    table = next((t for t, name in price_file_tracker.CSV_FILES.items() if name == filename), None)
    if not table:
        raise HTTPException(404, "Not found")
    return Response(price_file_tracker.csv_text(table), media_type="text/csv", headers={"Content-Disposition": f'attachment; filename="{filename}"'})
