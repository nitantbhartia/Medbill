"""Braces, crutches, walkers, CPAP machines and other equipment, against Medicare's DMEPOS fee schedule.

Fees depend on where the patient lives and on whether the item was bought new (NU), bought used (UE) or rented (RR), so a line is
compared only when we know both."""

from __future__ import annotations

import json

import config
import scan_dates
from db import get_db
from debt_limits import STATE_NAMES
from validators.geo import state_of_zip
from validators.modifiers import modifiers_of

TERMS = {"NU": "bought new", "UE": "bought used", "RR": "rented by the month"}
DAILY_RENTALS = {"E0935", "E0936"}  # motion machines: the fee is for a day, not a month
FIRST_IMPLANT = "L8600"  # these L codes are put in during surgery and aren't something you take home


def fee_year(table: str, column: str, date_of_service: str | None) -> int | None:
    """The loaded year to compare with, chosen like validators.pricing does: no date means config.MEDICARE_PFS_YEAR, and
    a charge never gets a later year's prices unless it's older than all of them."""
    found = scan_dates.parse(date_of_service)
    wanted = found.year if found else config.MEDICARE_PFS_YEAR
    with get_db() as db:
        row = db.execute(f"SELECT {column} AS year FROM {table} WHERE {column} <= ? ORDER BY ABS({column} - ?) LIMIT 1",
                         (max(wanted, config.MEDICARE_PFS_YEAR), wanted)).fetchone()
    return row["year"] if row else None


def _fee_at(row: dict, state: str | None, area: str | None) -> float | None:
    """The fee where the patient lives: a former bidding area's own fee, the rural fee, or the state's."""
    by_state = json.loads(row["state_fees"]).get(state or "", {})
    return json.loads(row["area_fees"]).get(area or "") or (by_state.get("R") if area == "rural" else None) or by_state.get("NR")


def equipment_fees(code: str | None, zip_code: str | None, date_of_service: str | None = None) -> list[dict]:
    """Every fee listed for a code: [{modifier, modifier2, fee, terms, state, year, description}]. fee is None without a ZIP code we can place."""
    year = fee_year("equipment_fees", "year", date_of_service)
    clean_zip = (zip_code or "").strip()[:5]
    with get_db() as db:
        rows = [dict(row) for row in db.execute("SELECT * FROM equipment_fees WHERE code = ? AND year = ? ORDER BY modifier, modifier2", (code or "", year))]
        area = db.execute("SELECT area FROM equipment_zip_areas WHERE zip = ? AND year = ?", (clean_zip, year)).fetchone() if rows else None
    state = state_of_zip(clean_zip) if rows else None
    terms = {**TERMS, "RR": "rented by the day"} if code in DAILY_RENTALS else TERMS
    return [{"modifier": row["modifier"], "modifier2": row["modifier2"], "fee": _fee_at(row, state, area["area"] if area else None),
             "terms": terms.get(row["modifier"]), "state": STATE_NAMES.get(state or "", state), "year": year, "description": row["description"]}
            for row in rows]


def matching_fee(item: dict, zip_code: str | None) -> dict | None:
    """The one fee that fits how the bill says the item was supplied, or None."""
    code, printed = item.get("cpt_code") or "", modifiers_of(item)
    is_brace = code.startswith("L") and code < FIRST_IMPLANT  # listed with no new/used/rented modifier: always bought new
    if code in DAILY_RENTALS or len(printed & set(TERMS)) > 1 or (is_brace and printed & {"UE", "RR"}):
        return None
    fits = [row for row in equipment_fees(code, zip_code, item.get("date_of_service"))
            if row["fee"] and {row["modifier"], row["modifier2"]} - {""} <= printed and (row["terms"] or (is_brace and not row["modifier"]))]
    return max(fits, key=lambda row: bool(row["modifier2"])) if fits else None


def check_equipment(item: dict, zip_code: str | None, markup_threshold: float) -> dict | None:
    charged = float(item.get("charged_amount") or 0)
    found = matching_fee(item, zip_code) if charged else None
    if not found:
        return None
    printed = modifiers_of(item)
    try:
        count = max(1, int(float(item.get("quantity") or 1)))
    except (TypeError, ValueError):
        return None
    if "50" in printed or {"LT", "RT"} <= printed:  # one line for both sides
        count = max(count, 2)
    price = round(found["fee"] * count, 2)
    if charged <= price * markup_threshold or charged - price < config.PRICE_QUESTION_MIN_GAP:
        return None
    markup = round(charged / price, 1)
    how = f", {found['terms']}," if found["terms"] else ""
    return {
        "type": "equipment_price", "rule_id": "RULE_EQUIPMENT_VS_MEDICARE", "severity": "low", "line_item": item, "charged": charged,
        "medicare_rate": price, "units": count, "rate_year": found["year"], "markup_multiple": markup, "potential_savings": 0,
        "message": (f"You were charged ${charged:,.2f} for {item.get('description') or 'this item'}. Medicare's {found['year']} fee in "
                    f"{found['state']} for {count if count > 1 else 'one'}{how} is ${price:,.2f}. Hospitals and suppliers can charge more, and insurers "
                    "set their own prices, so this isn't proof of a mistake. It's worth asking how the price was set and exactly which item you got."),
        "evidence": {"source": "cms_dmepos_fee_schedule", "limitations": "Hospitals and suppliers don't have to charge Medicare's fee."},
    }
