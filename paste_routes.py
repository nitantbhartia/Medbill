"""The page where people paste a bill's charges instead of photographing it."""

from __future__ import annotations

import re

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel

import config
import feature_flags
import pasted_bill
import report
import scan_pipeline
from access_control import get_or_create_session_id, grant_bill_access, set_session_cookie
from api import _check_tools_rate_limit, _request_client_key
from compliance import log_audit
from es_pages import hreflang_links_for_english, spanish_url
from referrals import valid_referral
from web_templates import Templates

router = APIRouter()
templates = Templates(directory="templates")
templates.env.globals["config"] = config
templates.env.globals["appeals_open"] = lambda: feature_flags.is_on("appeals")
PATH = "/paste-bill"


class Pasted(BaseModel):
    text: str
    zip_code: str
    hospital: str = ""


@router.get(PATH, response_class=HTMLResponse)
async def paste_page(request: Request):
    return templates.TemplateResponse("paste_bill.html", {
        "request": request,
        "report_price": report.price_text(),
        "max_chars": config.PASTE_MAX_CHARS,
        "canonical_url": f"{config.APP_URL.rstrip('/')}{PATH}",
        "hreflang_links": hreflang_links_for_english(PATH),
        "es_url": spanish_url(PATH),
        "page_title": "Paste Your Hospital Bill to Check It Free | BillKarma",
        "og_title": "Paste your hospital bill and check it free",
        "meta_description": "No photo needed. Copy the charges from your hospital's website, paste them here, and see which ones are worth asking about. Free, no account.",
    })


@router.post("/api/paste-bill")
def paste_bill(request: Request, pasted: Pasted):
    if not re.fullmatch(r"\d{5}", pasted.zip_code.strip()):
        raise HTTPException(400, "Enter the 5-digit ZIP code where you had the care.")
    if len(pasted.text) > config.PASTE_MAX_CHARS:
        raise HTTPException(400, "That's too much text to check at once. Paste only the charges.")
    if not _check_tools_rate_limit(_request_client_key(request)):
        raise HTTPException(429, "That's a lot of checks in an hour. Wait a bit, then try again.")
    try:
        bill_id = pasted_bill.save(pasted.text, pasted.zip_code.strip(), pasted.hospital, valid_referral(request.cookies.get(config.REFERRAL_COOKIE_NAME)))
    except pasted_bill.NothingToCheck as exc:
        raise HTTPException(400, str(exc)) from exc
    except scan_pipeline.AnalysisFailed as exc:
        raise HTTPException(500, "We read your charges but couldn't check them. Please try again in a minute.") from exc
    session_id, _ = get_or_create_session_id(request)
    grant_bill_access(session_id, bill_id)
    log_audit(action="paste_and_analyze", resource_type="bill", resource_id=str(bill_id), bill_id=bill_id)
    response = JSONResponse({"status": "ok", "data": {"next": f"/confirm/{bill_id}"}})
    set_session_cookie(response, session_id)
    return response
