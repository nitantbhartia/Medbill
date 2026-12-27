"""Ambulance charges, against Medicare's ambulance fee schedule for the place of pickup.

Most ambulance companies don't have to charge what Medicare pays, and the federal No Surprises Act covers air ambulances
only. So everything here is a question to ask: it never counts toward a total and never says a charge isn't owed."""

from __future__ import annotations

import re

import config
import local_rates
import scan_dates
from validators.duplicates import find_duplicates
from validators.modifiers import modifiers_of
from validators.pricing import units_of, years_for

# Our own words for the codes on CMS's ambulance fee schedule.
RIDES = {
    "A0426": "Ambulance ride, advanced life support, not an emergency",
    "A0427": "Ambulance ride, advanced life support, emergency",
    "A0428": "Ambulance ride, basic life support, not an emergency",
    "A0429": "Ambulance ride, basic life support, emergency",
    "A0430": "Air ambulance, airplane",
    "A0431": "Air ambulance, helicopter",
    "A0432": "Paramedic help sent to a volunteer ambulance",
    "A0433": "Ambulance ride, advanced life support, level 2",
    "A0434": "Ambulance ride, specialty care transport",
}
MILES = {"A0425": "Ambulance miles", "A0435": "Air ambulance miles, airplane", "A0436": "Air ambulance miles, helicopter"}
NAMES = {**RIDES, **MILES}
AIR = {"A0430", "A0431", "A0435", "A0436"}
RURAL_FIRST_MILES = 17  # Medicare pays more for these at a rural pickup (42 CFR 414.610(c)(5)(i))

_PRINTED_MILES = re.compile(r"(?<![\d.,])(\d{1,4}(?:\.\d{1,2})?)\s*(?:loaded\s+|statute\s+)?(?:miles?|mi)\b", re.I)
_SOUNDS_LIKE_A_RIDE = re.compile(r"ambulance|transport|\b(?:ALS|BLS|SCT|EMS)\b|life support|\bride\b|base rate|helicopter|rotor|fixed wing", re.I)

NOT_BOUND = {
    False: "Unless you have Medicare, an ambulance company generally doesn't have to charge its price, and the federal No Surprises Act doesn't cover ground "
           "ambulances, though some states have their own rules. Ask what they would accept, and whether you qualify for a discount.",
    True: "Unless you have Medicare, an air ambulance company generally doesn't have to charge its price. If you have insurance and the company was out of "
          "network, the No Surprises Act limits what you pay to your in-network share. Ask how the claim was handled.",
}


def fee(code: str | None, pickup_zip: str | None, date_of_service: str | None = None) -> dict | None:
    """Medicare's fee for one ride or one mile (see local_rates.ambulance_fee), for the year of service."""
    return local_rates.ambulance_fee(code, pickup_zip, *years_for(date_of_service)) if code in NAMES else None


def miles_fee(rates: dict, miles: float) -> float:
    first = min(miles, RURAL_FIRST_MILES) if rates["first_miles_rate"] else 0
    return first * (rates["first_miles_rate"] or 0) + (miles - first) * rates["rate"]


def rate_words(rates: dict, code: str) -> str:
    """'$597.68', '$9.33 a mile' or '$14.13 a mile for the first 17 miles, then $9.42'."""
    if code not in MILES:
        return f"${rates['rate']:,.2f}"
    if rates["first_miles_rate"]:
        return f"${rates['first_miles_rate']:,.2f} a mile for the first {RURAL_FIRST_MILES} miles, then ${rates['rate']:,.2f}"
    return f"${rates['rate']:,.2f} a mile"


def _miles_on(item: dict) -> float | None:
    """How far, or None when the bill doesn't clearly say: a quantity of 1 usually means the miles weren't read."""
    printed = _PRINTED_MILES.search(str(item.get("description") or ""))
    if printed and float(printed[1]) > 0:
        return float(printed[1])
    quantity = units_of(item)
    # Bills give tenths of a mile and we keep whole ones, so 12 may have been 12.9: count the part we lost.
    return quantity + 1 if quantity > 1 else None


def _price_finding(item: dict, pickup_zip: str | None, threshold: float) -> dict | None:
    code, charged = item.get("cpt_code"), item.get("charged_amount")
    rates = fee(code, pickup_zip, item.get("date_of_service"))
    if not rates or not charged:
        return None
    units = _miles_on(item) if code in MILES else units_of(item)
    if not units:
        return None
    medicare = round(miles_fee(rates, units) if code in MILES else rates["rate"] * units, 2)
    markup = charged / medicare
    if markup <= threshold:
        return None
    what = "these miles" if code in MILES else "this ambulance ride" if units == 1 else f"{units} ambulance rides"
    return {
        "type": "ambulance_price", "rule_id": "RULE_AMBULANCE_VS_MEDICARE", "severity": "low", "line_item": item,
        "charged": charged, "medicare_rate": medicare, "markup_multiple": round(markup, 1), "rate_year": rates["year"],
        "rate_zip": pickup_zip[:5], "pickup_area": rates["density"], "potential_savings": 0,
        "message": (f"Worth asking about: you were charged ${charged:,.2f} for {what}. For a pickup in ZIP {pickup_zip[:5]}, Medicare "
                    f"pays {rate_words(rates, code)}{f', about ${medicare:,.2f} for this distance' if code in MILES else ''}. "
                    f"That's {markup:.1f}\u00d7 Medicare. {NOT_BOUND[code in AIR]}"),
    }


def _pairing_findings(line_items: list[dict]) -> list[dict]:
    """Medicare's rule is one ride line and one mileage line for each one-way trip (Claims Processing Manual, chapter 15,
    section 30.2.1). A company that doesn't bill miles has no mileage line, so rides alone prove nothing."""
    rides = [item for item in line_items if item.get("cpt_code") in RIDES]
    miles = [item for item in line_items if item.get("cpt_code") in MILES]
    note = {"type": "ambulance_question", "rule_id": "RULE_AMBULANCE_PAIRS", "severity": "low", "potential_savings": 0}
    if miles and not rides:
        if any(_SOUNDS_LIKE_A_RIDE.search(str(item.get("description") or "")) for item in line_items if item not in miles):
            return []  # the ride is there, without a code we could read
        return [{**note, "line_item": miles[0], "message": (
            "Worth asking about: this bill charges for ambulance miles but shows no charge for the ride. Medicare's rules pair the "
            "two. Ask whether a page is missing or a separate bill for the ride is coming, so you see the full price before you pay.")}]
    findings = []
    for day in dict.fromkeys(item.get("date_of_service") for item in rides if item.get("date_of_service")):
        today = [item for item in rides if item.get("date_of_service") == day and "QL" not in modifiers_of(item)]
        distances = [item for item in miles if item.get("date_of_service") == day]
        if not distances or len(today) <= len(distances) or any(find_duplicates(item, line_items) for item in today):
            continue
        findings.append({**note, "line_item": today[-1], "related_items": today[:-1], "message": (
            f"Worth asking about: on {scan_dates.say(day) or 'the same day'} this bill has {len(today)} ambulance ride charges but "
            f"{len(distances)} mileage charge{'s' if len(distances) > 1 else ''}. Medicare's rules expect one of each for every "
            "one-way trip. If you took fewer rides than that, ask why each one is there.")})
    return findings


def check_ambulance(line_items: list[dict], pickup_zip: str | None, threshold: float = config.MEDICARE_MARKUP_THRESHOLD) -> list[dict]:
    """pickup_zip is the ZIP code the person gave us for where care was given. The company's own address says nothing about
    where they were picked up, so it is never used. Without a pickup ZIP code, prices aren't compared."""
    prices = [_price_finding(item, pickup_zip, threshold) for item in line_items if item.get("cpt_code") in NAMES]
    return [finding for finding in prices if finding] + _pairing_findings(line_items)
