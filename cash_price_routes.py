"""The hospital cash price report, its downloads, and the price chart other sites can embed."""

from __future__ import annotations

from datetime import date

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import HTMLResponse, Response

import cash_price_report
import config
import feature_flags
import price_list
from web_templates import Templates

router = APIRouter()
templates = Templates(directory="templates")
templates.env.globals["config"] = config
templates.env.globals["appeals_open"] = lambda: feature_flags.is_on("appeals")


def _base() -> str:
    return config.APP_URL.rstrip("/")


def _say(day: str) -> str:
    found = date.fromisoformat(day)
    return f"{found:%B} {found.day}, {found.year}"


@router.get(cash_price_report.PATH, response_class=HTMLResponse)
def cash_price_page(request: Request):
    found = cash_price_report.report()
    if not found:
        return templates.TemplateResponse("error.html", {"request": request, "message": "This report is being refreshed. Please try again soon.",
                                                         "meta_robots": "noindex, follow"}, status_code=503)
    national = found["national"]
    return templates.TemplateResponse("cash_price_report_2026.html", {
        "request": request, "r": found, "n": national, "site": _base(), "csv_files": cash_price_report.CSV_FILES,
        "canonical_url": f"{_base()}{cash_price_report.PATH}",
        "page_title": f"{cash_price_report.TITLE}: Cash vs. Insurance | BillKarma",
        "og_title": f"{cash_price_report.TITLE}: Is Cash Cheaper Than Insurance?",
        "meta_description": (f"In {national['below_highest']:.0%} of the prices we compared, the hospital's cash price was lower than what at least one "
                             f"insurer agreed to pay there. {national['hospitals']:,} hospitals, by service and state, with a free CSV."),
        "og_image": f"{_base()}{cash_price_report.SHARE_IMAGE}",
        "published": config.CASH_REPORT_PUBLISHED, "published_text": _say(config.CASH_REPORT_PUBLISHED), "newest_text": _say(found["newest"]),
    })


@router.get(cash_price_report.PATH + "{state}/", response_class=HTMLResponse)
def cash_price_state(request: Request, state: str):
    found = cash_price_report.state_report(state)
    if not found:
        return templates.TemplateResponse("error.html", {"request": request, "message": "We don't have enough comparable hospital prices for that state.",
                                                         "meta_robots": "noindex, follow"}, status_code=404)
    return templates.TemplateResponse("cash_price_state.html", {
        "request": request, "s": found, "n": cash_price_report.report()["national"], "report_path": cash_price_report.PATH,
        "canonical_url": f"{_base()}{cash_price_report.PATH}{found['slug']}/",
        "page_title": f"{found['name']} Hospital Cash Prices vs. Insurance (2026) | BillKarma",
        "og_title": f"Is cash cheaper than insurance at {found['name']} hospitals?",
        "meta_description": (f"At {found['hospitals']} {found['name']} hospitals, the cash price was lower than at least one insurer's rate in "
                             f"{found['below_highest']:.0%} of comparisons. Typical cash prices for ER visits, scans and lab tests."),
        "published_text": _say(config.CASH_REPORT_PUBLISHED),
    })


@router.get(cash_price_report.PATH + "{filename}")
def cash_price_csv(filename: str):
    table = next((t for t, name in cash_price_report.CSV_FILES.items() if name == filename), None)
    if not table:
        raise HTTPException(404, "Not found")
    return Response(cash_price_report.csv_text(table), media_type="text/csv", headers={"Content-Disposition": f'attachment; filename="{filename}"'})


@router.get(cash_price_report.SHARE_IMAGE)
def cash_price_image():
    found = cash_price_report.report()
    if not found:
        raise HTTPException(404, "Not found")
    svg = templates.get_template("cash_price_report_summary.svg").render(n=found["national"], url=f"{_base()}{cash_price_report.PATH}".split("://")[-1])
    return Response(svg, media_type="image/svg+xml", headers={"Cache-Control": "public, max-age=86400"})


@router.get("/embed/price/{cpt_code}", response_class=HTMLResponse)
def price_widget(request: Request, cpt_code: str):
    """One service's typical prices, for other sites to frame. No scripts, cookies or analytics."""
    found = price_list.for_procedure(cpt_code.upper())
    if not found:
        raise HTTPException(404, "No prices for this service")
    return templates.TemplateResponse("embed_price.html", {"request": request, "p": found, "link": f"{_base()}/prices/{found['code']}/?utm_source=widget&utm_medium=embed"})
