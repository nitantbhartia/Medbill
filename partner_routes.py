"""The partner channel: the embeddable denial-check widget, the /partners/ page with its copy-paste snippet, and a
printable flyer. A partner is only a code on a link (config.PARTNER_REF_PATTERN); nothing about them or their
members is stored. The widget sends people to /appeals/start in a new tab, so no upload or health detail ever
happens inside someone else's page."""

from urllib.parse import urlencode

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

import config
import feature_flags
from referrals import valid_partner_ref

router = APIRouter()
templates = Jinja2Templates(directory="templates")
templates.env.globals["config"] = config
templates.env.globals["appeals_open"] = lambda: feature_flags.is_on("appeals")

THEMES = ("light", "dark", "auto")
SIZES = ("regular", "compact")
EXAMPLE_REF = "your-org"


def _base() -> str:
    return config.APP_URL.rstrip("/")


def appeal_link(ref: str | None) -> str:
    """The plain link a partner shares: the denial check, carrying their code."""
    return f"{_base()}/appeals/start" + (f"?{urlencode({'ref': ref})}" if ref else "")


def widget_url(ref: str | None, theme: str = "light", size: str = "regular") -> str:
    params = {"ref": ref} if ref else {}
    params.update({key: value for key, value in (("theme", theme), ("size", size)) if value not in ("light", "regular")})
    return f"{_base()}/embed/denial-check" + (f"?{urlencode(params)}" if params else "")


def embed_snippet(ref: str | None, theme: str = "light", size: str = "regular") -> str:
    """Copy-paste iframe HTML. The sandbox lets the form open BillKarma in a new tab and nothing else: no scripts,
    no access to the partner's page, and no cookies inside the frame."""
    height = config.DENIAL_WIDGET_HEIGHT[size]
    return (f'<iframe src="{widget_url(ref, theme, size)}" title="Check your insurance denial" width="100%" '
            f'height="{height}" style="border:0;max-width:440px" loading="lazy" referrerpolicy="no-referrer" '
            f'sandbox="allow-forms allow-popups allow-popups-to-escape-sandbox"></iframe>')


@router.get("/embed/denial-check", response_class=HTMLResponse)
async def denial_check_widget(request: Request, ref: str = "", theme: str = "light", size: str = "regular"):
    """The widget. No cookies, no analytics, no outside fonts or scripts; the security middleware allows any site to frame /embed/."""
    return templates.TemplateResponse("embed_denial_check.html", {
        "request": request,
        "ref": valid_partner_ref(ref),
        "theme": theme if theme in THEMES else "light",
        "compact": size == "compact",
        "start_url": f"{_base()}/appeals/start",
    })


@router.get("/partners/", response_class=HTMLResponse)
async def partners_page(request: Request, org: str = "", theme: str = "light", size: str = "regular"):
    """`org`, not `ref`: a partner trying out codes here must not be counted as a visitor their own link sent."""
    ref = valid_partner_ref(org)
    theme = theme if theme in THEMES else "light"
    size = size if size in SIZES else "regular"
    shown = ref or EXAMPLE_REF
    return templates.TemplateResponse("partners.html", {
        "request": request,
        "org": ref or "",
        "org_error": bool(org.strip()) and not ref,
        "theme": theme,
        "size": size,
        "snippet": embed_snippet(shown, theme, size),
        "preview_url": widget_url(ref, theme, size),
        "preview_height": config.DENIAL_WIDGET_HEIGHT[size],
        "link": appeal_link(shown),
        "scan_link": f"{_base()}/scan?{urlencode({'ref': shown})}",
        "flyer_url": f"/partners/flyer?{urlencode({'org': shown})}",
        "letter_price": config.WEB_APPEAL_LETTER_CENTS / 100,
        "all_in_price": config.WEB_APPEAL_ALL_IN_CENTS / 100,
        "canonical_url": f"{_base()}/partners/",
        "og_title": "Help your members appeal insurance denials | BillKarma Partners",
        "meta_description": "A free denial-check widget and link for patient advocacy groups, foundations, clinics, benefits teams "
                            "and patient communities. No cost to partners, no names stored.",
    })


@router.get("/partners/flyer", response_class=HTMLResponse)
async def partner_flyer(request: Request, org: str = ""):
    """A one-page flyer to print, with the partner's link written out. There is no QR code: no QR library is installed."""
    ref = valid_partner_ref(org)
    return templates.TemplateResponse("partner_flyer.html", {
        "request": request,
        "link": appeal_link(ref),
        "short_link": appeal_link(ref).removeprefix("https://"),
        "meta_robots": "noindex, nofollow",
    })
