"""Surgery at an independent surgery center, which Medicare pays much less than a hospital for the same operation."""

from __future__ import annotations

import re

import config
from db import get_db
from validators.equipment_prices import fee_year
from validators.modifiers import modifiers_of
from validators.pricing import get_medicare_rate, units_of

_CENTER = re.compile(r"\bambulatory surg|\bsurg(?:ery|ical) (?:center|centre|ctr)\b|\bsurgi-?(?:center|centre)\b|\bASC\b", re.I)
# A hospital's own outpatient surgery department is paid hospital rates, whatever it's called.
_HOSPITAL = re.compile(r"hospital|medical (?:center|centre|ctr)|health|clinic|universit|regional|infirmary|department|\bdept\b|\bmed ctr\b", re.I)
SURGEON_ONLY = {"26", "80", "81", "82", "AS"}  # a reading or an assistant: no payment to the center


def is_surgery_center(provider_name: str | None) -> bool:
    """True only when the name says so and nothing in it points to a hospital."""
    name = " ".join((provider_name or "").split())
    if not name or _HOSPITAL.search(name):
        return False
    if _CENTER.search(name):
        return True
    with get_db() as db:
        kinds = {row["facility_type"] for row in db.execute("SELECT facility_type FROM facilities WHERE lower(name) = lower(?)", (name,))}
    return kinds == {"asc"}


def surgery_center_rate(code: str | None, date_of_service: str | None = None) -> dict | None:
    """What Medicare pays a surgery center, before local adjustment: {"rate", "year"}. The surgeon's fee is separate."""
    year = fee_year("asc_medicare_rates", "effective_year", date_of_service)
    with get_db() as db:
        row = db.execute("SELECT medicare_asc_rate FROM asc_medicare_rates WHERE cpt_code = ? AND effective_year = ? AND medicare_asc_rate > 0 LIMIT 1",
                         (code or "", year)).fetchone()
    return {"rate": row["medicare_asc_rate"], "year": year} if row else None


def check_surgery_center(item: dict, locality: str, markup_threshold: float, high_markup_threshold: float) -> dict | None:
    """{"finding": a finding or None} for a surgery on Medicare's surgery center list, else None. Call it only for a bill
    from a surgery center. The surgeon's fee is added because the bill may cover both."""
    charged = float(item.get("charged_amount") or 0)
    printed = modifiers_of(item)
    center = surgery_center_rate(item.get("cpt_code"), item.get("date_of_service")) if charged and not printed & SURGEON_ONLY else None
    if not center:
        return None
    count = units_of(item) * (2 if "50" in printed else 1)
    surgeon = round((get_medicare_rate(item["cpt_code"], locality, f"{center['year']}-01-01") or 0) * count, 2)
    facility = round(center["rate"] * count, 2)
    total = round(surgeon + facility, 2)
    markup = charged / total
    if markup <= markup_threshold:
        return {"finding": None}
    parts = f" (${facility:,.2f} to the center and ${surgeon:,.2f} to the surgeon)" if surgeon else ""
    finding = {
        "type": "price_markup", "rule_id": "RULE_SURGERY_CENTER_VS_MEDICARE", "severity": "high" if markup > high_markup_threshold else "medium",
        "line_item": item, "charged": charged, "medicare_rate": total, "physician_rate": surgeon, "units": count, "rate_year": center["year"],
        "markup_multiple": round(markup, 1), "potential_savings": round(charged - total * markup_threshold, 2),
        "message": (f"You were charged ${charged:,.2f} for {item.get('description') or 'this surgery'} at a surgery center. Medicare's national "
                    f"rate there is ${total:,.2f}{parts}. That's {markup:.1f}× Medicare. Centers don't have to charge Medicare's rate, but a gap "
                    "this size is worth asking about."),
        "evidence": {"source": "cms_asc_payment_rates", "limitations": "A national rate: Medicare adjusts it for local wages. Implants may be billed separately."},
    }
    if item.get("patient_responsibility") is not None:
        finding["patient_responsibility"] = item["patient_responsibility"]
    return {"finding": finding}
