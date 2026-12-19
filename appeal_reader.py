"""Read an insurance denial letter, an insurance statement (EOB) or a screenshot of either.

Uses the same reader and limits as bills (scanner.py). The full member ID, claim number and patient name come back to
the phone for the letter; the server keeps only the last four characters of the IDs (see device_appeals.scrub).
"""

from __future__ import annotations

import logging
import re
from datetime import date

from google.genai import types

import config
import scanner

log = logging.getLogger(__name__)

KINDS = ("denial_letter", "eob", "screenshot")

PROMPT = """You are reading pages a patient photographed: a health insurance denial letter, an Explanation of Benefits (EOB),
or a screenshot from an insurer's app. Read only what is printed. Never guess. Use null for anything not shown.

Return one JSON object with exactly these keys:
{
  "document_kind": "denial_letter" | "eob" | "screenshot" | "not_insurance",
  "insurer_name": "Name of the insurance company or health plan as printed",
  "plan_name": "Plan name if printed",
  "plan_type_hint": "employer" | "individual" | "medicare_advantage" | "medicare" | "medicaid" | null,
  "plan_type_evidence": "Short quote that shows the plan type, e.g. 'ERISA', 'Medicare Advantage', 'Marketplace', 'Medicaid', 'Medicare Summary Notice'",
  "patient_name": "Patient or member name",
  "member_id": "Member or subscriber ID",
  "group_number": "Group number",
  "claim_number": "Claim, reference or case number",
  "provider_name": "Doctor, hospital or lab that gave the care",
  "service_description": "What was denied, in plain words (e.g. 'MRI of the lower back')",
  "service_codes": ["CPT/HCPCS codes for the denied service, if printed"],
  "service_date": "YYYY-MM-DD",
  "letter_date": "YYYY-MM-DD, the date printed on the letter or statement",
  "amount_billed": 0.00,
  "amount_denied": 0.00,
  "plan_paid": 0.00,
  "patient_owes": 0.00,
  "is_prior_authorization": true | false,
  "denial_codes": ["Every claim adjustment reason or remark code shown for the denied line, with its group, e.g. 'CO-50', 'PR-2', 'N115'"],
  "denial_reason_text": "The exact sentence(s) that give the reason for the denial, quoted",
  "printed_appeal_deadline": "YYYY-MM-DD if the document states a last date to appeal, else null",
  "printed_appeal_days": 180,
  "appeal_address": "Full mailing address for appeals, exactly as printed, one line",
  "appeal_fax": "Fax number for appeals",
  "appeal_phone": "Phone number for questions or appeals",
  "insurer_state": "Two-letter state of the insurer or plan if clear",
  "mentions_external_review": true | false,
  "is_final_decision": true | false
}
Rules:
- amount_denied is what the plan refused to pay for the denied service(s). If only a total is printed, use it.
- printed_appeal_days is the number of days the document gives to appeal (e.g. "within 180 days"), else null.
- is_final_decision is true only if the document says this is the decision on an appeal (a final internal decision).
- For several pages, combine them into one answer. Return valid JSON only."""


class NotInsurance(ValueError):
    """The pages aren't a denial, a statement or a screenshot of either."""


def _money(value) -> float | None:
    try:
        number = float(str(value).replace("$", "").replace(",", "")) if value not in (None, "") else None
    except ValueError:
        return None
    return round(number, 2) if number is not None and 0 <= number < 10_000_000 else None


def _day(value) -> str | None:
    """ISO dates, and the US form letters print (12/03/2026) in case the reader copies it."""
    text = str(value or "").strip()
    if us := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", text):
        text = f"{us[3]}-{int(us[1]):02d}-{int(us[2]):02d}"
    try:
        return date.fromisoformat(text[:10]).isoformat() if text else None
    except ValueError:
        return None


def _list(value, limit: int) -> list:
    if isinstance(value, str):
        value = re.split(r"[,;]", value)
    return list(value)[:limit] if isinstance(value, (list, tuple)) else []


CARC = re.compile(r"(?:(CO|PR|OA|PI|CR)\s*[-:]?\s*)?([A-Z]{0,2}\d{1,4})")


def _codes(value) -> list[str]:
    """Adjustment and remark codes as "CO-50", "PR-1" or "N130". Anything else isn't a code."""
    found = []
    for item in _list(value, 12):
        match = CARC.fullmatch(" ".join(str(item).upper().split()))
        if match:
            code = f"{match[1]}-{match[2]}" if match[1] else match[2]
            if code not in found:
                found.append(code)
    return found


def _whole(value, low: int, high: int) -> int | None:
    try:
        number = float(value) if not isinstance(value, bool) else None
    except (TypeError, ValueError):
        return None
    return int(number) if number is not None and number.is_integer() and low <= number <= high else None


def _text(value, limit: int = 300) -> str | None:
    text = " ".join(str(value).split()) if value not in (None, "") else ""
    return text[:limit] or None


def clean(raw: dict) -> dict:
    """Only the keys we asked for, with types we can trust."""
    plan = raw.get("plan_type_hint")
    kind = raw.get("document_kind")
    return {
        "document_kind": kind if kind in (*KINDS, "not_insurance") else "denial_letter",
        "insurer_name": _text(raw.get("insurer_name"), 120),
        "plan_name": _text(raw.get("plan_name"), 120),
        "plan_type_hint": plan if plan in ("employer", "individual", "medicare_advantage", "medicare", "medicaid") else None,
        "plan_type_evidence": _text(raw.get("plan_type_evidence"), 160),
        "patient_name": _text(raw.get("patient_name"), 80),
        "member_id": _text(raw.get("member_id"), 40),
        "group_number": _text(raw.get("group_number"), 40),
        "claim_number": _text(raw.get("claim_number"), 60),
        "provider_name": _text(raw.get("provider_name"), 120),
        "service_description": _text(raw.get("service_description"), 160),
        "service_codes": [c for c in (_text(code, 12) for code in _list(raw.get("service_codes"), 10)) if c],
        "service_date": _day(raw.get("service_date")),
        "letter_date": _day(raw.get("letter_date")),
        "amount_billed": _money(raw.get("amount_billed")),
        "amount_denied": _money(raw.get("amount_denied")),
        "plan_paid": _money(raw.get("plan_paid")),
        "patient_owes": _money(raw.get("patient_owes")),
        "is_prior_authorization": raw.get("is_prior_authorization") is True,
        "denial_codes": _codes(raw.get("denial_codes")),
        "denial_reason_text": _text(raw.get("denial_reason_text"), 600),
        "printed_appeal_deadline": _day(raw.get("printed_appeal_deadline")),
        "printed_appeal_days": _whole(raw.get("printed_appeal_days"), 1, 400),
        "appeal_address": _text(raw.get("appeal_address"), 200),
        "appeal_fax": _text(raw.get("appeal_fax"), 30),
        "appeal_phone": _text(raw.get("appeal_phone"), 30),
        "insurer_state": state.upper() if re.fullmatch(r"[A-Za-z]{2}", state := str(raw.get("insurer_state") or "").strip()) else None,
        "mentions_external_review": raw.get("mentions_external_review") is True,
        "is_final_decision": raw.get("is_final_decision") is True,
    }


def read(pages: list[tuple[bytes, str]], kind: str | None = None) -> dict:
    """All pages in one request. Raises scanner.ScannerNotConfigured, ValueError for unreadable files, NotInsurance."""
    client = scanner._get_client()
    contents = []
    for number, (data, mime_type) in enumerate(pages, start=1):
        data, mime_type = scanner._prepare_media_for_ocr(data, mime_type)
        contents += [f"Page {number} of {len(pages)}:", types.Part.from_bytes(data=data, mime_type=mime_type)]
    hint = f"\nThe person says this is: {kind.replace('_', ' ')}." if kind in KINDS else ""
    contents.append(PROMPT + hint)
    response = client.models.generate_content(
        model=config.GEMINI_MODEL, contents=contents,
        config=types.GenerateContentConfig(response_mime_type="application/json", temperature=0),
    )
    found = clean(scanner._parse_json_response(response.text or ""))
    if found["document_kind"] == "not_insurance":
        raise NotInsurance("This doesn't look like an insurance denial or statement.")
    return found
