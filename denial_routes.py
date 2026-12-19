"""Search pages for people who just got an insurance denial: /denial-codes/, /insurance-denials/, the 2026 Insurer Denial
Report and their sitemap."""

from datetime import date

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, RedirectResponse, Response
from fastapi.templating import Jinja2Templates

import config
import feature_flags
import denial_codes
import insurer_denial_pages
import insurer_report
import insurer_stats

router = APIRouter()
templates = Jinja2Templates(directory="templates")
templates.env.globals["config"] = config
templates.env.globals["appeals_open"] = lambda: feature_flags.is_on("appeals")

APP_LINK = f"https://apps.apple.com/app/id{config.APP_STORE_ID}" if config.APP_STORE_ID else None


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
        "app_link": APP_LINK,
        **context,
    })


def _not_found(request: Request, message: str) -> HTMLResponse:
    return templates.TemplateResponse("error.html", {"request": request, "message": message, "meta_robots": "noindex, nofollow"},
                                      status_code=404)


@router.get("/denial-codes/", response_class=HTMLResponse)
async def denial_codes_index(request: Request):
    pages = denial_codes.all_pages()
    groups = {key: [item for item in pages if item["result"] == key] for key in denial_codes.RESULTS}
    return _render(request, "denial_codes_index.html", "/denial-codes/", "Insurance Denial Codes Explained in Plain English",
                   f"What {len(pages)} common insurance denial codes like CO-50, CO-197 and PR-204 mean, whether the provider "
                   "fixes it or you appeal, and what to do next.",
                   groups=groups, results=denial_codes.RESULTS, count=len(pages))


@router.get("/denial-codes/{slug}/", response_class=HTMLResponse)
async def denial_code_page(request: Request, slug: str):
    _, number = denial_codes.parse(slug)
    info = denial_codes.page(number) if number else None
    if not info:
        return _not_found(request, "We don't have a page for that denial code.")
    if slug != info["slug"]:
        return RedirectResponse(f"/denial-codes/{info['slug']}/", status_code=301)
    related = [item for item in denial_codes.all_pages() if item["category"] == info["category"] and item["code"] != info["code"]][:6]
    return _render(request, "denial_code.html", f"/denial-codes/{info['slug']}/", f"{info['code']} Denial Code: {info['name']}",
                   f"{info['code']} means {info['meaning'][0].lower()}{info['meaning'][1:-1]}. {info['result_title']}. What to do next and the documents to send.",
                   info=info, faqs=denial_codes.faqs(info), related=related, groups=denial_codes.GROUPS)


@router.get("/insurance-denials/", response_class=HTMLResponse)
async def insurance_denials_index(request: Request):
    pages = insurer_denial_pages.all_pages()
    overall = insurer_stats.national()
    return _render(request, "insurance_denials_index.html", "/insurance-denials/", "Insurance Claim Denial Rates by Insurer",
                   f"How often {len(pages)} HealthCare.gov insurers denied in-network claims, from CMS Transparency in Coverage data, "
                   "and how to appeal a denial.",
                   pages=pages, national=overall, source=insurer_stats.SOURCE, source_url=insurer_stats.SOURCE_URL)


@router.get("/insurance-denials/{slug}/", response_class=HTMLResponse)
async def insurance_denials_page(request: Request, slug: str):
    info = insurer_denial_pages.page(slug)
    if not info:
        return _not_found(request, "We don't have denial data for that insurer.")
    return _render(request, "insurance_denials_insurer.html", f"/insurance-denials/{slug}/",
                   f"{info['insurer']} Claim Denials: Rates and How to Appeal",
                   f"{info['insurer']} denied {info['denial_rate']:.1%} of in-network claims on its HealthCare.gov plans in {info['year']}, "
                   "per CMS data. How to appeal a denial and where to find its coverage rules.",
                   info=info, faqs=insurer_denial_pages.faqs(info))


@router.get(insurer_report.PATH, response_class=HTMLResponse)
async def insurer_report_page(request: Request):
    findings = insurer_report.findings()
    if not findings:
        return _not_found(request, "The insurer denial report is being refreshed.")
    national = findings["national"]
    published = date.fromisoformat(config.INSURER_REPORT_PUBLISHED)
    return _render(request, "insurer_report_2026.html", insurer_report.PATH,
                   f"{insurer_report.TITLE}: Claim Denial Rates by Insurer and State",
                   f"HealthCare.gov insurers denied {national['denial_rate']:.1%} of in-network claims in {findings['year']}, per CMS data. "
                   "Every insurer and state ranked, how rarely people appeal, and a free CSV.",
                   f=findings, insurers=insurer_report.insurers(), states=insurer_report.states(),
                   csv_files=insurer_report.CSV_FILES, share_images=insurer_report.SHARE_IMAGES, site=_base(),
                   published=config.INSURER_REPORT_PUBLISHED, published_text=f"{published:%B} {published.day}, {published.year}",
                   og_image=f"{_base()}{insurer_report.SHARE_IMAGES['summary']}")


@router.get(insurer_report.PATH + "{filename}")
async def insurer_report_csv(filename: str):
    table = next((table for table, name in insurer_report.CSV_FILES.items() if name == filename), None)
    if not table:
        return Response("Not found", status_code=404, media_type="text/plain")
    return Response(insurer_report.csv_text(table), media_type="text/csv",
                    headers={"Content-Disposition": f'attachment; filename="{filename}"'})


def _share_image(kind: str) -> Response:
    svg = templates.get_template(f"insurer_report_{kind}.svg").render(f=insurer_report.findings(), insurers=insurer_report.insurers(),
                                                                      url=f"{_base()}{insurer_report.PATH}".split("://")[-1])
    return Response(content=svg, media_type="image/svg+xml", headers={"Cache-Control": "public, max-age=86400"})


@router.get(insurer_report.SHARE_IMAGES["summary"])
async def insurer_report_summary_image():
    return _share_image("summary")


@router.get(insurer_report.SHARE_IMAGES["insurers"])
async def insurer_report_insurers_image():
    return _share_image("insurers")


def sitemap_paths() -> list[str]:
    return ([insurer_report.PATH, "/denial-codes/"] + [f"/denial-codes/{item['slug']}/" for item in denial_codes.all_pages()]
            + ["/insurance-denials/"] + [f"/insurance-denials/{item['slug']}/" for item in insurer_denial_pages.all_pages()])


@router.get("/sitemap-denials.xml")
async def denials_sitemap():
    entries = "".join(f"<url><loc>{_base()}{path}</loc><lastmod>{config.SITE_UPDATED}</lastmod><priority>0.8</priority></url>"
                      for path in sitemap_paths())
    xml = f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{entries}</urlset>'
    return Response(content=xml, media_type="application/xml")
