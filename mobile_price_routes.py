"""iOS app API: price a scan or procedure before care, from the cash prices hospitals post in their own price files."""

from __future__ import annotations

import re
import statistics

from fastapi import APIRouter, Depends, HTTPException

import mobile_auth
from api import _check_tools_rate_limit
from mobile_routes import ok
from price_shopper import shop_for_procedure

router = APIRouter(prefix="/api/m")

# Common care people can plan for, in plain words. The codes are the ones hospital price files list them under.
# Only care that hospitals actually post cash prices for: EKGs and deliveries were left out because no price file had them.
PROCEDURES = [
    ("imaging", "72148", "MRI of the lower back", "Lumbar spine, without contrast"),
    ("imaging", "72141", "MRI of the neck", "Cervical spine, without contrast"),
    ("imaging", "70551", "MRI of the brain", "Without contrast"),
    ("imaging", "70553", "MRI of the brain, with contrast", "Without and then with contrast"),
    ("imaging", "73721", "MRI of the knee, hip or ankle", "A leg joint, without contrast"),
    ("imaging", "73221", "MRI of the shoulder, elbow or wrist", "An arm joint, without contrast"),
    ("imaging", "74177", "CT of the belly and pelvis", "With contrast"),
    ("imaging", "74176", "CT of the belly and pelvis, no contrast", "Without contrast"),
    ("imaging", "71046", "Chest X-ray", "Two views"),
    ("imaging", "77067", "Screening mammogram", "Both breasts"),
    ("imaging", "76856", "Pelvic ultrasound", "Complete"),
    ("imaging", "76805", "Pregnancy ultrasound", "After the first trimester"),
    ("imaging", "93306", "Echocardiogram", "Ultrasound of the heart"),
    ("tests", "85025", "Complete blood count (CBC)", "Blood test"),
    ("tests", "80053", "Comprehensive metabolic panel", "Blood test"),
    ("tests", "80061", "Cholesterol panel", "Lipid blood test"),
    ("tests", "84443", "Thyroid test (TSH)", "Blood test"),
    ("tests", "83036", "A1C", "Diabetes blood test"),
    ("tests", "81001", "Urinalysis", "Urine test"),
    ("procedures", "45378", "Colonoscopy", "Diagnostic"),
    ("procedures", "45385", "Colonoscopy with polyp removal", "Snare technique"),
    ("procedures", "43239", "Upper endoscopy with biopsy", "EGD"),
    ("procedures", "29881", "Knee arthroscopy", "Meniscus repair or trim"),
    ("procedures", "47562", "Gallbladder removal", "Laparoscopic"),
    ("procedures", "49505", "Inguinal hernia repair", "Open, age 5 and over"),
    ("procedures", "27447", "Knee replacement", "Total"),
    ("procedures", "27130", "Hip replacement", "Total"),
    ("visits", "99284", "ER visit, moderately serious", "Level 4 emergency visit"),
    ("visits", "99285", "ER visit, very serious", "Level 5 emergency visit"),
    ("visits", "99213", "Doctor visit, existing patient", "Low-complexity office visit"),
    ("visits", "90837", "Therapy session", "60 minutes"),
]
CATEGORIES = {"imaging": "Scans and imaging", "tests": "Lab tests", "procedures": "Procedures and surgery",
              "visits": "Visits"}
BY_CODE = {code: (category, name, detail) for category, code, name, detail in PROCEDURES}
RADIUS_MILES = 50
SHOWN = 15


@router.get("/prices/procedures")
async def procedures(device_id: str = Depends(mobile_auth.device_from_request)):
    return ok({"categories": [
        {"key": key, "title": title,
         "procedures": [{"code": code, "name": name, "detail": detail} for category, code, name, detail in PROCEDURES if category == key]}
        for key, title in CATEGORIES.items()
    ]})


def cash_prices(cpt_code: str, zip_code: str) -> dict:
    """Hospitals within 50 miles that post a cash price for this code, cheapest first, and the spread across all of them."""
    found = shop_for_procedure(cpt_code, zip_code, radius_miles=RADIUS_MILES, limit=10_000, sort_by="price")
    if not found.get("zip_center"):
        raise HTTPException(400, "We don't know that ZIP code. Check it in Settings.")
    priced = sorted((p for p in found["providers"] if (p.get("cash_price") or 0) > 0), key=lambda p: (p["cash_price"], p["distance_miles"]))
    prices = [p["cash_price"] for p in priced]
    category, name, detail = BY_CODE[cpt_code]
    return {
        "procedure": {"code": cpt_code, "name": name, "detail": detail,
                      "medicare_rate": (found.get("procedure") or {}).get("medicare_rate") or None},
        "area": {"zip": zip_code, "city": found["zip_center"].get("city"), "state": found["zip_center"].get("state")},
        "radius_miles": RADIUS_MILES,
        "count": len(priced),
        "lowest": prices[0] if prices else None,
        "median": round(statistics.median(prices), 2) if prices else None,
        "highest": prices[-1] if prices else None,
        "hospitals": [{
            "facility_id": p["facility_id"], "name": p["name"], "city": p["city"], "state": p["state"],
            "kind": p["facility_type_label"], "distance_miles": p["distance_miles"],
            "cash_price": round(p["cash_price"], 2),
            "list_price": round(p["gross_charge"], 2) if p.get("gross_charge") and p["gross_charge"] > p["cash_price"] else None,
            "grade": p.get("billing_grade"), "phone": p.get("phone") or None,
        } for p in priced[:SHOWN]],
    }


@router.get("/prices/{cpt_code}")
async def prices(cpt_code: str, zip: str = "", device_id: str = Depends(mobile_auth.device_from_request)):
    if cpt_code not in BY_CODE:
        raise HTTPException(404, "We don't price that yet.")
    if not re.fullmatch(r"\d{5}", zip.strip()):
        raise HTTPException(400, "zip must be a 5-digit US ZIP code")
    if not _check_tools_rate_limit(f"m-prices:{device_id}"):
        raise HTTPException(429, "Too many price checks in a short time. Try again in a few minutes.")
    return ok(cash_prices(cpt_code, zip.strip()))
