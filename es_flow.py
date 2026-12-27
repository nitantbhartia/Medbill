"""The bill check in Spanish, from upload to paid report.

Every page keeps its one English template. For Spanish, SpanishText swaps the template's English for the Spanish in
es_flow_text when the template loads, and the filters below do the same for sentences written by Python. The two public
pages live under /es/. Pages about one bill keep their address and take ?lang=es, and so do the API calls they make, so
nothing is stored about the person's language and nobody is redirected.
"""

import re

from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse
from jinja2.ext import Extension
from markupsafe import Markup

import config
import report
from es_flow_text import TEXT
from es_messages import fecha, say
from es_pages import _require_enabled, spanish_context, templates

PASTE_EN_PATH = "/paste-bill"
ONE_TIME_NOTES = ["lang", "unlocked", "checkout_error"]  # left out of the link to the other language


class SpanishText(Extension):
    """Swaps English for Spanish in one pass over a template's source, longest first, so no swap touches another's Spanish."""

    def preprocess(self, source, name, filename=None):
        spanish = TEXT.get(name)
        if not spanish:
            return source
        english = "|".join(re.escape(text) for text in sorted(spanish, key=len, reverse=True))
        return re.sub(english, lambda match: spanish[match[0]], source)


def es(english: str) -> str:
    """A sentence from Python, in Spanish. One we have no Spanish for is shown in English and says so."""
    if not english:
        return ""
    return say(english) or Markup('(En inglés) <span lang="en">{}</span>').format(english)


templates.env.add_extension(SpanishText)
templates.env.filters["es"] = es
templates.env.filters["fecha"] = fecha

router = APIRouter(dependencies=[Depends(_require_enabled)])


def wanted(request: Request) -> bool:
    return config.ES_PAGES_ENABLED and request.query_params.get("lang") == "es"


def error_text(request: Request, detail):
    """An API error in the language of the page that asked."""
    if not wanted(request) or not isinstance(detail, str):
        return detail
    return say(detail) or f"(En inglés) {detail}"


def bill_page(request: Request, english_templates, name: str, context: dict):
    """A page about one bill in the language its address asks for, with a link to the same step in the other one."""
    here = request.url.remove_query_params(ONE_TIME_NOTES)
    links = {}
    if config.ES_PAGES_ENABLED:
        links = {"en_url": _relative(here), "es_url": _relative(here.include_query_params(lang="es"))}
    if wanted(request):
        return templates.TemplateResponse(name, {**context, **links, "lang": "es", "og_title": "BillKarma en español", "og_description": "Revisión de facturas de hospital."})
    return english_templates.TemplateResponse(name, {**context, **links})


def _relative(url) -> str:
    return f"{url.path}?{url.query}" if url.query else url.path


def error_page(request: Request, message: str, status_code: int = 404):
    return templates.TemplateResponse("es_error.html", {"request": request, "lang": "es", "en_url": "/", "message": say(message) or message}, status_code=status_code)


@router.get("/es/escanear/", response_class=HTMLResponse)
async def es_scan(request: Request):
    return templates.TemplateResponse("scan.html", spanish_context(
        request, "/scan", es_url="/es/escanear/", report_price=report.price_text(),
        og_title="Revisar mi factura de hospital gratis | BillKarma",
        og_description="Suba una foto o un PDF de su factura de hospital y vea qué cargos vale la pena preguntar. Comparamos cada uno con lo que paga Medicare. Gratis y sin cuenta."))


@router.get("/es/pegar-factura/", response_class=HTMLResponse)
async def es_paste(request: Request):
    title = "Pegue los cargos de su factura y revíselos gratis | BillKarma"
    description = "No necesita foto. Copie los cargos del sitio web del hospital, péguelos aquí y vea cuáles vale la pena preguntar. Gratis y sin cuenta."
    return templates.TemplateResponse("paste_bill.html", spanish_context(
        request, PASTE_EN_PATH, es_url="/es/pegar-factura/", report_price=report.price_text(), max_chars=config.PASTE_MAX_CHARS,
        page_title=title, og_title=title, meta_description=description, og_description=description))
