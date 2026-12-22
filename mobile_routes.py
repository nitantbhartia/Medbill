"""iOS app API: device registration, onboarding profile, events, hospital lookup, data deletion."""

from __future__ import annotations

import json
import re

from fastapi import APIRouter, Depends, HTTPException, Request

import config
import hospital_corrections
import inbound_bills
import mail_orders
import mobile_accounts
import mobile_auth
import outcome_stats
from api import _check_rate_limit, _request_client_key
from compliance import delete_bill_data, log_audit, record_consent
from db import get_db
from hospital_seo import _display_city, _display_name, state_display_name
from procedure_pages import _haversine_miles, get_zip_latlon

router = APIRouter(prefix="/api/m")

ZIP_PATTERN = re.compile(r"\d{5}")
PROFILE_CHOICES = {
    "bill_type": config.MOBILE_BILL_TYPES,
    "amount_band": config.MOBILE_AMOUNT_BANDS,
    "insurance_status": config.MOBILE_INSURANCE_STATUSES,
    "due_band": config.MOBILE_DUE_BANDS,
    "attribution_source": config.MOBILE_ATTRIBUTION_SOURCES,
    "onboarding_variant": config.MOBILE_ONBOARDING_VARIANTS,
}


def ok(data) -> dict:
    return {"status": "ok", "data": data}


@router.post("/device")
async def register_device(request: Request, payload: dict):
    if not _check_rate_limit(f"m-register:{_request_client_key(request)}", config.MOBILE_REGISTER_LIMIT_PER_HOUR):
        raise HTTPException(429, "Too many new devices from this network. Try again later.")
    return ok(mobile_auth.register_device(str(payload.get("app_version", ""))))


def _validated_profile(payload: dict) -> dict:
    """Keep only known onboarding answers, rejecting unknown values with 400."""
    fields = {}
    for name, allowed in PROFILE_CHOICES.items():
        value = payload.get(name)
        if value is None:
            continue
        if value not in allowed:
            raise HTTPException(400, f"Unknown value for {name}")
        fields[name] = value
    zip_code = payload.get("zip_code")
    if zip_code is not None:
        if not ZIP_PATTERN.fullmatch(str(zip_code)):
            raise HTTPException(400, "zip_code must be a 5-digit US ZIP code")
        fields["zip_code"] = str(zip_code)
    situations = payload.get("situations")
    if situations is not None:
        if not isinstance(situations, list) or not set(situations) <= config.MOBILE_SITUATIONS:
            raise HTTPException(400, "Unknown value for situations")
        fields["situations_json"] = json.dumps(sorted(set(situations)))
    facility_id = payload.get("hospital_facility_id")
    if facility_id is not None:
        fields["hospital_facility_id"] = str(facility_id)[:20]
    return fields


@router.post("/profile")
@router.patch("/profile")
async def save_profile(payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    fields = _validated_profile(payload)
    if fields:
        assignments = ", ".join(f"{name} = ?" for name in fields)
        with get_db() as db:
            db.execute(f"UPDATE mobile_devices SET {assignments} WHERE device_id = ?", (*fields.values(), device_id))
    return ok({"saved": True})


@router.get("/inbound-notes")
async def inbound_notes(device_id: str = Depends(mobile_auth.device_from_request)):
    """Emails to the private address that didn't become a bill, and why."""
    return ok({"notes": inbound_bills.notes_for(device_id)})


@router.delete("/inbound-notes/{note_id}")
async def dismiss_inbound_note(note_id: int, device_id: str = Depends(mobile_auth.device_from_request)):
    inbound_bills.dismiss_note(device_id, note_id)
    return ok({"ok": True})


@router.post("/events")
async def record_event(payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    name = payload.get("name")
    props = json.dumps(payload.get("props") or {})
    if name in config.MOBILE_EVENT_NAMES and len(props) <= config.MOBILE_EVENT_PROPS_MAX_BYTES \
            and _check_rate_limit(f"m-events:{device_id}", config.MOBILE_EVENTS_PER_DEVICE):
        with get_db() as db:
            db.execute(
                "INSERT INTO mobile_events (device_id, name, props_json) VALUES (?, ?, ?)", (device_id, name, props)
            )
    return ok({"ok": True})


# What people call a hospital, against what it's filed under.
SEARCH_PHRASES = {"mass general": "massachusetts general", "mgh": "massachusetts general", "ucsd": "uc san diego",
                  "jackson memorial": "jackson health", "hopkins": "johns hopkins", "cedars sinai": "cedars-sinai",
                  "sloan kettering": "memorial sloan", "msk": "memorial sloan", "upenn": "university of pennsylvania",
                  "penn medicine": "university of pennsylvania", "nyp": "newyork-presbyterian", "ny presbyterian": "newyork-presbyterian"}
# A word typed one way can be filed another: "St" or "Saint", "Med" or "Medical".
SEARCH_WORDS = {"st": ("st", "saint"), "saint": ("saint", "st"), "mt": ("mt", "mount"), "mount": ("mount", "mt"),
                "univ": ("univ", "university"), "university": ("university", "univ"), "med": ("med", "medical"),
                "medical": ("medical", "med"), "ctr": ("ctr", "center"), "center": ("center", "ctr"),
                "hosp": ("hosp", "hospital"), "hospital": ("hospital", "hosp"), "childrens": ("children",),
                "children's": ("children",), "gen": ("gen", "general"), "general": ("general", "gen")}


def _search_terms(query: str) -> list[tuple[str, ...]]:
    """Each word the name must contain, as the spellings any one of which counts."""
    text = " ".join(query.lower().replace("\u2019", "'").split())
    for phrase, filed in SEARCH_PHRASES.items():
        if text == phrase or text.startswith(phrase + " "):
            text = filed + text[len(phrase):]
    return [SEARCH_WORDS.get(word, (word,)) for word in text.split()][:6]


@router.get("/hospitals/near")
async def hospitals_near(zip: str = "", device_id: str = Depends(mobile_auth.device_from_request)):
    """The hospitals closest to a ZIP code, nearest first, so most people can tap theirs instead of typing it."""
    if not ZIP_PATTERN.fullmatch(zip):
        raise HTTPException(400, "zip must be a 5-digit US ZIP code")
    if not _check_rate_limit(f"m-search:{device_id}", config.MOBILE_SEARCHES_PER_HOUR):
        raise HTTPException(429, "Too many searches. Try again in a bit.")
    here = get_zip_latlon(zip)
    if not here:
        return ok({"hospitals": []})
    reach = config.PRICE_LIST_RADIUS_MILES / 69 + 0.1  # degrees of latitude, a little generous; the miles below decide
    with get_db() as db:
        rows = db.execute(
            "SELECT facility_id, name, city, state, lat, lon FROM listed_hospitals "
            "WHERE lat BETWEEN ? AND ? AND lon IS NOT NULL", (here[0] - reach, here[0] + reach)).fetchall()
    closed = hospital_corrections.closed_ids()  # an old bill from one can still be found by name
    near = sorted(((_haversine_miles(*here, row["lat"], row["lon"]), row) for row in rows), key=lambda pair: (pair[0], pair[1]["name"]))
    return ok({"hospitals": [
        {
            "facility_id": row["facility_id"],
            "name": _display_name(row["name"], row["facility_id"]),
            "city": _display_city(row["city"]),
            "state": state_display_name(row["state"]),
            "miles": round(miles, 1),
        }
        for miles, row in near if miles <= config.PRICE_LIST_RADIUS_MILES and row["facility_id"] not in closed
    ][:config.MOBILE_NEARBY_HOSPITALS]})


@router.get("/hospitals/search")
async def search_hospitals(q: str = "", device_id: str = Depends(mobile_auth.device_from_request)):
    query = q.strip()
    if len(query) < 2:
        return ok({"hospitals": []})
    if not _check_rate_limit(f"m-search:{device_id}", config.MOBILE_SEARCHES_PER_HOUR):
        raise HTTPException(429, "Too many searches. Try again in a bit.")
    token = f"%{query}%"
    terms = _search_terms(query)
    # Each word has to start a word in the name, so "st" finds "St Mary" but not "West".
    starts = ("{}%", "% {}%", "%-{}%", "%({}%")
    every_word = " AND ".join("(" + " OR ".join("name LIKE ?" for _ in spellings for _ in starts) + ")" for spellings in terms) or "0"
    word_args = [start.format(spelling) for spellings in terms for spelling in spellings for start in starts]
    with get_db() as db:
        rows = db.execute(
            "SELECT facility_id, name, city, state FROM listed_hospitals "
            f"WHERE name LIKE ? OR city LIKE ? OR ({every_word}) "
            "ORDER BY CASE WHEN lower(name) LIKE lower(?) THEN 0 WHEN name LIKE ? THEN 1 ELSE 2 END, name LIMIT ?",
            (token, token, *word_args, f"{query}%", token, config.MOBILE_HOSPITAL_SEARCH_LIMIT),
        ).fetchall()
    hospitals = [
        {
            "facility_id": row["facility_id"],
            "name": _display_name(row["name"], row["facility_id"]),
            "city": _display_city(row["city"]),
            "state": state_display_name(row["state"]),
        }
        for row in rows
    ]
    return ok({"hospitals": hospitals})


@router.get("/stats")
async def public_stats():
    """Verified savings across all users, for the welcome screen. Null until the totals are big enough to state."""
    with get_db() as db:
        row = db.execute(
            "SELECT COUNT(*) AS bills, COALESCE(SUM(saved), 0) AS total FROM (SELECT bill_id, MAX(actual_savings) AS saved "
            "FROM dispute_outcomes WHERE verified = 1 AND actual_savings > 0 GROUP BY bill_id)").fetchone()
    if row["total"] < config.VERIFIED_STATS_MIN_TOTAL or row["bills"] < config.VERIFIED_STATS_MIN_BILLS:
        return ok({"verified": None})
    return ok({"verified": {"total_saved": round(row["total"]), "bills": row["bills"]}})


@router.get("/hospital-insight")
async def hospital_insight(facility_id: str, device_id: str = Depends(mobile_auth.device_from_request)):
    """Real CMS-based markup for one hospital, or null when too few procedures were compared."""
    with get_db() as db:
        row = db.execute(
            "SELECT h.name, h.facility_id, h.city, h.state, m.avg_markup_vs_medicare, m.billing_grade, "
            "m.procedures_compared, m.computed_at FROM hospitals h "
            "JOIN billing_metrics m ON m.facility_id = h.facility_id "
            "WHERE h.facility_id = ? AND m.avg_markup_vs_medicare > 0 AND m.procedures_compared >= ?",
            (facility_id, config.RANKING_MIN_PROCEDURES),
        ).fetchone()
    if not row:
        return ok(None)
    return ok({
        "name": _display_name(row["name"], row["facility_id"]),
        "city": _display_city(row["city"]),
        "state": state_display_name(row["state"]),
        "avg_markup": round(row["avg_markup_vs_medicare"], 1),
        "billing_grade": row["billing_grade"] if row["procedures_compared"] >= config.GRADE_MIN_PROCEDURES else None,
        "procedures_compared": row["procedures_compared"],
        "as_of": str(row["computed_at"] or "")[:10] or None,
        "outcomes": outcome_stats.get_hospital_outcomes(facility_id),
    })


def delete_bill_everywhere(bill_id: int) -> bool:
    """Delete a bill. True when a letter we mailed for it is already on its way and can't be stopped."""
    letter_on_its_way = mail_orders.forget_bill(bill_id)
    delete_bill_data(bill_id)
    return letter_on_its_way


@router.delete("/device")
def delete_device(device_id: str = Depends(mobile_auth.device_from_request)):
    """'Delete my data': every bill this device scanned, plus its events, entitlement and registration."""
    with get_db() as db:
        bill_ids = [r["bill_id"] for r in db.execute(
            "SELECT bill_id FROM bill_access_sessions WHERE session_id = ?", (device_id,)
        ).fetchall()]
    for bill_id in bill_ids:
        delete_bill_data(bill_id)
    import device_appeals  # here, not at the top: it imports this module's neighbours
    device_appeals.delete_for_device(device_id)
    mobile_accounts.forget_device(device_id)
    log_audit(action="mobile_delete_device", resource_type="device", resource_id=device_id)
    return ok({"deleted": True})


@router.post("/consent")
async def data_improvement_consent(payload: dict, device_id: str = Depends(mobile_auth.device_from_request)):
    """The opt-in "Help improve BillKarma" choice. Off unless the user says yes; logged either way."""
    granted = payload.get("granted")
    if not isinstance(granted, bool):
        raise HTTPException(400, "granted must be true or false")
    with get_db() as db:
        db.execute("UPDATE mobile_devices SET data_improvement = ? WHERE device_id = ?", (int(granted), device_id))
    record_consent(None, None, "data_improvement" if granted else "data_improvement_withdrawn",
                   config.DATA_IMPROVEMENT_CONSENT_VERSION)
    return ok({"granted": granted})
