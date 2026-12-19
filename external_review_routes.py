"""State external review pages: /external-review/, one page per state, and their sitemap."""

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, Response
from fastapi.templating import Jinja2Templates

import config
import feature_flags
import state_external_review

router = APIRouter()
templates = Jinja2Templates(directory="templates")
templates.env.globals["config"] = config
templates.env.globals["appeals_open"] = lambda: feature_flags.is_on("appeals")


def _base() -> str:
    return config.APP_URL.rstrip("/")


def _render(request: Request, template: str, path: str, title: str, description: str, **context) -> HTMLResponse:
    return templates.TemplateResponse(template, {
        "request": request,
        "page_title": f"{title} | BillKarma",
        "og_title": title,
        "og_description": description,
        "meta_description": description,
        "canonical_url": f"{_base()}{path}",
        "meta_robots": "index, follow",
        "checked_on": state_external_review.CHECKED_ON,
        **context,
    })


@router.get("/external-review/", response_class=HTMLResponse)
async def external_review_index(request: Request):
    return _render(request, "external_review_index.html", "/external-review/", "Health Insurance External Review by State",
                   "Who runs independent external review in each state, the deadline to ask, expedited timing and fees, "
                   "from official state and CMS sources.",
                   states=state_external_review.all_states(), cms_url=state_external_review.CMS_STATUS_URL)


@router.get("/external-review/{slug}/", response_class=HTMLResponse)
async def external_review_state(request: Request, slug: str):
    info = state_external_review.page(slug)
    if not info:
        return templates.TemplateResponse("error.html", {"request": request, "meta_robots": "noindex, nofollow",
                                                         "message": "We don't have an external review page for that state."},
                                          status_code=404)
    return _render(request, "external_review_state.html", f"/external-review/{slug}/",
                   f"{info['name']} External Review for Health Insurance Denials",
                   f"How to ask for an independent external review in {info['name']} after your health plan's final denial: "
                   "who runs it, the deadline, expedited timing, fees and the official form.",
                   info=info, faqs=state_external_review.faqs(info),
                   federal_phone=state_external_review.FEDERAL_REVIEW_PHONE,
                   healthcare_gov_url=state_external_review.HEALTHCARE_GOV_URL,
                   labor_phone=state_external_review.LABOR_DEPARTMENT_PHONE,
                   labor_url=state_external_review.LABOR_DEPARTMENT_URL)


def sitemap_paths() -> list[str]:
    return ["/external-review/"] + [f"/external-review/{item['slug']}/" for item in state_external_review.all_states()]


@router.get("/sitemap-external-review.xml")
async def external_review_sitemap():
    entries = "".join(f"<url><loc>{_base()}{path}</loc><lastmod>{config.SITE_UPDATED}</lastmod><priority>0.7</priority></url>"
                      for path in sitemap_paths())
    xml = f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{entries}</urlset>'
    return Response(content=xml, media_type="application/xml")
