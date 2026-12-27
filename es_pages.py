"""Spanish-language section: /es/ home and the translated guides. The bill check is in es_flow.py and /es/apelaciones/ in es_appeals.py."""

import re
import json

from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import HTMLResponse, Response
from web_templates import Templates

import config
import feature_flags
from es_content import HOME
from es_guides_appeals import GUIDES as APPEAL_STEP_GUIDES
from es_guides_bills import GUIDES as BILL_GUIDES
from es_guides_debt import GUIDES as DEBT_GUIDES
from es_guides_denials import GUIDES as DENIAL_GUIDES


def _require_enabled() -> None:
    if not config.ES_PAGES_ENABLED:
        raise HTTPException(404)


def es_appeals_on() -> bool:
    """Spanish appeals pages and guides: their own switch, on top of the Spanish pages' and appeals' own."""
    return config.ES_PAGES_ENABLED and config.ES_APPEALS_ENABLED and feature_flags.is_on("appeals")


def _require_appeals_enabled() -> None:
    if not (config.ES_PAGES_ENABLED and config.ES_APPEALS_ENABLED):
        raise HTTPException(404)


router = APIRouter(dependencies=[Depends(_require_enabled)])
templates = Templates(directory="templates")
templates.env.globals["config"] = config
templates.env.globals["appeals_open"] = lambda: es_appeals_on()  # on Spanish pages, "appeals open" means the Spanish ones

# Order shown on the /es/ home page.
GUIDES = [BILL_GUIDES[0], BILL_GUIDES[1], DEBT_GUIDES[0], DEBT_GUIDES[1], DEBT_GUIDES[2], BILL_GUIDES[2]]
APPEAL_GUIDES = [DENIAL_GUIDES[0], DENIAL_GUIDES[1], APPEAL_STEP_GUIDES[0], APPEAL_STEP_GUIDES[1],
                 APPEAL_STEP_GUIDES[2], APPEAL_STEP_GUIDES[3], DENIAL_GUIDES[2], DENIAL_GUIDES[3]]
GUIDES_BY_SLUG = {g["slug"]: g for g in GUIDES + APPEAL_GUIDES}
APPEAL_GUIDE_SLUGS = {g["slug"] for g in APPEAL_GUIDES}
templates.env.globals["es_appeal_guides_open"] = lambda: config.ES_APPEALS_ENABLED
_HIDDEN_GUIDE_LINK = re.compile(r'<a href="/es/guias/(?:' + "|".join(map(re.escape, sorted(APPEAL_GUIDE_SLUGS))) + r')/">(.*?)</a>', re.S)


def without_hidden_links(html: str) -> str:
    """While the Spanish appeal guides are off, a link to one would be a 404: keep its words, drop the link."""
    return html if config.ES_APPEALS_ENABLED else _HIDDEN_GUIDE_LINK.sub(r"\1", html)

# English path -> Spanish path. The English paths match each English page's canonical URL.
APPEALS_EN_PATH = "/appeals/"
ES_PATH_FOR_EN_PATH = {"/": "/es/", "/scan": "/es/escanear/", "/paste-bill": "/es/pegar-factura/", APPEALS_EN_PATH: "/es/apelaciones/"}
ES_PATH_FOR_EN_PATH.update({f"/guides/{g['en_slug']}/": f"/es/guias/{g['slug']}/" for g in GUIDES_BY_SLUG.values()})


def live_paths() -> dict[str, str]:
    """The pairs that are up right now: the appeals pages pair only while appeals are open, like the English sitemap."""
    if config.ES_APPEALS_ENABLED and feature_flags.is_on("appeals"):
        return ES_PATH_FOR_EN_PATH
    hidden = {f"/es/guias/{slug}/" for slug in APPEAL_GUIDE_SLUGS} if not config.ES_APPEALS_ENABLED else set()
    return {en: es for en, es in ES_PATH_FOR_EN_PATH.items() if en != APPEALS_EN_PATH and es not in hidden}


def _absolute(path: str) -> str:
    return config.APP_URL.rstrip("/") + path


def hreflang_links_for_english(en_path: str) -> list[tuple[str, str]]:
    """Alternate links for an English page that has a Spanish counterpart; [] if it has none."""
    es_path = live_paths().get(en_path)
    if not config.ES_PAGES_ENABLED or not es_path:
        return []
    return [("en", _absolute(en_path)), ("es", _absolute(es_path)), ("x-default", _absolute(en_path))]


def spanish_url(en_path: str) -> str | None:
    """Where the "Español" link on an English page goes when the same page exists in Spanish."""
    return live_paths().get(en_path) if config.ES_PAGES_ENABLED else None


def spanish_context(request: Request, en_path: str, **extra) -> dict:
    es_path = ES_PATH_FOR_EN_PATH[en_path]
    paired = en_path in live_paths()
    return {
        "request": request,
        "lang": "es",
        "en_url": en_path,
        "canonical_url": _absolute(es_path),
        "hreflang_links": [("es", _absolute(es_path)), ("en", _absolute(en_path)), ("x-default", _absolute(en_path))] if paired else [],
        "meta_robots": "index, follow",
        **extra,
    }


def json_ld(data: dict) -> str:
    return json.dumps(data, ensure_ascii=False).replace("</", "<\\/")


def _structured_data(guide: dict, published: str, modified: str, url: str) -> tuple[str, str]:
    organization = {"@type": "Organization", "name": "BillKarma", "url": _absolute("/")}
    article = {
        "@context": "https://schema.org",
        "@type": "Article",
        "inLanguage": "es",
        "headline": guide["title"],
        "description": guide["description"],
        "datePublished": published,
        "dateModified": modified,
        "mainEntityOfPage": url,
        "author": organization,
        "publisher": organization,
    }
    faq = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "inLanguage": "es",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in guide["faqs"]
        ],
    }
    return json_ld(article), json_ld(faq)


@router.get("/es/", response_class=HTMLResponse)
async def es_home(request: Request):
    context = spanish_context(
        request, "/", page=HOME, guides=GUIDES, appeal_guides=APPEAL_GUIDES if config.ES_APPEALS_ENABLED else [], og_title=HOME["title"], og_description=HOME["description"],
    )
    return templates.TemplateResponse("es_page.html", context)


@router.get("/es/guias/{slug}/", response_class=HTMLResponse)
async def es_guide(request: Request, slug: str):
    guide = GUIDES_BY_SLUG.get(slug)
    if slug in APPEAL_GUIDE_SLUGS and not config.ES_APPEALS_ENABLED:
        guide = None
    if not guide:
        return templates.TemplateResponse(
            "es_error.html", {"request": request, "lang": "es", "en_url": "/guides/", "message": "No encontramos esa guía"}, status_code=404
        )
    from guides import get_guide
    english = get_guide(guide["en_slug"])
    published = english["published"]
    modified = english.get("reviewed_on") or published
    en_path = f"/guides/{guide['en_slug']}/"
    guide = {**guide, "body": without_hidden_links(guide["body"]), "answer": without_hidden_links(guide.get("answer", "")),
             "faqs": [(q, without_hidden_links(a)) for q, a in guide.get("faqs", [])]}
    context = spanish_context(request, en_path, guide=guide, published=published)
    context["article_json"], context["faq_json"] = _structured_data(guide, published, modified, context["canonical_url"])
    context["og_title"] = guide["title"]
    context["og_description"] = guide["description"]
    return templates.TemplateResponse("es_guide.html", context)


@router.get("/sitemap-es.xml")
async def es_sitemap():
    entries = "".join(
        f"<url><loc>{_absolute(path)}</loc><lastmod>{config.SITE_UPDATED}</lastmod><priority>0.7</priority></url>"
        for path in live_paths().values()
    )
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        f"{entries}</urlset>"
    )
    return Response(content=xml, media_type="application/xml")
