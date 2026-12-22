"""Appeals on the website, at /appeals/. Same engine as the app's Appeals tab: the reader, the rules, the letter,
mailing and faxing. The pages call the app's route functions with this browser's owner id, so both behave the same."""

from __future__ import annotations

import collections
import logging
import time

from fastapi import APIRouter, BackgroundTasks, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse, Response
from fastapi.concurrency import run_in_threadpool
from web_templates import Templates
from starlette.datastructures import UploadFile as StarletteUpload

import appeal_reader
import config
import appeal_rules as rules
import device_appeals
import es_appeals
import feature_flags
import insurer_stats
import mail_letter
import mail_orders
import mobile_appeal_routes as app_routes
import mobile_mail_routes as mail_routes
import payment
import referrals
import scan_limits
import scan_pipeline
import scanner
import web_appeals
from api import _check_rate_limit, _request_client_key
from compliance import log_audit
from es_pages import hreflang_links_for_english

log = logging.getLogger(__name__)
router = APIRouter()
templates = Templates(directory="templates")
templates.env.globals["config"] = config
templates.env.globals["appeals_open"] = lambda: feature_flags.is_on("appeals")


def _pretty_date(value) -> str:
    from datetime import date
    try:
        day = date.fromisoformat(str(value)[:10])
    except ValueError:
        return str(value or "")
    return f"{day:%b} {day.day}, {day.year}"


templates.env.filters["day"] = _pretty_date

ALLOWED = app_routes.READ_TYPES
PRIVATE = {"Cache-Control": "no-store, private"}  # one person's denial, name and IDs: never kept by a browser or a cache


def _base() -> str:
    return config.APP_URL.rstrip("/")


def _owner(request: Request) -> str | None:
    return web_appeals.owner_for(request.cookies.get(config.WEB_APPEAL_COOKIE))


def _case(request: Request, appeal_id: int) -> tuple[str, dict]:
    owner = _owner(request)
    case = device_appeals.get(owner, appeal_id) if owner else None
    if not case:
        raise HTTPException(404, "Appeal not found")
    return owner, case


def _data(result: dict) -> dict:
    return result["data"]


def _facts() -> list[dict]:
    overall = insurer_stats.national()
    return [
        {"number": f"{round(overall['denial_rate'] * 100)}%" if overall else "20%",
         "text": "of in-network claims were denied by HealthCare.gov insurers" + (f" in {overall['year']}" if overall else " in 2023"),
         "source": insurer_stats.SOURCE if overall else "KFF analysis of CMS data"},
        {"number": "Under 1%", "text": "of denied claims were appealed", "source": "KFF analysis of CMS data"},
        {"number": "180 days", "text": "is how long most job-based and marketplace plans give you to appeal",
         "source": "29 CFR 2560.503-1 and 45 CFR 147.136"},
    ]


def _sending(owner: str | None) -> dict:
    return {"mail": app_routes._mail_on(owner or ""), "fax": app_routes._fax_on(owner or "")}


def _cross_site(request: Request) -> bool:
    """A form posted from another site. Its cookies don't come with it (SameSite=Lax), but the new cookie we'd set would
    replace this browser's key and lose its appeals, so such a post is refused."""
    if request.headers.get("sec-fetch-site") == "cross-site":
        return True
    origin = request.headers.get("origin")
    if not origin or origin == "null":
        return False
    from urllib.parse import urlparse
    return urlparse(origin).netloc not in (request.headers.get("host"), urlparse(_base()).netloc)


def _landing(request: Request, error: str = "", status_code: int = 200) -> HTMLResponse:
    if getattr(request.state, "lang", "") == "es" and config.ES_PAGES_ENABLED and config.ES_APPEALS_ENABLED:
        return es_appeals.landing_after_error(request, status_code)
    owner = _owner(request)
    mine = [device_appeals.summary(case) for case in device_appeals.for_device(owner)] if owner else []
    return templates.TemplateResponse("web_appeals_landing.html", {
        "request": request, "error": error, "facts": _facts(), "mine": mine,
        "open": feature_flags.is_on("appeals", owner or ""), "code": request.query_params.get("code", "")[:12],
        "letter_price": config.WEB_APPEAL_LETTER_CENTS / 100, "all_in_price": config.WEB_APPEAL_ALL_IN_CENTS / 100,
        "sending": _sending(owner),
        "canonical_url": f"{_base()}/appeals/", "hreflang_links": hreflang_links_for_english("/appeals/"),
        "og_title": "Appeal an Insurance Denial | BillKarma",
        "og_description": "Upload your denial letter. See why they said no, your deadline, and get an appeal letter written for you.",
        "meta_description": "Upload your insurance denial letter. BillKarma finds the reason, your deadline and what to send, then writes your appeal letter.",
        "meta_robots": "index, follow",
    }, status_code=status_code)


@router.get("/appeals", include_in_schema=False)
async def appeals_no_slash():
    return RedirectResponse("/appeals/", status_code=301)


@router.get("/appeals/", response_class=HTMLResponse)
async def landing(request: Request):
    return _landing(request)


@router.get("/appeals/start", response_class=HTMLResponse)
async def start_page(request: Request):
    return _landing(request)


@router.post("/appeals/start")
async def start(request: Request):
    """Read the denial the person uploaded and open their case. Nothing is charged here."""
    if _cross_site(request):
        return _landing(request, "Upload your letter from this page.", 403)
    try:
        form = await request.form(max_files=config.WEB_APPEAL_MAX_FILES + 5)
    except Exception:  # a malformed or oversized form
        return _landing(request, f"Choose between 1 and {config.WEB_APPEAL_MAX_FILES} photos or a PDF of your letter.", 400)
    # A form sent with no file chosen has an empty part, which arrives as text rather than a file.
    pages = [page for page in form.getlist("pages") if isinstance(page, StarletteUpload)]
    lang = str(form.get("lang") or "")
    request.state.lang = lang  # from /es/apelaciones/: errors go back to the Spanish page
    key = request.cookies.get(config.WEB_APPEAL_COOKIE)
    owner = web_appeals.owner_for(key)
    if not owner:
        key = web_appeals.new_browser_key()
        owner = web_appeals.owner_for(key)
    if not feature_flags.is_on("appeals", owner):
        return _landing(request, "Appeals aren't open yet. Check back soon.", 503)
    pages = [page for page in pages if page.filename]
    if not pages or len(pages) > config.WEB_APPEAL_MAX_FILES:
        return _landing(request, f"Choose between 1 and {config.WEB_APPEAL_MAX_FILES} photos or a PDF of your letter.", 400)
    ip = _request_client_key(request)
    if not _check_rate_limit(f"web-appeal-scan:{ip}"):
        return _landing(request, "Too many tries. Try again in an hour.", 429)
    try:
        images = await app_routes._pages(pages, ALLOWED)
        scan_limits.check_and_count(f"appeal:{owner}", f"appeal-ip:{ip}", config.APPEAL_SCANS_PER_DAY, config.WEB_APPEAL_SCANS_PER_IP_PER_DAY)
    except HTTPException as exc:
        if exc.status_code == 429:  # the shared limits speak of bill checks
            return _landing(request, "You've checked as many letters as we can read today. Please come back tomorrow, "
                                     "or email support@billkarma.app if you need more.", 429)
        return _landing(request, str(exc.detail), exc.status_code)
    try:
        found = await scan_pipeline.in_background(appeal_reader.read, images, "")
    except scanner.ScannerNotConfigured:
        return _landing(request, "Reading letters is unavailable right now. Please try again later.", 503)
    except appeal_reader.NotInsurance:
        return _landing(request, "This doesn't look like an insurance denial. Try the letter or statement from your insurer. "
                                 "If it's a bill from a hospital or doctor, check it at billkarma.app/scan.", 422)
    except ValueError:
        return _landing(request, "We couldn't read that. Try clearer photos in good light, or the PDF.", 400)
    partner = referrals.valid_partner_ref(request.cookies.get(config.REFERRAL_COOKIE_NAME))
    appeal_id = device_appeals.create(owner, found, source="web", referral_code=partner)
    if lang == "es":
        es_appeals.remember_spanish(appeal_id)
    try:
        app_routes._keep(appeal_id, "denial", images)
    except HTTPException:
        pass  # a PDF or an odd photo still made a case; the person has their own copy to attach
    scan_limits.count_success(f"appeal:{owner}")
    log_audit(action="web_appeal_scanned", resource_type="device_appeal", resource_id=str(appeal_id))
    response = RedirectResponse(f"/appeals/case/{appeal_id}", status_code=303)
    _set_cookie(response, config.WEB_APPEAL_COOKIE, key, config.WEB_APPEAL_COOKIE_DAYS * 86400)
    _set_cookie(response, config.WEB_APPEAL_PRIVATE_COOKIE, web_appeals.seal_private(appeal_id, found), 86400)
    return response


def _set_cookie(response: Response, name: str, value: str, max_age: int) -> None:
    response.set_cookie(name, value, max_age=max_age, httponly=True, secure=not config.DEBUG, samesite="lax", path="/appeals")


def _case_page(request: Request, owner: str, case: dict, message: str = "", error: str = "", status_code: int = 200) -> HTMLResponse:
    view = device_appeals.view(case)
    return templates.TemplateResponse("web_appeal_case.html", {
        "request": request, "a": view, "case": case, "message": message, "error": error,
        "plan": case.get("web_plan"), "has_email": bool(case.get("web_email")),
        "letter_price": config.WEB_APPEAL_LETTER_CENTS / 100, "all_in_price": config.WEB_APPEAL_ALL_IN_CENTS / 100,
        "sending": _sending(owner), "prepaid": web_appeals.prepaid_order(case),
        "today": device_appeals._today().isoformat(),
        "reasons": [(key, title) for key, (title, _, _) in rules.CATEGORIES.items() if key != "other"],
        "meta_robots": "noindex, nofollow",
    }, status_code=status_code, headers=PRIVATE)


@router.get("/appeals/case/{appeal_id}", response_class=HTMLResponse)
async def case_page(request: Request, appeal_id: int):
    owner, case = _case(request, appeal_id)
    messages = {"email": "Saved. We'll email you before your deadline.", "sent": "Saved.", "undone": "Taken back.",
                "linked": "Saved. We emailed you a link that opens this appeal on any device.",
                "opened": "Your appeal is open in this browser now.",
                "mailed": "Your letter is on its way to the printer. We'll update this page when USPS has it.",
                "faxed": "Your fax is being sent. This page updates when their fax machine confirms it."}
    return _case_page(request, owner, case, messages.get(request.query_params.get("done", ""), ""))


_email_saves: dict[int, list[float]] = collections.defaultdict(list)
EMAIL_SAVES_PER_DAY = 5


def _email_save_allowed(appeal_id: int) -> bool:
    """Each save of a paid appeal emails its link: a few a day covers typos, not a stream of mail to any address."""
    now = time.monotonic()
    recent = [t for t in _email_saves[appeal_id] if now - t < 86400]
    _email_saves[appeal_id] = recent
    if len(recent) >= EMAIL_SAVES_PER_DAY:
        return False
    recent.append(now)
    return True


@router.post("/appeals/case/{appeal_id}/email")
async def save_email(request: Request, appeal_id: int):
    owner, case = _case(request, appeal_id)
    if not _email_save_allowed(appeal_id):
        return _case_page(request, owner, case, error="You've changed the email a few times today. Please try again tomorrow.",
                          status_code=429)
    email = str((await request.form()).get("email") or "")
    if not web_appeals.save_email(appeal_id, email):
        return _case_page(request, owner, case, error="Enter an email address like name@example.com.", status_code=400)
    log_audit(action="web_appeal_email_saved", resource_type="device_appeal", resource_id=str(appeal_id))
    if case.get("unlocked_at"):  # bought without an email Stripe could give us: send the link back now
        token = web_appeals.link_token(appeal_id, request.cookies.get(config.WEB_APPEAL_COOKIE) or "")
        if web_appeals.email_link(appeal_id, token):
            return RedirectResponse(f"/appeals/case/{appeal_id}?done=linked", status_code=303)
    return RedirectResponse(f"/appeals/case/{appeal_id}?done=email", status_code=303)


@router.post("/appeals/case/{appeal_id}/checkout")
async def checkout(request: Request, appeal_id: int):
    owner, case = _case(request, appeal_id)
    plan = str((await request.form()).get("plan") or "")
    if plan not in web_appeals.PLANS:
        raise HTTPException(400, "Choose a plan")
    upgrade = plan == "all_in" and case.get("web_plan") == "letter" and not case.get("sent_on")
    if case.get("unlocked_at") and not upgrade:
        return RedirectResponse(f"/appeals/case/{appeal_id}/letter", status_code=303)
    if plan == "all_in" and not any(_sending(owner).values()):
        return _case_page(request, owner, case, error="Sending for you isn't available right now. The letter is.", status_code=409)
    if not config.STRIPE_SECRET_KEY:
        return _case_page(request, owner, case, error="Payments aren't available right now. Please try again later.", status_code=503)
    if not _check_rate_limit(f"web-appeal-checkout:{_request_client_key(request)}", 20):
        return _case_page(request, owner, case, error="Too many tries. Try again later.", status_code=429)
    try:
        session = web_appeals.checkout(case, plan, success_url=f"{_base()}/appeals/case/{appeal_id}/paid?session_id={{CHECKOUT_SESSION_ID}}",
                                       cancel_url=f"{_base()}/appeals/case/{appeal_id}", email=case.get("web_email") or "")
    except (RuntimeError, OSError):
        return _case_page(request, owner, case, error="We couldn't open the payment page. You haven't been charged.", status_code=502)
    web_appeals.remember_link(appeal_id, request.cookies.get(config.WEB_APPEAL_COOKIE) or "")
    log_audit(action="web_appeal_checkout", resource_type="device_appeal", resource_id=str(appeal_id), metadata={"plan": plan})
    return RedirectResponse(session["url"], status_code=303)


@router.get("/appeals/case/{appeal_id}/paid")
async def paid(request: Request, appeal_id: int, session_id: str = ""):
    """Stripe sends the buyer here. The webhook unlocks the case too; both are safe to repeat."""
    _, case = _case(request, appeal_id)
    if session_id and case.get("unlock_key") != f"stripe:{session_id}":  # also an upgrade to done for you
        try:
            session = payment.get_session(session_id)
            if str((session.get("metadata") or {}).get("appeal_id") or "") == str(appeal_id):
                await run_in_threadpool(web_appeals.record_payment, session)
        except (RuntimeError, OSError):
            log.error("Couldn't confirm a web appeal checkout")
    return RedirectResponse(f"/appeals/case/{appeal_id}/letter", status_code=303)


# ── The letter ──

def _letter_page(request: Request, owner: str, case: dict, form: dict, letter_text: str = "", error: str = "",
                 status_code: int = 200) -> HTMLResponse:
    view = device_appeals.view(case)
    recipient = app_routes._split_appeal_address(case.get("appeal_address")) or {}
    return templates.TemplateResponse("web_appeal_letter.html", {
        "request": request, "a": view, "case": case, "form": form, "letter_text": letter_text, "error": error,
        "blanks": mail_letter.blanks_left(letter_text) if letter_text else [], "recipient": {**recipient, **form.get("recipient", {})},
        "sending": _sending(owner) if web_appeals.includes_sending(case) else {"mail": False, "fax": False},
        "plan_all_in": web_appeals.includes_sending(case),
        "prepaid": web_appeals.prepaid_order(case), "meta_robots": "noindex, nofollow",
    }, status_code=status_code, headers=PRIVATE)


def _form(raw) -> dict:
    form = {key: " ".join(str(raw.get(key) or "").split())[:80] for key in ("name", "member_id", "claim_number", "fax")}
    form["attachments"] = [int(value) for value in raw.getlist("attachments") if str(value).isdigit()] if hasattr(raw, "getlist") else []
    for who in ("sender", "recipient"):
        form[who] = {field: " ".join(str(raw.get(f"{who}_{field}") or "").split()) for field in mail_routes.ADDRESS_FIELDS}
    return form


@router.get("/appeals/case/{appeal_id}/letter", response_class=HTMLResponse)
async def letter_page(request: Request, appeal_id: int):
    owner, case = _case(request, appeal_id)
    if not case.get("unlocked_at"):
        return RedirectResponse(f"/appeals/case/{appeal_id}#choose", status_code=303)
    private = web_appeals.open_private(request.cookies.get(config.WEB_APPEAL_PRIVATE_COOKIE), appeal_id)
    form = {"name": private.get("patient_name", ""), "member_id": private.get("member_id", ""),
            "claim_number": private.get("claim_number", ""), "attachments": [item["id"] for item in device_appeals.files(appeal_id)],
            "sender": {"name": private.get("patient_name", "")}, "recipient": {}, "fax": case.get("appeal_fax") or ""}
    return _letter_page(request, owner, case, form)


@router.post("/appeals/case/{appeal_id}/letter", response_class=HTMLResponse)
async def write_letter(request: Request, appeal_id: int):
    owner, case = _case(request, appeal_id)
    if not case.get("unlocked_at"):
        return RedirectResponse(f"/appeals/case/{appeal_id}#choose", status_code=303)
    form = _form(await request.form())
    try:
        data = _data(app_routes.letter(appeal_id, {**form, "sender": None, "recipient": None}, device_id=owner))
    except HTTPException as exc:
        return _letter_page(request, owner, case, form, error=str(exc.detail), status_code=exc.status_code)
    return _letter_page(request, owner, case, form, data["letter_text"])


@router.post("/appeals/case/{appeal_id}/pdf")
async def letter_pdf(request: Request, appeal_id: int):
    owner, _ = _case(request, appeal_id)
    raw = await request.form()
    form = _form(raw)
    try:
        # Drawing the PDF is slow; run it off the event loop so other requests keep moving.
        response = await run_in_threadpool(app_routes.pdf, appeal_id,
                                           {"letter_text": str(raw.get("letter_text") or ""), "attachments": form["attachments"]},
                                           device_id=owner)
    except HTTPException as exc:
        raise HTTPException(exc.status_code, exc.detail) from exc
    log_audit(action="web_appeal_pdf", resource_type="device_appeal", resource_id=str(appeal_id))
    response.headers.update(PRIVATE)
    return response


@router.post("/appeals/case/{appeal_id}/send")
async def send(request: Request, appeal_id: int, background: BackgroundTasks):
    """The all-in plan's mailing or fax: same checks as a paid order in the app, then out it goes."""
    owner, case = _case(request, appeal_id)
    raw = await request.form()
    form = _form(raw)
    text = str(raw.get("letter_text") or "").strip()
    channel = raw.get("channel")
    sending = _sending(owner)

    def fail(message: str, status_code: int = 400) -> HTMLResponse:
        return _letter_page(request, owner, case, form, text, error=message, status_code=status_code)

    if not web_appeals.includes_sending(case):
        return fail("Sending is part of the done-for-you plan.", 402)
    if channel not in ("mail", "fax") or not sending.get(channel):
        return fail("That way of sending isn't available right now. Download the PDF instead.", 503)
    if raw.get("consent") != "yes":
        return fail("Tick the box to confirm the letter and the address are right.")
    if not text:
        return fail("Your letter is empty. Write it again, then send it.")
    if case.get("sent_on"):
        return fail("This appeal is already marked as sent.", 409)
    if any(order["status"] in mail_orders.IN_PROGRESS for order in device_appeals.mail_orders_for(appeal_id)):
        return fail("This appeal is already on its way.", 409)
    if not _check_rate_limit(f"web-appeal-send:{owner}", config.MAIL_CHECKS_PER_HOUR):
        return fail("Too many tries. Try again later.", 429)
    try:
        if channel == "fax":
            final, to, chosen, pages = app_routes._fax_paper(case, {"letter_text": text, "fax": form["fax"], "attachments": form["attachments"]})
            if pages > config.FAX_MAX_PAGES:
                return fail(f"We can fax up to {config.FAX_MAX_PAGES} pages. Attach fewer pages.")
            sender, recipient = {}, {"fax": to}
        else:
            final, sender, recipient, chosen, pages = app_routes._paper(case, {"letter_text": text, "sender": form["sender"],
                                                                               "recipient": form["recipient"], "attachments": form["attachments"]})
            if pages > config.APPEAL_MAIL_MAX_PAGES:
                return fail(f"We can mail up to {config.APPEAL_MAIL_MAX_PAGES} pages. Attach fewer pages.")
            if characters := mail_routes._unprintable(final, sender, recipient):
                return fail(f"We can't print these characters: {' '.join(characters[:10])}. Use English letters instead.")
            for address, who in ((sender, "your"), (recipient, "your insurer's")):
                if mail_routes._check_with_lob(address, owner, request)["result"] == "undeliverable":
                    return fail(f"USPS can't deliver to {who} address. Check it and try again.")
        if mail_letter.blanks_left(final):
            return fail("Fill in the blanks in your letter first.")
        order_id = web_appeals.send_included(case, final, sender, recipient, [item["id"] for item in chosen], pages, channel)
    except HTTPException as exc:
        return fail(str(exc.detail), exc.status_code)
    except FileExistsError:
        return fail("Your included sending was already used.", 409)
    background.add_task(mail_orders.submit, order_id)
    log_audit(action=f"web_appeal_{channel}_sent", resource_type="device_appeal", resource_id=str(appeal_id), metadata={"pages": pages})
    return RedirectResponse(f"/appeals/case/{appeal_id}?done={'faxed' if channel == 'fax' else 'mailed'}", status_code=303)


# ── After the letter ──

@router.get("/appeals/case/{appeal_id}/text/{kind}")
async def extra_text(request: Request, appeal_id: int, kind: str):
    """The hold-my-bill note and the next-level request come with the done-for-you plan; the urgent-call script and the
    cover letter for what the insurer asked for are free."""
    owner, case = _case(request, appeal_id)
    if kind not in ("billing_hold", "next_level", "urgent_call", "second_appeal", "info_reply"):
        raise HTTPException(404, "Not found")
    if kind not in ("urgent_call", "info_reply") and not web_appeals.includes_sending(case):
        return RedirectResponse(f"/appeals/case/{appeal_id}#choose", status_code=303)
    private = web_appeals.open_private(request.cookies.get(config.WEB_APPEAL_PRIVATE_COOKIE), appeal_id)
    try:
        text = _data(app_routes.text_for(appeal_id, kind, {"name": private.get("patient_name", ""),
                                                           "claim_number": private.get("claim_number", ""),
                                                           "member_id": private.get("member_id", "")}, device_id=owner))["text"]
    except HTTPException as exc:
        text = str(exc.detail)
    return Response(text, media_type="text/plain; charset=utf-8", headers={"Cache-Control": "no-store"})


@router.post("/appeals/case/{appeal_id}/event")
async def record(request: Request, appeal_id: int):
    """"I sent it" and "They answered", the same steps as the app."""
    owner, case = _case(request, appeal_id)
    raw = await request.form()
    payload = {key: raw.get(key) for key in ("kind", "channel", "decision", "on", "status", "act_by") if raw.get(key)}
    if payload.get("kind") != "sent" and payload.get("kind") != "remaining_closed" and not payload.get("on"):
        return _case_page(request, owner, case, error="Add the date from the letter.", status_code=400)  # never guessed
    details = str(raw.get("details") or "").strip()
    if payload.get("decision") == "partial" and details:
        payload["remaining_part"] = details
    if payload.get("decision") == "more_info":  # the page asks for one line and one date, whichever answer it was
        payload.update(info_other=[details] if details else [], info_due=payload.pop("act_by", None))
    try:
        app_routes.add_event(appeal_id, payload, device_id=owner)
    except HTTPException as exc:
        return _case_page(request, owner, case, error=str(exc.detail), status_code=exc.status_code)
    if payload.get("kind") == "sent":
        device_appeals.remove_denial_pages(appeal_id)  # they have their PDF; our copies of the denial go
    return RedirectResponse(f"/appeals/case/{appeal_id}?done=sent", status_code=303)


@router.post("/appeals/case/{appeal_id}/undo")
async def undo(request: Request, appeal_id: int):
    owner, case = _case(request, appeal_id)
    event_id = str((await request.form()).get("event_id") or "")
    try:
        app_routes.undo_event(appeal_id, {"event_id": int(event_id) if event_id.isdigit() else None}, device_id=owner)
    except HTTPException:
        return _case_page(request, owner, case, error="This appeal has changed since. Check it below.", status_code=409)
    return RedirectResponse(f"/appeals/case/{appeal_id}?done=undone", status_code=303)


@router.post("/appeals/case/{appeal_id}/reason")
async def reason(request: Request, appeal_id: int):
    """When we couldn't tell the reason from the letter, the person picks it, the same step as the app's."""
    owner, case = _case(request, appeal_id)
    if case.get("sent_on"):
        return _case_page(request, owner, case, error="Your appeal has already gone out.", status_code=409)
    try:
        edits = device_appeals.clean_edits({"category": str((await request.form()).get("category") or "")})
    except ValueError as exc:
        return _case_page(request, owner, case, error=str(exc), status_code=400)
    device_appeals.update(appeal_id, edits)
    return RedirectResponse(f"/appeals/case/{appeal_id}", status_code=303)


@router.post("/appeals/case/{appeal_id}/timing")
async def timing(request: Request, appeal_id: int):
    """Care they haven't had yet, and need soon: the fast (72-hour) appeal. The same choice as the app's."""
    owner, case = _case(request, appeal_id)
    chosen = str((await request.form()).get("timing") or "")
    if chosen not in ("pre_service", "urgent") or case.get("timing") not in ("pre_service", "urgent") or case.get("sent_on"):
        return _case_page(request, owner, case, error="This is for care you haven't had yet.", status_code=400)
    device_appeals.update(appeal_id, {"timing": chosen})
    return RedirectResponse(f"/appeals/case/{appeal_id}", status_code=303)


@router.post("/appeals/case/{appeal_id}/delete")
async def delete(request: Request, appeal_id: int):
    owner, _ = _case(request, appeal_id)
    app_routes.delete(appeal_id, device_id=owner)
    return RedirectResponse("/appeals/", status_code=303)


def _link_page(request: Request, token: str, error: str = "", status_code: int = 200) -> HTMLResponse:
    return templates.TemplateResponse("web_appeal_open.html", {
        "request": request, "token": token, "error": error, "meta_robots": "noindex, nofollow"},
        status_code=status_code, headers={**PRIVATE, "Referrer-Policy": "no-referrer"})


@router.get("/appeals/open/{token}", response_class=HTMLResponse)
async def open_link_page(request: Request, token: str):
    """The link from the email after buying. A button, not the visit itself, opens the appeal, so another site can't
    quietly put its own appeals in this browser."""
    if not web_appeals.open_link(token):
        return _link_page(request, "", "This link has expired or doesn't work. If you still have the browser you used, "
                                       "open billkarma.app/appeals there. Otherwise write to support@billkarma.app.", 410)
    return _link_page(request, token)


@router.post("/appeals/open/{token}")
async def open_link(request: Request, token: str):
    opened = web_appeals.open_link(token)
    if not opened or _cross_site(request):
        return _link_page(request, "", "This link has expired or doesn't work.", 410)
    appeal_id, key = opened
    current = request.cookies.get(config.WEB_APPEAL_COOKIE)
    if current and current != key and device_appeals.owned_by(web_appeals.owner_for(current) or ""):
        return _link_page(request, "", "This browser already has other appeals in it, and opening this one would hide them. "
                                          "Open the link in a private window or another browser.", 409)
    log_audit(action="web_appeal_link_opened", resource_type="device_appeal", resource_id=str(appeal_id))
    response = RedirectResponse(f"/appeals/case/{appeal_id}?done=opened", status_code=303)
    _set_cookie(response, config.WEB_APPEAL_COOKIE, key, config.WEB_APPEAL_COOKIE_DAYS * 86400)
    return response


@router.get("/appeals/unsubscribe/{token}", response_class=HTMLResponse)
async def unsubscribe(request: Request, token: str):
    web_appeals.unsubscribe(token)
    return HTMLResponse("<!doctype html><meta name=viewport content='width=device-width'><title>Unsubscribed</title>"
                        "<p style='font-family:system-ui;max-width:520px;margin:64px auto;font-size:18px'>"
                        "You won't get more appeal emails from BillKarma.</p>")
