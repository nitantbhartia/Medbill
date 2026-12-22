"""iOS app API for the Appeals tab: read a denial, triage it, build the case, write the letter, send it, track the answer."""

from __future__ import annotations

import io
import json
import re
from datetime import date, timedelta

from fastapi import APIRouter, Depends, File, Form, HTTPException, Request, UploadFile
from fastapi.concurrency import run_in_threadpool
from fastapi.responses import Response
from PIL import Image, ImageOps

import appeal_case_letter
import appeal_outcomes as outcomes
import appeal_reader
import appeal_rules as rules
import config
import contributors
import device_appeals
import fax_client
import feature_flags
import insurer_stats
import lob_client
import mail_letter
import mail_orders
import mobile_auth
import mobile_mail_routes as mail_routes
import mobile_purchases
import private_uploads
import scan_limits
import scan_pipeline
import scanner
from api import _check_rate_limit, _request_client_key
from compliance import log_audit
from analyzer import get_bill_results
from mobile_routes import ok

router = APIRouter(prefix="/api/m/appeals")
callback_router = APIRouter()  # called by the fax service, not the app
PAGE_TYPES = {"image/jpeg", "image/png"}  # kept pages must print, so the app sends photos and turns PDFs into pages
READ_TYPES = PAGE_TYPES | {"application/pdf", "image/heic", "image/webp"}
EVENTS = {"doctor_asked", "provider_called", "sent", "decision", "next_level", "billing_hold_asked", "second_appeal", "remaining_closed",
          "info_details", "info_item", "info_sent", "review"}
TEXTS = {"next_level", "billing_hold", "urgent_call", "representative", "second_appeal", "info_reply"}
ANSWERS = {"next_level", "second_appeal", "info_reply"}  # letters that answer the insurer's reply, which can carry pages


def _require_enabled(device_id: str) -> None:
    """Off (from /ops/flags) stops new appeals and new purchases; people with an appeal keep what they have."""
    if not feature_flags.is_on("appeals", device_id):
        raise HTTPException(503, "Appeals aren't available yet.")


def _case(device_id: str, appeal_id: int) -> dict:
    case = device_appeals.get(device_id, appeal_id)
    if not case:
        raise HTTPException(404, "Appeal not found")
    return case


async def _pages(pages: list[UploadFile], allowed: set[str]) -> list[tuple[bytes, str]]:
    if not pages or len(pages) > config.APPEAL_MAX_PAGES_PER_UPLOAD:
        raise HTTPException(400, f"Send between 1 and {config.APPEAL_MAX_PAGES_PER_UPLOAD} pages.")
    read = []
    for page in pages:
        mime = (page.content_type or "").split(";")[0].strip().lower()
        data = await page.read()
        if mime not in allowed:
            raise HTTPException(400, "Send photos of the pages (JPG or PNG)." if allowed == PAGE_TYPES else "Upload photos or a PDF.")
        if error := private_uploads.validate_upload(mime, data):
            raise HTTPException(400, error)
        await run_in_threadpool(scanner.check_upload, data, mime)
        read.append((data, mime))
    return read


def _printable_page(data: bytes) -> bytes:
    """A kept page is a real image, at most APPEAL_PAGE_MAX_SIDE pixels on its long side, saved as a JPEG with no metadata.
    Anything that isn't really a JPEG or PNG is refused, whatever the upload claimed."""
    try:
        with Image.open(io.BytesIO(data)) as probe:
            if probe.format not in ("JPEG", "PNG") or probe.width * probe.height > config.APPEAL_PAGE_MAX_PIXELS:
                raise ValueError("not a page")
            probe.load()
            page = ImageOps.exif_transpose(probe).convert("RGB")
    except (OSError, ValueError, Image.DecompressionBombError) as exc:
        raise HTTPException(400, "Send photos of the pages (JPG or PNG).") from exc
    page.thumbnail((config.APPEAL_PAGE_MAX_SIDE, config.APPEAL_PAGE_MAX_SIDE))
    out = io.BytesIO()
    page.save(out, "JPEG", quality=85)
    return out.getvalue()


def _keep(appeal_id: int, role: str, pages: list[tuple[bytes, str]]) -> None:
    kept = [_printable_page(data) for data, mime in pages if mime in PAGE_TYPES]  # all checked before any is saved
    for data in kept:
        device_appeals.add_file(appeal_id, role, private_uploads.save_private_upload("appeals", "image/jpeg", data), "image/jpeg")


@router.get("/intro")
def intro(device_id: str = Depends(mobile_auth.device_from_request)):
    """Numbers for the first screens: real ones from CMS when loaded, else the published KFF figures."""
    overall = insurer_stats.national()
    return ok({
        "enabled": feature_flags.is_on("appeals", device_id),
        "has_appeals": bool(device_appeals.for_device(device_id)),
        "tester_code": feature_flags.tester_code(device_id),
        "national": overall,
        "facts": [
            {"number": f"{round(overall['denial_rate'] * 100)}%" if overall else "20%",
             "text": "of in-network claims were denied by HealthCare.gov insurers" + (f" in {overall['year']}" if overall else " in 2023"),
             "source": insurer_stats.SOURCE if overall else "KFF analysis of CMS data"},
            {"number": "Under 1%", "text": "of denied claims were appealed", "source": "KFF analysis of CMS data"},
            {"number": "180 days", "text": "is how long most job-based and marketplace plans give you to appeal",
             "source": "29 CFR 2560.503-1 and 45 CFR 147.136"},
        ],
        "states": insurer_stats.all_states(),
    })


@router.post("/scan")
async def scan(request: Request, pages: list[UploadFile] = File(...), kind: str = Form(default=""),
               device_id: str = Depends(mobile_auth.device_from_request)):
    _require_enabled(device_id)
    if not _check_rate_limit(f"m-appeal-scan:{device_id}"):
        raise HTTPException(429, "Too many scans. Try again in an hour.")
    images = await _pages(pages, READ_TYPES)
    scan_limits.check_and_count(f"appeal:{device_id}", f"appeal-ip:{_request_client_key(request)}",
                                config.APPEAL_SCANS_PER_DAY, config.APPEAL_SCANS_PER_DAY * 3, paid=contributors.has_paid(device_id))
    try:
        found = await scan_pipeline.in_background(appeal_reader.read, images, kind)
    except scanner.ScannerNotConfigured as exc:
        raise HTTPException(503, "Reading letters is unavailable right now. Please try again later.") from exc
    except appeal_reader.NotInsurance as exc:
        raise HTTPException(422, "This doesn't look like an insurance denial or statement. Try the letter from your insurer.") from exc
    except ValueError as exc:
        raise HTTPException(400, "We couldn't read that. Try clearer photos in good light.") from exc
    appeal_id = device_appeals.create(device_id, found)
    _keep(appeal_id, "denial", images)
    scan_limits.count_success(f"appeal:{device_id}")
    log_audit(action="appeal_scanned", resource_type="device_appeal", resource_id=str(appeal_id))
    # The full IDs and name go back to the phone only; the server keeps the last four characters.
    private = {key: found.get(key) for key in ("patient_name", "member_id", "group_number", "claim_number")}
    return ok({**device_appeals.view(device_appeals.get(device_id, appeal_id)), "private": private})


@router.post("/manual")
def manual(payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    """No letter to scan: the person types the basics."""
    _require_enabled(device_id)
    if not _check_rate_limit(f"m-appeal-manual:{device_id}"):
        raise HTTPException(429, "Too many tries. Try again in an hour.")
    found = appeal_reader.clean({**payload, "document_kind": "denial_letter"})
    if not found["insurer_name"]:
        raise HTTPException(400, "Enter your insurance company.")
    try:
        edits = device_appeals.clean_edits({key: payload[key] for key in ("plan_type", "timing", "category") if key in payload})
    except ValueError as exc:
        raise HTTPException(400, str(exc)) from exc
    appeal_id = device_appeals.create(device_id, found)
    device_appeals.update(appeal_id, edits)
    return ok(device_appeals.view(device_appeals.get(device_id, appeal_id)))


@router.post("/from-bill/{bill_id}")
def from_bill(bill_id: int, device_id: str = Depends(mobile_auth.device_from_request)):
    """A scanned bill or insurance statement that shows a denial becomes a draft appeal, for the person to check."""
    _require_enabled(device_id)
    if not _check_rate_limit(f"m-appeal-manual:{device_id}"):
        raise HTTPException(429, "Too many tries. Try again in an hour.")
    mobile_auth.require_device_bill_access(device_id, bill_id)
    started = device_appeals.from_bill(device_id, bill_id)
    if started:
        return ok(device_appeals.view(device_appeals.get(device_id, started)))
    results = get_bill_results(bill_id)
    bill = (results or {}).get("bill") or {}
    if not bill.get("eob_denial_code"):
        raise HTTPException(400, "This bill doesn't show a denial to appeal.")
    items = results["line_items"]
    dates = sorted(str(item["date_of_service"]) for item in items if item.get("date_of_service"))
    descriptions = list(dict.fromkeys(item["description"] for item in items if item.get("description")))
    found = appeal_reader.clean({
        "document_kind": "eob",
        "insurer_name": bill.get("insurer_name"),
        "provider_name": bill.get("provider_name"),
        "service_description": bill.get("eob_denial_service") or (descriptions[0] if len(descriptions) == 1 else (
            f"Care at {bill['provider_name']}" if bill.get("provider_name") else None)),
        "service_codes": [bill["eob_denial_cpt"]] if bill.get("eob_denial_cpt") else [item["cpt_code"] for item in items if item.get("cpt_code")],
        "service_date": bill.get("eob_denial_date") or (dates[0] if dates else None),
        "amount_denied": bill.get("eob_denial_amount"),
        "letter_date": bill.get("eob_date"),  # never the hospital's bill date: it is not when the insurer decided
        "amount_billed": bill.get("total_charged"),
        "denial_codes": [bill["eob_denial_code"]],
    })
    appeal_id = device_appeals.create(device_id, found, source="bill", from_bill_id=bill_id)
    return ok(device_appeals.view(device_appeals.get(device_id, appeal_id)))


@router.get("")
def list_appeals(device_id: str = Depends(mobile_auth.device_from_request)):
    return ok({"appeals": [device_appeals.summary(case) for case in device_appeals.for_device(device_id)],
               "enabled": feature_flags.is_on("appeals", device_id)})


@router.get("/{appeal_id}")
def get_appeal(appeal_id: int, device_id: str = Depends(mobile_auth.device_from_request)):
    return ok(device_appeals.view(_case(device_id, appeal_id)))


@router.patch("/{appeal_id}")
def edit(appeal_id: int, payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    _case(device_id, appeal_id)
    if "member_id" in payload:
        payload["member_id_last4"] = device_appeals.last4(payload.pop("member_id"))
    if "claim_number" in payload:
        payload["claim_number_last4"] = device_appeals.last4(payload.pop("claim_number"))
    try:
        edits = device_appeals.clean_edits(payload)
    except ValueError as exc:
        raise HTTPException(400, str(exc)) from exc
    device_appeals.update(appeal_id, edits)
    return ok(device_appeals.view(_case(device_id, appeal_id)))


@router.post("/{appeal_id}/files")
async def add_files(appeal_id: int, pages: list[UploadFile] = File(...), role: str = Form(...),
                    device_id: str = Depends(mobile_auth.device_from_request)):
    _case(device_id, appeal_id)
    if role not in device_appeals.ROLES:
        raise HTTPException(400, "Choose what this document is.")
    if not _check_rate_limit(f"m-appeal-files:{device_id}", config.APPEAL_FILE_UPLOADS_PER_HOUR):
        raise HTTPException(429, "Too many uploads. Try again in an hour.")
    images = await _pages(pages, PAGE_TYPES)
    if len(device_appeals.files(appeal_id)) + len(images) > config.APPEAL_MAX_FILES:
        raise HTTPException(400, f"An appeal can hold {config.APPEAL_MAX_FILES} pages. Remove some first.")
    await run_in_threadpool(_keep, appeal_id, role, images)  # decoding big photos takes seconds
    return ok(device_appeals.view(_case(device_id, appeal_id)))


@router.get("/{appeal_id}/files/{file_id}")
def get_file(appeal_id: int, file_id: int, device_id: str = Depends(mobile_auth.device_from_request)):
    _case(device_id, appeal_id)
    item = next((item for item in device_appeals.files(appeal_id) if item["id"] == file_id), None)
    if not item:
        raise HTTPException(404, "Page not found")
    try:
        with open(item["path"], "rb") as handle:
            return Response(handle.read(), media_type=item["mime_type"], headers={"Cache-Control": "private, max-age=3600"})
    except FileNotFoundError as exc:
        raise HTTPException(404, "Page not found") from exc


@router.delete("/{appeal_id}/files/{file_id}")
def delete_file(appeal_id: int, file_id: int, device_id: str = Depends(mobile_auth.device_from_request)):
    _case(device_id, appeal_id)
    if not device_appeals.remove_file(appeal_id, file_id):
        raise HTTPException(404, "Page not found")
    return ok(device_appeals.view(_case(device_id, appeal_id)))


@router.post("/{appeal_id}/doctor-request")
def doctor_request(appeal_id: int, payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    """A message to the doctor's office asking for a letter. Free: it helps whether or not they buy the letter."""
    case = _case(device_id, appeal_id)
    view = device_appeals.view(case)
    by = date.fromisoformat(view["deadline"]["date"]) if view["deadline"]["date"] else None
    name = " ".join(str(payload.get("name") or "").split())[:80]
    return ok({"text": appeal_case_letter.doctor_request({**case, "category_title": view["category_title"]}, name, by)})


def _short(payload: dict, key: str, limit: int) -> str:
    return " ".join(str(payload.get(key) or "").split())[:limit]


@router.post("/{appeal_id}/texts/{kind}")
def text_for(appeal_id: int, kind: str, payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    """Free texts for the steps around the appeal. Names and full IDs are used for this text only and not kept."""
    if kind not in TEXTS:
        raise HTTPException(404, "Not found")
    case = _case(device_id, appeal_id)
    name, member_id, claim = _short(payload, "name", 80), _short(payload, "member_id", 40), _short(payload, "claim_number", 40)
    if kind in ANSWERS:
        text, _ = _answer(case, kind, payload)
    elif kind == "billing_hold":
        text = appeal_case_letter.billing_hold(case, name=name, claim_number=claim)
    elif kind == "urgent_call":
        text = appeal_case_letter.urgent_call_script(case)
    else:
        text = appeal_case_letter.representative(case, name=name, helper_name=_short(payload, "helper_name", 80),
                                                 relationship=_short(payload, "relationship", 40), member_id=member_id)
    return ok({"text": text})


def _answer(case: dict, kind: str, payload: dict) -> tuple[str, list[dict]]:
    """A letter that answers the insurer's reply, and the pages going with it."""
    if kind == "info_reply":
        if case.get("decision") != "more_info":
            raise HTTPException(409, "This is for when they ask for more information.")
    elif case.get("decision") not in ("no", "partial") and not case.get("is_final_decision"):
        raise HTTPException(409, "This is for after they say no again.")
    chosen = _chosen_files(case["id"], payload.get("attachments") or [])
    details = {"name": _short(payload, "name", 80), "member_id": _short(payload, "member_id", 40), "claim_number": _short(payload, "claim_number", 60),
               "attachments": _attachment_list(chosen)}
    if kind == "info_reply":
        return appeal_case_letter.info_reply(case, **details), chosen
    if kind == "second_appeal":
        return appeal_case_letter.second_appeal(case, **details), chosen
    if case.get("decision") not in ("no", "partial"):
        case = {**case, "decision_on": case.get("letter_date")}  # the scanned letter is the final no
    return appeal_case_letter.next_level_request(case, recipient=_short(payload, "recipient", 120), **details), chosen


@router.post("/{appeal_id}/texts/{kind}/pdf")
def text_pdf(appeal_id: int, kind: str, payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    """The same letter with the person's pages behind it, as one PDF to fax, upload or print. Only our own wording is printed here."""
    if kind not in ANSWERS:
        raise HTTPException(404, "Not found")
    case = _case(device_id, appeal_id)
    if not _check_rate_limit(f"m-appeal-answer-pdf:{device_id}", 30):
        raise HTTPException(429, "Too many tries. Try again in an hour.")
    text, chosen = _answer(case, kind, payload)
    if not _short(payload, "name", 80):
        raise HTTPException(400, "Enter your name as it appears on your insurance card.")
    if mail_letter.blanks_left(text):
        raise HTTPException(400, "Add the office named in their letter first." if kind == "next_level" else "Add your insurance company's name first.")
    if mail_letter.page_count(text) + len(chosen) > config.FAX_MAX_PAGES:
        raise HTTPException(400, f"That's too long. Keep the letter and pages under {config.FAX_MAX_PAGES} pages.")
    try:
        data = mail_letter.make_pdf(text, [item["path"] for item in chosen], top_margin_for_address=False)
    except FileNotFoundError as exc:
        raise HTTPException(409, "A page you chose was removed. Choose again.") from exc
    return Response(data, media_type="application/pdf", headers={"Content-Disposition": 'attachment; filename="appeal-reply.pdf"'})


@router.post("/{appeal_id}/invite")
def invite_helper(appeal_id: int, device_id: str = Depends(mobile_auth.device_from_request)):
    """A one-time code a family member types in their own app to help with this appeal."""
    case = _case(device_id, appeal_id)
    if not case["is_owner"]:
        raise HTTPException(403, "Only the person who started this appeal can invite helpers.")
    if not _check_rate_limit(f"m-appeal-invite:{device_id}", 10):
        raise HTTPException(429, "Too many codes. Try again in an hour.")
    try:
        code, expires = device_appeals.invite(appeal_id)
    except ValueError as exc:
        raise HTTPException(409, str(exc)) from exc
    log_audit(action="appeal_invite", resource_type="device_appeal", resource_id=str(appeal_id))
    return ok({"code": code, "expires_at": expires, "days": device_appeals.INVITE_DAYS})


@router.post("/join")
def join_appeal(payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    if not _check_rate_limit(f"m-appeal-join:{device_id}", 10):
        raise HTTPException(429, "Too many tries. Try again in an hour.")
    code = "".join(ch for ch in str(payload.get("code") or "").upper() if ch.isalnum())
    appeal_id = device_appeals.join(device_id, code) if len(code) == 8 else None
    if not appeal_id:
        raise HTTPException(404, "That code didn't work. Codes work once and last 7 days.")
    log_audit(action="appeal_helper_joined", resource_type="device_appeal", resource_id=str(appeal_id))
    return ok(device_appeals.view(_case(device_id, appeal_id)))


@router.delete("/{appeal_id}/helpers")
def remove_helpers(appeal_id: int, device_id: str = Depends(mobile_auth.device_from_request)):
    """The owner stops sharing: every helper loses access, and unused codes stop working."""
    case = _case(device_id, appeal_id)
    if not case["is_owner"]:
        raise HTTPException(403, "Only the person who started this appeal can do this.")
    device_appeals.remove_all_helpers(appeal_id)
    return ok(device_appeals.view(_case(device_id, appeal_id)))


@router.post("/{appeal_id}/events")
def add_event(appeal_id: int, payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    """Something the person did or heard: asked the doctor, called the provider, sent it, got a decision, asked for review."""
    case = _case(device_id, appeal_id)
    kind = payload.get("kind")
    if kind not in EVENTS:
        raise HTTPException(400, "Unknown step")
    try:
        on = date.fromisoformat(str(payload.get("on") or device_appeals._today().isoformat())[:10])
    except ValueError as exc:
        raise HTTPException(400, "Choose a date.") from exc
    if on > device_appeals._today() + timedelta(days=1):  # a day of slack for time zones east of the US day
        raise HTTPException(400, "That date is in the future.")
    try:
        fields = _event_fields(case, kind, payload, on)
    except outcomes.NotNow as exc:
        raise HTTPException(409, str(exc)) from exc
    except outcomes.Wrong as exc:
        raise HTTPException(400, str(exc)) from exc
    if fields and not outcomes.record(case, kind, on, fields):
        raise HTTPException(409, "Someone just changed this appeal. Pull down to refresh, then try again.")
    log_audit(action=f"appeal_{kind}", resource_type="device_appeal", resource_id=str(appeal_id))
    return ok(device_appeals.view(_case(device_id, appeal_id)))


def _event_fields(case: dict, kind: str, payload: dict, on: date) -> dict:
    if kind == "doctor_asked":
        return {"doctor_asked_on": on.isoformat()}
    if kind == "provider_called":
        return {"provider_called_on": on.isoformat()}
    if kind == "billing_hold_asked":
        return {"billing_hold_asked_on": on.isoformat()}
    if kind == "sent":
        channel = payload.get("channel")
        if channel not in device_appeals.CHANNELS or channel == "mail":
            raise outcomes.Wrong("Choose how you sent it.")
        return {"sent_on": on.isoformat(), "sent_channel": channel}
    if kind == "decision":
        return outcomes.decision(case, payload, on)
    if kind == "next_level":
        return outcomes.next_level(case, on)
    if kind == "second_appeal":
        return outcomes.second_appeal(case, payload, on)
    if kind == "remaining_closed":
        return outcomes.remaining_closed(case, on)
    if kind == "info_details":
        return outcomes.info_details(case, payload)
    if kind == "info_item":
        return outcomes.info_item(case, payload)
    if kind == "info_sent":
        return outcomes.info_sent(case, on)
    return outcomes.review_news(case, payload, on)


@router.post("/{appeal_id}/undo")
def undo_event(appeal_id: int, payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    """Take back the latest entry about what the insurer or the reviewer said. The appeal goes back to where it was before it."""
    _case(device_id, appeal_id)
    if not outcomes.undo(appeal_id, payload.get("event_id")):
        raise HTTPException(409, "This appeal has changed since. Pull down to refresh, then try again.")
    log_audit(action="appeal_undo", resource_type="device_appeal", resource_id=str(appeal_id))
    return ok(device_appeals.view(_case(device_id, appeal_id)))


@router.post("/{appeal_id}/unlock")
def unlock(appeal_id: int, payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    _case(device_id, appeal_id)
    if not _check_rate_limit(f"m-unlock:{device_id}", config.UNLOCK_TRIES_PER_HOUR):
        raise HTTPException(429, "Too many tries. Try again in an hour. You won't be charged twice.")
    transaction = payload.get("transaction_id")
    used = mobile_purchases.unlock_appeal(device_id, appeal_id, str(transaction) if transaction else None)
    log_audit(action="appeal_unlocked", resource_type="device_appeal", resource_id=str(appeal_id))
    return ok({**device_appeals.view(_case(device_id, appeal_id)), "purchase_unused": not used})


def _chosen_files(appeal_id: int, ids) -> list[dict]:
    files = {item["id"]: item for item in device_appeals.files(appeal_id)}
    if not isinstance(ids, list) or any(not isinstance(file_id, int) or file_id not in files for file_id in ids):
        raise HTTPException(400, "A page you chose was removed. Choose again.")
    return [files[file_id] for file_id in dict.fromkeys(ids)]


def _attachment_list(chosen: list[dict]) -> list[dict]:
    grouped: dict[str, int] = {}
    for item in chosen:
        grouped[item["role"]] = grouped.get(item["role"], 0) + 1
    return [{"role": role, "pages": count} for role, count in grouped.items()]


def _letter(case: dict, payload: dict) -> tuple[str, list[dict]]:
    name = " ".join(str(payload.get("name") or "").split())[:80]
    if not name:
        raise HTTPException(400, "Enter your name as it appears on your insurance card.")
    chosen = _chosen_files(case["id"], payload.get("attachments") or [])
    sender = payload.get("sender") if isinstance(payload.get("sender"), dict) else None
    recipient = payload.get("recipient") if isinstance(payload.get("recipient"), dict) else None
    view = device_appeals.view(case)
    text = appeal_case_letter.build(
        {**case, "category_title": view["category_title"]}, name=name,
        member_id=" ".join(str(payload.get("member_id") or "").split())[:40],
        claim_number=" ".join(str(payload.get("claim_number") or "").split())[:60],
        attachments=_attachment_list(chosen),
        sender_address=mail_letter.address_lines(sender) if sender else None,
        recipient_address=mail_letter.address_lines(recipient) if recipient else (case.get("appeal_address") or None))
    return text, chosen


@router.post("/{appeal_id}/letter")
def letter(appeal_id: int, payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    """The appeal letter. Before it's unlocked, only its opening shows."""
    case = _case(device_id, appeal_id)
    text, chosen = _letter(case, payload)
    if not case.get("unlocked_at"):
        opening = "\n\n".join(text.split("\n\n")[:5])
        return ok({"locked": True, "preview": opening, "paragraphs": text.count("\n\n") + 1})
    pages = mail_letter.page_count(text)
    return ok({"locked": False, "letter_text": text, "pages": pages, "attachment_pages": len(chosen),
               "blanks": mail_letter.blanks_left(text)})


@router.post("/{appeal_id}/pdf")
def pdf(appeal_id: int, payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    """The letter and its attached pages as one PDF, to fax, upload or print themselves."""
    case = _case(device_id, appeal_id)
    if not case.get("unlocked_at"):
        raise HTTPException(402, "Unlock this appeal to get your letter")
    text = payload.get("letter_text")
    if not isinstance(text, str) or not text.strip() or len(text) > config.MAIL_MAX_TEXT_LEN:
        raise HTTPException(400, "letter_text is missing")
    chosen = _chosen_files(appeal_id, payload.get("attachments") or [])
    # Each page is drawn in memory, so a letter of thousands of short lines could exhaust the server.
    if text.count("\n") > config.MAIL_MAX_TEXT_LINES or mail_letter.page_count(text) + len(chosen) > config.FAX_MAX_PAGES:
        raise HTTPException(400, f"That's too long. Keep the letter and pages under {config.FAX_MAX_PAGES} pages.")
    try:
        data = mail_letter.make_pdf(text.strip(), [item["path"] for item in chosen], top_margin_for_address=False)
    except FileNotFoundError as exc:
        raise HTTPException(409, "A page you chose was removed. Choose again.") from exc
    return Response(data, media_type="application/pdf", headers={"Content-Disposition": 'attachment; filename="appeal.pdf"'})


@router.post("/{appeal_id}/shared")
def shared(appeal_id: int, device_id: str = Depends(mobile_auth.device_from_request)):
    """The person shared or saved the PDF, so their phone has the denial pages; the server's copies of them go."""
    case = _case(device_id, appeal_id)
    if not case.get("unlocked_at"):
        raise HTTPException(402, "Unlock this appeal to get your letter")
    device_appeals.remove_denial_pages(appeal_id)
    return ok(device_appeals.view(_case(device_id, appeal_id)))


# ------------------------------------------------------------------ mailing it for them


def _price(pages: int) -> int:
    return config.APPEAL_MAIL_LARGE_PRICE_CENTS if pages >= config.APPEAL_MAIL_LARGE_FROM_PAGES else config.MAIL_LETTER_PRICE_CENTS


def _split_appeal_address(text: str | None) -> dict | None:
    """Insurers print a department first ("Appeals Unit, PO Box 10341, ..."). Their appeals PO box already routes the mail,
    so the department is left off the fields and the person sees the whole printed address next to them."""
    parts = [part.strip() for part in (text or "").split(",")]
    while len(parts) > 3 and not (mail_routes.PO_BOX.search(parts[0]) or re.match(r"\d", parts[0])):
        parts.pop(0)
    return mail_routes._split_address(", ".join(parts))


def _mail_on(device_id: str) -> bool:
    return mail_orders.is_enabled() and feature_flags.is_on("appeals", device_id) and feature_flags.is_on("appeal_mail", device_id)


def _require_mail(device_id: str) -> None:
    mail_routes._require_enabled()
    _require_enabled(device_id)
    if not feature_flags.is_on("appeal_mail", device_id):
        raise HTTPException(503, "Mailing appeals isn't available right now. You can send the PDF yourself.")


@router.get("/{appeal_id}/mail-options")
def mail_options(appeal_id: int, device_id: str = Depends(mobile_auth.device_from_request)):
    case = _case(device_id, appeal_id)
    text = case.get("appeal_address")
    return ok({"enabled": _mail_on(device_id), "price_cents": config.MAIL_LETTER_PRICE_CENTS,
               "large_price_cents": config.APPEAL_MAIL_LARGE_PRICE_CENTS, "large_from_pages": config.APPEAL_MAIL_LARGE_FROM_PAGES,
               "max_pages": config.APPEAL_MAIL_MAX_PAGES, "consent_version": config.MAIL_CONSENT_VERSION,
               "recipient": _split_appeal_address(text), "recipient_text": text,
               "po_box": bool(mail_routes.PO_BOX.search(text or "")), "fax": case.get("appeal_fax"), "phone": case.get("appeal_phone")})


def _paper(case: dict, payload: dict) -> tuple[str, dict, dict, list[dict], int]:
    sender, recipient = mail_routes._address(payload.get("sender"), "Your"), mail_routes._address(payload.get("recipient"), "Your insurer's")
    text = payload.get("letter_text")
    if not isinstance(text, str) or not text.strip():
        raise HTTPException(400, "letter_text is missing")
    if len(text) > config.MAIL_MAX_TEXT_LEN:
        raise HTTPException(400, "This letter is too long to mail.")
    chosen = _chosen_files(case["id"], payload.get("attachments") or [])
    text = mail_letter.prepare_text(text, sender, recipient)
    return text, sender, recipient, chosen, mail_letter.page_count(text) + len(chosen)


@router.post("/{appeal_id}/mail-preview")
def mail_preview(appeal_id: int, payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    case = _case(device_id, appeal_id)
    _require_mail(device_id)
    if not case.get("unlocked_at"):
        raise HTTPException(402, "Unlock this appeal first")
    text, sender, recipient, chosen, pages = _paper(case, payload)
    return ok({"letter_text": text, "pages": pages, "letter_pages": pages - len(chosen), "max_pages": config.APPEAL_MAIL_MAX_PAGES,
               "price_cents": _price(pages), "blanks": mail_letter.blanks_left(text),
               "unprintable": mail_routes._unprintable(text, sender, recipient)})


@router.post("/{appeal_id}/mail-orders")
def create_order(request: Request, appeal_id: int, payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    """The person approved this exact text, these pages and this recipient. Everything is checked again here."""
    case = _case(device_id, appeal_id)
    _require_mail(device_id)
    if not case.get("unlocked_at"):
        raise HTTPException(402, "Unlock this appeal first")
    if payload.get("consent_version") != config.MAIL_CONSENT_VERSION:
        raise HTTPException(400, "Update the app to mail a letter.")
    if case.get("sent_on"):
        raise HTTPException(409, "This appeal is already marked as sent.")
    if any(order["status"] in mail_orders.IN_PROGRESS for order in device_appeals.mail_orders_for(appeal_id)):
        raise HTTPException(409, "This appeal is already being mailed.")
    if mail_orders.mailed_today(device_id) >= config.MAIL_LETTERS_PER_DAY:
        raise HTTPException(429, f"You can mail up to {config.MAIL_LETTERS_PER_DAY} letters a day. Try again tomorrow.")
    if not _check_rate_limit(f"m-mail-order:{device_id}", config.MAIL_CHECKS_PER_HOUR):
        raise HTTPException(429, "Too many tries. Try again later.")
    text, sender, recipient, chosen, pages = _paper(case, payload)
    if text != payload["letter_text"].strip():
        raise HTTPException(409, "The letter changed. Review it again before you pay.")
    if mail_letter.blanks_left(text):
        raise HTTPException(400, "Fill in the blanks in your letter first.")
    if characters := mail_routes._unprintable(text, sender, recipient):
        raise HTTPException(400, f"We can't print these characters: {' '.join(characters[:10])}. Use English letters instead.")
    if pages > config.APPEAL_MAIL_MAX_PAGES:
        raise HTTPException(400, f"We can mail up to {config.APPEAL_MAIL_MAX_PAGES} pages. Attach fewer pages.")
    if payload.get("price_cents") != _price(pages):
        raise HTTPException(409, "The price changed. Review it again before you pay.")
    for address, confirmed, who in ((sender, payload.get("sender_unit_confirmed"), "your"),
                                    (recipient, payload.get("recipient_unit_confirmed"), "your insurer's")):
        result = mail_routes._check_with_lob(address, device_id, request)["result"]
        if result == "undeliverable" or (result == "check_unit" and confirmed is not True):
            raise HTTPException(400, f"USPS can't deliver to {who} address. Check it and try again.")
    try:
        created = mail_orders.create(device_id, None, "appeal", text, sender, recipient, case.get("amount_denied"),
                                     appeal_id=appeal_id, attachments=[item["id"] for item in chosen], pages=pages,
                                     amount_cents=_price(pages))
    except mail_orders.payment.CheckoutFailed as exc:
        raise HTTPException(502, "We couldn't open the payment page. You haven't been charged.") from exc
    log_audit(action="mail_order_created", resource_type="mail_order", resource_id=created["order_id"],
              metadata={"appeal_id": appeal_id, "pages": pages})
    return ok(created)


@router.delete("/{appeal_id}")
def delete(appeal_id: int, device_id: str = Depends(mobile_auth.device_from_request)):
    """The case, its pages and its history. A letter already with the printer still goes out; one waiting to print is stopped.
    A helper only removes it from their own phone."""
    if not _case(device_id, appeal_id)["is_owner"]:
        device_appeals.remove_helper(appeal_id, device_id)
        return ok({"deleted": True, "letter_still_mailing": False})
    still_going = False
    for order in device_appeals.mail_orders_for(appeal_id):
        mail_orders.move(order, ("awaiting_payment",), "expired")
        if order["status"] in mail_orders.IN_PROGRESS:
            mail_orders.move(order, ("submitting",), "submitting", cancel_requested_at=mail_orders.stamp())
            try:
                still_going = not mail_orders.cancel(order) or still_going
            except lob_client.LobUnavailable:
                still_going = True
    device_appeals.delete(appeal_id)
    log_audit(action="appeal_deleted", resource_type="device_appeal", resource_id=str(appeal_id))
    return ok({"deleted": True, "letter_still_mailing": still_going})



# ---------------------------------------------------------------- fax


def _fax_on(device_id: str) -> bool:
    return (fax_client.is_configured() and mail_orders.is_enabled() and feature_flags.is_on("appeals", device_id)
            and feature_flags.is_on("appeal_fax", device_id))


def _fax_paper(case: dict, payload: dict) -> tuple[str, str, list[dict], int]:
    to = fax_client.to_e164(str(payload.get("fax") or ""))
    if not to:
        raise HTTPException(400, "Enter the insurer's 10-digit fax number.")
    text = payload.get("letter_text")
    if not isinstance(text, str) or not text.strip():
        raise HTTPException(400, "letter_text is missing")
    if len(text) > config.MAIL_MAX_TEXT_LEN:
        raise HTTPException(400, "This letter is too long to fax.")
    chosen = _chosen_files(case["id"], payload.get("attachments") or [])
    text = text.strip()
    return text, to, chosen, mail_letter.page_count(text) + len(chosen)


@router.get("/{appeal_id}/fax-options")
def fax_options(appeal_id: int, device_id: str = Depends(mobile_auth.device_from_request)):
    case = _case(device_id, appeal_id)
    return ok({"enabled": _fax_on(device_id), "price_cents": config.FAX_PRICE_CENTS, "max_pages": config.FAX_MAX_PAGES,
               "fax": case.get("appeal_fax"), "consent_version": config.MAIL_CONSENT_VERSION})


@router.post("/{appeal_id}/fax-orders")
def create_fax_order(appeal_id: int, payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    """The person approved this exact text, these pages and this number. Paid first; refunded if the fax doesn't go through."""
    case = _case(device_id, appeal_id)
    if not _fax_on(device_id):
        raise HTTPException(503, "Faxing appeals isn't available right now. You can send the PDF yourself.")
    if not case.get("unlocked_at"):
        raise HTTPException(402, "Unlock this appeal first")
    if payload.get("consent_version") != config.MAIL_CONSENT_VERSION:
        raise HTTPException(400, "Update the app to fax a letter.")
    if case.get("sent_on"):
        raise HTTPException(409, "This appeal is already marked as sent.")
    if any(order["status"] in mail_orders.IN_PROGRESS for order in device_appeals.mail_orders_for(appeal_id)):
        raise HTTPException(409, "This appeal is already on its way.")
    if mail_orders.mailed_today(device_id) >= config.MAIL_LETTERS_PER_DAY:
        raise HTTPException(429, f"You can send up to {config.MAIL_LETTERS_PER_DAY} letters a day. Try again tomorrow.")
    if not _check_rate_limit(f"m-fax-order:{device_id}", config.MAIL_CHECKS_PER_HOUR):
        raise HTTPException(429, "Too many tries. Try again later.")
    text, to, chosen, pages = _fax_paper(case, payload)
    if mail_letter.blanks_left(text):
        raise HTTPException(400, "Fill in the blanks in your letter first.")
    if pages > config.FAX_MAX_PAGES:
        raise HTTPException(400, f"We can fax up to {config.FAX_MAX_PAGES} pages. Attach fewer pages.")
    if payload.get("price_cents") != config.FAX_PRICE_CENTS:
        raise HTTPException(409, "The price changed. Review it again before you pay.")
    try:
        created = mail_orders.create(device_id, None, "appeal", text, {}, {"fax": to}, case.get("amount_denied"), appeal_id=appeal_id,
                                     attachments=[item["id"] for item in chosen], pages=pages, amount_cents=config.FAX_PRICE_CENTS,
                                     channel="fax")
    except mail_orders.payment.CheckoutFailed as exc:
        raise HTTPException(502, "We couldn't open the payment page. You haven't been charged.") from exc
    log_audit(action="fax_order_created", resource_type="mail_order", resource_id=created["order_id"],
              metadata={"appeal_id": appeal_id, "pages": pages})
    return ok(created)


@callback_router.post("/api/fax/status/{public_id}/{key}")
def fax_status(public_id: str, key: str):
    """Sinch says a fax finished. The link carries a key only we can make, and we ask Sinch for the result ourselves."""
    import hmac
    if not hmac.compare_digest(key, mail_orders.fax_callback_key(public_id)):
        raise HTTPException(404, "Not found")
    order = mail_orders.get_order(public_id)
    if order:
        mail_orders.check_fax(order)
    return {"status": "ok"}
