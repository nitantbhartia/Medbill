"""Spanish pages for insurance appeals: /es/apelaciones/ and a guide to the English case pages.

The upload form posts to the same /appeals/start as the English page, with lang=es. The case pages and the appeal
letter stay in English: insurers process appeals in English. Machine-drafted Spanish: needs native review.
"""

from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse, RedirectResponse

import config
import feature_flags
from db import get_db
from es_pages import APPEALS_EN_PATH, _absolute, _require_appeals_enabled, json_ld, spanish_context, templates

router = APIRouter(dependencies=[Depends(_require_appeals_enabled)])

LANDING_PATH = "/es/apelaciones/"
CASE_HELP_PATH = "/es/apelaciones/su-caso/"

# /appeals/start's English errors, by status code. The details stay on the English page.
ERRORS = {
    400: "No pudimos leer esos archivos. Suba de 1 a {max_files} fotos claras de cada página, o el PDF de la carta.",
    422: "Esto no parece una negación del seguro. Suba la carta o el estado de cuenta de su aseguradora. Si es una factura de un hospital o un médico, revísela en /es/escanear/.",
    429: "Demasiados intentos. Intente de nuevo más tarde.",
    503: "Las apelaciones no están disponibles en este momento. Intente de nuevo más tarde.",
}


def faqs(letter_price: float, all_in_price: float) -> list[tuple[str, str]]:
    return [
        ("¿Qué revisa BillKarma gratis?",
         "Suba su carta de negación o el estado de cuenta de su seguro (EOB). Leemos la razón que le dieron, los códigos y las "
         "fechas, y le mostramos qué significa la negación, su fecha límite para apelar y qué hace fuerte una apelación. Esa parte es gratis."),
        ("¿Qué recibo si pago?",
         f"Por ${letter_price:.2f} recibe una carta de apelación escrita según la razón que le dieron y las reglas de su plan, lista "
         f"para descargar en PDF con sus páginas. Por ${all_in_price:.0f} también la enviamos por usted por correo certificado de USPS "
         "o por fax, y recibe una nota para pedir al proveedor que detenga el cobro, la solicitud para el siguiente nivel si vuelven a "
         "decir que no y recordatorios por correo electrónico."),
        ("¿Por qué la carta de apelación está en inglés?",
         "Porque las aseguradoras procesan las apelaciones en inglés. Una carta en inglés llega directo a quien decide, sin esperar "
         "una traducción. Usted puede pedirle a su plan ayuda gratis en español, como un intérprete por teléfono y avisos en español."),
        ("¿Cuánto tiempo tengo para apelar?",
         "La mayoría de los planes de trabajo y del mercado de seguros (marketplace) le dan 180 días desde la negación. Medicare Original "
         "le da 120 días y Medicare Advantage, 65 días. En Medicaid depende de su estado. Si su carta dice otra fecha, vale la de su carta."),
        ("¿Esto es asesoría legal?",
         "No. BillKarma no es un bufete de abogados. Le damos información general y escribimos una carta que usted envía a su "
         "propio nombre. No lo representamos."),
    ]


def _faq_json(items: list[tuple[str, str]]) -> str:
    return json_ld({
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "inLanguage": "es",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items],
    })


def landing(request: Request, error: str = "", status_code: int = 200) -> HTMLResponse:
    letter_price, all_in_price = config.WEB_APPEAL_LETTER_CENTS / 100, config.WEB_APPEAL_ALL_IN_CENTS / 100
    items = faqs(letter_price, all_in_price)
    open_now = feature_flags.is_on("appeals")
    title = "Apelar una negación del seguro médico | BillKarma"
    description = "Suba su carta de negación del seguro. Le decimos por qué dijeron que no, su fecha límite y le escribimos la carta de apelación."
    context = spanish_context(
        request, APPEALS_EN_PATH, error=error, open=open_now, faqs=items, faq_json=_faq_json(items),
        letter_price=letter_price, all_in_price=all_in_price, page_title=title, og_title=title,
        og_description=description, meta_description=description,
    )
    if not open_now:
        context["meta_robots"] = "noindex, follow"  # out of the sitemap too, like /appeals/
    return templates.TemplateResponse("es_appeals_landing.html", context, status_code=status_code)


def landing_after_error(request: Request, status_code: int) -> HTMLResponse:
    """The Spanish page again, for an upload from it that /appeals/start turned down."""
    message = ERRORS.get(status_code, ERRORS[400]).format(max_files=config.WEB_APPEAL_MAX_FILES)
    return landing(request, message, status_code)


def remember_spanish(appeal_id: int) -> None:
    """The case was started from the Spanish page, so its English pages point to the Spanish guide to them."""
    with get_db() as db:
        db.execute("UPDATE device_appeals SET lang = 'es' WHERE id = ?", (appeal_id,))


@router.get("/es/apelaciones", include_in_schema=False)
async def landing_no_slash():
    return RedirectResponse(LANDING_PATH, status_code=301)


@router.get(LANDING_PATH, response_class=HTMLResponse)
async def landing_page(request: Request):
    return landing(request)


@router.get(CASE_HELP_PATH, response_class=HTMLResponse)
async def case_help(request: Request):
    title = "Su caso de apelación: guía en español | BillKarma"
    context = spanish_context(request, APPEALS_EN_PATH, page_title=title, og_title=title,
                              og_description="Qué significa cada parte de la página de su apelación, que está en inglés, y cómo pedir ayuda en español a su seguro.")
    context.update(canonical_url=_absolute(CASE_HELP_PATH), hreflang_links=[], meta_robots="noindex, follow", en_url="/appeals/")
    return templates.TemplateResponse("es_appeals_case_help.html", context)
