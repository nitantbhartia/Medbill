"""CMS's prices for what the doctor and hospital fee schedules leave out: drugs, medical equipment and surgery centers.
The bill check, the price lookup pages and the assistant tool all come through here."""

from __future__ import annotations

from datetime import date

import scan_dates
from validators.drug_prices import agreed_units, check_drug, drug_limit
from validators.equipment_prices import check_equipment, equipment_fees, matching_fee
from validators.surgery_center import check_surgery_center, surgery_center_rate

DRUG_SOURCE = "https://www.cms.gov/medicare/payment/part-b-drugs/asp-pricing-files"
EQUIPMENT_SOURCE = "https://www.cms.gov/medicare/payment/fee-schedules/dmepos/dmepos-fee-schedule"
SURGERY_CENTER_SOURCE = "https://www.cms.gov/medicare/payment/prospective-payment-systems/ambulatory-surgical-center-asc/asc-payment-rates-addenda"
NOT_A_CAP = "It's a benchmark: hospitals and suppliers can charge more, and insurers set their own prices."


def check_official_price(item: dict, zip_code: str | None, locality: str, at_surgery_center: bool, markup_threshold: float,
                         high_markup_threshold: float) -> dict | None:
    """{"finding": a finding or None} when one of these price lists covers the line, else None: compare it as usual."""
    if at_surgery_center and (judged := check_surgery_center(item, locality, markup_threshold, high_markup_threshold)):
        return judged
    finding = check_drug(item, markup_threshold) or check_equipment(item, zip_code, markup_threshold)
    return {"finding": finding} if finding else None


def _money(amount: float) -> str:
    return f"${amount:,.2f}" if amount >= 1 else f"${amount:,.3f}"  # some drugs cost a fraction of a cent a unit


def lookup(code: str, zip_code: str = "", date_of_service: str | None = None) -> dict | None:
    """The official price of a drug or a piece of equipment, in words that say what one unit is. None for any other code."""
    code = (code or "").strip().upper()
    drug = drug_limit(code, scan_dates.parse(date_of_service) or date.today())
    if drug:
        return {"kind": "drug", "code": code, "description": drug["description"], "price": drug["payment_limit"], "one_unit_is": drug["dosage"] or None,
                "period": drug["period"], "source": DRUG_SOURCE,
                "summary": f"Medicare's limit for {code} ({drug['description']}) is {_money(drug['payment_limit'])} for each "
                           f"{drug['dosage'] or 'billing unit'}, {drug['period']}. Multiply it by the units on the bill, not by the number of vials. {NOT_A_CAP}"}
    fees = [row for row in equipment_fees(code, zip_code, date_of_service) if not row["modifier2"]]
    if not fees:
        return None
    first = fees[0]
    prices = [{"modifier": row["modifier"] or None, "terms": row["terms"], "fee": row["fee"]} for row in fees if row["fee"]]
    listed = "; ".join(_money(p["fee"]) + (f" {p['terms']} ({p['modifier']})" if p["terms"] else f" (with modifier {p['modifier']})" if p["modifier"] else "") for p in prices)
    summary = (f"Medicare's {first['year']} fee for {code} ({first['description']}) in {first['state']}: {listed}. {NOT_A_CAP}" if prices else
               f"Medicare has a {first['year']} fee for {code} ({first['description']}). It depends on where you live, so add your ZIP code.")
    return {"kind": "equipment", "code": code, "description": first["description"], "prices": prices, "state": first["state"] if prices else None,
            "period": str(first["year"]), "source": EQUIPMENT_SOURCE, "summary": summary}


def surgery_center_note(code: str, date_of_service: str | None = None) -> str | None:
    found = surgery_center_rate((code or "").strip().upper(), date_of_service)
    return (f"At an independent surgery center, Medicare pays the center ${found['rate']:,.2f} for this in {found['year']}, plus the surgeon's fee. "
            "That rate doesn't apply to a hospital's bill.") if found else None


def compare(item: dict, zip_code: str = "") -> dict | None:
    """For one charge: the official price, and the total for the line only when the units or the new/used/rented terms are clear."""
    found = lookup(item.get("cpt_code"), zip_code, item.get("date_of_service"))
    if not found:
        return None
    total = None
    if found["kind"] == "drug":
        limit = drug_limit(found["code"], scan_dates.parse(item.get("date_of_service")) or date.today())
        units = item.get("stated_units") or (agreed_units(item, limit) or (None,))[0]
        total = limit["payment_limit"] * units if units else None
        missing = "Ask for the number of billing units on the line. Without it the charge can't be compared with this price."
    else:
        fee = matching_fee(item, zip_code)
        total = fee["fee"] * max(1, int(item.get("quantity") or 1)) if fee else None
        missing = ("To compare, we need to know which of these prices fits: bought new (NU), bought used (UE) or rented (RR)." if found["prices"]
                   else "To compare, we need the patient's ZIP code, and whether the item was bought new (NU), bought used (UE) or rented (RR).")
    result = {key: value for key, value in found.items() if value is not None}
    charged = item.get("charged_amount")
    if total is None:
        return {**result, "cannot_compare_yet": missing}
    result["medicare_total"] = round(total, 2)
    if charged and round(total, 2):
        result["amount_charged"], result["times_medicare"] = charged, round(charged / total, 1)
        result["how_to_read_it"] = "A high multiple is common for drugs and supplies. It's worth asking about, not proof of a mistake."
    return result
