"""Injected and infused drugs, against Medicare's quarterly payment limits (average sales price plus a set share).

The limit is for one billing unit, such as 10 mg, so a price means nothing until we know how many units a line covers. A
line is compared only when the bill prints a quantity and a dose that agree with each other. Otherwise nothing is said."""

from __future__ import annotations

import math
import re
from datetime import date

import config
import scan_dates
from db import get_db
from validators.quantity import mue_limit

_KINDS = {  # what a unit measures, and how many of the smallest unit it holds
    "MG": ("mass", 1), "MCG": ("mass", 0.001), "UG": ("mass", 0.001), "G": ("mass", 1000), "GM": ("mass", 1000), "GRAM": ("mass", 1000),
    "ML": ("volume", 1), "CC": ("volume", 1),
    "UNIT": ("units", 1), "UNITS": ("units", 1), "IU": ("units", 1), "USP UNIT": ("units", 1), "USP UNITS": ("units", 1),
}
_NUMBER = r"\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d*\.\d+|\d+"
_UNIT = "|".join(sorted(_KINDS, key=len, reverse=True))
_DOSAGE = re.compile(rf"({_NUMBER})\s*({_UNIT})", re.I)
_STATED = re.compile(rf"(?<![\d.,])({_NUMBER})\s*({_UNIT})\b(\s*/\s*(?:1\s*)?(?:ML|CC|KG|HR|H|MIN|DOSE)\b)?", re.I)
_COUNTED = re.compile(r"\b\d+\s*(?:VIALS?|AMPS?|AMPULES?|SYRINGES?|SYR|BAGS?|DOSES?|TABS?|TABLETS?|CAPS?|EA|EACH|PENS?|PKG|BOX)\b|\bX\s*\d+\b|\b\d+\s*X\b", re.I)
# Words many drugs share. Matching on these would let a misread code pass for the right drug.
_SHARED_WORDS = {"INJECTION", "INJECT", "INFUSION", "SOLUTION", "SODIUM", "CHLORIDE", "SULFATE", "ACETATE", "PHOSPHATE", "HYDROCHLORIDE",
                 "RECOMBINANT", "BIOSIMILAR", "HUMAN", "SINGLE", "MULTIPLE", "PRESERVATIVE", "STERILE", "POTASSIUM", "CALCIUM", "UNITS"}


def drug_limit(code: str | None, on: date) -> dict | None:
    """Medicare's limit for one unit of a drug on a day. None outside the quarters we hold: drug prices move too much to borrow another's."""
    with get_db() as db:
        row = db.execute("SELECT * FROM drug_price_limits WHERE code = ? AND starts_on <= ? AND ends_on >= ? LIMIT 1",
                         (code or "", on.isoformat(), on.isoformat())).fetchone()
    return {**dict(row), "period": f"{date.fromisoformat(row['starts_on']):%B} to {date.fromisoformat(row['ends_on']):%B %Y}"} if row else None


def _measure(number: str, unit: str) -> tuple[str, float]:
    kind, size = _KINDS[" ".join(unit.upper().split())]
    return kind, float(number.replace(",", "")) * size


def unit_size(dosage: str) -> tuple[str, float] | None:
    """("mass", 10) for "10 MG". None for a unit that isn't one plain amount, such as "up to 5 MG" or a two-drug mix."""
    match = _DOSAGE.fullmatch(dosage.strip())
    return _measure(*match.groups()) if match else None


def stated_dose(description: str, kind: str) -> float | None:
    """The one amount of this kind that a bill line names. None when there's no amount, more than one, a strength per mL
    (which says nothing about how much was given) or a count of vials."""
    if _COUNTED.search(description):
        return None
    amounts = set()
    for number, unit, per in _STATED.findall(description):
        measured, amount = _measure(number, unit)
        if measured == kind:
            if per:
                return None
            amounts.add(round(amount, 6))
    return amounts.pop() if len(amounts) == 1 else None


def _words(text: str) -> set[str]:
    return {word for word in re.findall(r"[A-Z]{5,}", text.upper()) if word not in _SHARED_WORDS}


def same_drug(billed: str, listed: str) -> bool:
    """The bill and Medicare's list share the drug's name. CMS cuts long names short, so seven letters are enough."""
    return any(a == b or (len(a) >= 7 and len(b) >= 7 and a[:7] == b[:7]) for a in _words(billed) for b in _words(listed))


def agreed_units(item: dict, limit: dict) -> tuple[int, float] | None:
    """(units billed, the most units the line could mean), or None when the bill leaves any doubt.

    A quantity of 1 is what a scan fills in when none is printed, so it never counts as known. The dose has to be one unit's
    ("per 1 mg", quantity 4) or the whole quantity's ("4 mg", quantity 4). In the second case the line could also mean four
    4 mg vials, so the caller has to allow for that many, unless Medicare's daily limit rules it out."""
    try:
        quantity = float(item.get("quantity") or 0)
    except (TypeError, ValueError):
        return None
    size, description = unit_size(limit["dosage"]), item.get("description") or ""
    if quantity < 2 or quantity != int(quantity) or not size or not same_drug(description, limit["description"]):
        return None
    dose = stated_dose(description, size[0])
    if not dose:
        return None
    if math.isclose(dose, size[1]):
        return int(quantity), quantity
    if not math.isclose(dose, quantity * size[1]):
        return None
    most, daily = quantity * dose / size[1], mue_limit(limit["code"], item.get("date_of_service"))
    return int(quantity), quantity if daily and quantity <= daily[0] < most else most


def check_drug(item: dict, markup_threshold: float) -> dict | None:
    """A question, never an amount owed: hospitals usually charge far above this limit and insurers set their own prices."""
    on = scan_dates.parse(item.get("date_of_service"))
    charged = float(item.get("charged_amount") or 0)
    limit = drug_limit(item.get("cpt_code"), on) if on and charged else None
    units = agreed_units(item, limit) if limit else None
    if not units:
        return None
    billed, most = units
    price, highest = limit["payment_limit"] * billed, limit["payment_limit"] * most
    if round(price, 2) == 0 or charged <= highest * markup_threshold or charged - highest < config.PRICE_QUESTION_MIN_GAP:
        return None
    markup = round(charged / price, 1)
    return {
        "type": "drug_price", "rule_id": "RULE_DRUG_VS_MEDICARE_LIMIT", "severity": "low", "line_item": item, "charged": charged,
        "medicare_rate": round(price, 2), "units": billed, "unit_size": limit["dosage"], "rate_year": limit["period"],
        "markup_multiple": markup, "potential_savings": 0,
        "message": (f"You were charged ${charged:,.2f} for {billed} units of {item['description']}. Medicare's limit for {billed} units "
                    f"of {limit['dosage']} each is ${price:,.2f} ({limit['period']}). Hospitals often charge well above that for drugs, and "
                    "insurers set their own prices, so this isn't proof of a mistake. It's worth asking how the price was set and "
                    "whether the number of units is right."),
        "evidence": {"source": "cms_part_b_drug_limits", "limitations": "Hospitals don't have to charge Medicare's limit."},
    }
