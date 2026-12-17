"""Sets aside list prices that can't be the hospital's whole price for a surgery.

Some hospitals post their surgeons' fee under the procedure's code: $4,332 for a knee replacement that Medicare pays hospitals
about $13,000 for. Next to Medicare's hospital payment, that makes an expensive hospital look like a bargain. The posted price
moves to the set_aside columns, so nothing is lost and a later, better rate or file brings it back."""

from __future__ import annotations

from collections import defaultdict

import config
from db import get_db


def _is_surgery(code: str) -> bool:
    return code.isdigit() and len(code) == 5 and config.SURGERY_CODES[0] <= int(code) <= config.SURGERY_CODES[1]


def _ids_to_set_aside(rows: list[dict]) -> set[int]:
    """Which of one hospital's surgery prices are too low to be whole prices."""
    times_medicare = {r["id"]: r["gross"] / r["rate"] for r in rows}
    low = {i for i, times in times_medicare.items() if times < config.WHOLE_PRICE_MIN_MULTIPLE}
    if len(low) >= 2 and len(low) * 2 >= len(rows):  # the list itself is doctors' fees, so the ones near Medicare are too
        return {i for i, times in times_medicare.items() if times < config.FEE_LIST_MIN_MULTIPLE}
    return low


def screen_prices(only_facility_ids: set[str] | None = None) -> int:
    """Set aside, or bring back, surgery prices. Safe to repeat. Returns how many are set aside."""
    with get_db() as db:
        rows = [dict(r) for r in db.execute(
            "SELECT id, facility_id, cpt_code, data_year, medicare_rate AS rate, set_aside_gross IS NOT NULL AS was_aside, "
            "COALESCE(gross_charge, set_aside_gross) AS gross FROM hospital_prices "
            "WHERE medicare_rate > 0 AND COALESCE(gross_charge, set_aside_gross) > 0").fetchall()]
        lists = defaultdict(list)
        for row in rows:
            if _is_surgery(row["cpt_code"]) and (only_facility_ids is None or row["facility_id"] in only_facility_ids):
                lists[row["facility_id"], row["data_year"]].append(row)
        total = 0
        for price_list in lists.values():
            aside = _ids_to_set_aside(price_list)
            total += len(aside)
            for row in price_list:
                if row["id"] in aside and not row["was_aside"]:
                    db.execute("UPDATE hospital_prices SET set_aside_gross = gross_charge, set_aside_cash = cash_price, "
                               "gross_charge = NULL, cash_price = NULL, markup_vs_medicare = NULL WHERE id = ?", (row["id"],))
                    # Search and procedure pages read this copy first.
                    db.execute("UPDATE procedure_prices SET gross_charge = NULL, cash_price = NULL, markup_vs_medicare = NULL "
                               "WHERE facility_id = ? AND cpt_code = ? AND data_year = ? AND gross_charge = ?",
                               (row["facility_id"], row["cpt_code"], row["data_year"], row["gross"]))
                    # The older copy of this table fills gaps in hospital_prices at startup, so it must not keep the price either.
                    db.execute("UPDATE hospital_procedure_prices SET gross_charge = NULL, cash_price = NULL "
                               "WHERE facility_id = ? AND cpt_code = ? AND gross_charge = ?", (row["facility_id"], row["cpt_code"], row["gross"]))
                elif row["id"] not in aside and row["was_aside"]:
                    db.execute("UPDATE hospital_prices SET gross_charge = set_aside_gross, cash_price = set_aside_cash, "
                               "set_aside_gross = NULL, set_aside_cash = NULL, markup_vs_medicare = ? WHERE id = ?",
                               (row["gross"] / row["rate"], row["id"]))
                    db.execute("UPDATE procedure_prices SET gross_charge = ?, cash_price = (SELECT cash_price FROM hospital_prices WHERE id = ?), "
                               "markup_vs_medicare = ? WHERE facility_id = ? AND cpt_code = ? AND data_year = ? AND gross_charge IS NULL",
                               (row["gross"], row["id"], row["gross"] / row["rate"], row["facility_id"], row["cpt_code"], row["data_year"]))
    return total


def is_set_aside(facility_id: str, cpt_code: str) -> bool:
    with get_db() as db:
        return db.execute("SELECT 1 FROM hospital_prices WHERE facility_id = ? AND cpt_code = ? AND set_aside_gross IS NOT NULL",
                          (facility_id, cpt_code)).fetchone() is not None


def too_few_left_to_grade() -> set[str]:
    """Hospitals with more prices set aside than left. What's left is mostly scans, which carry far higher markups than
    surgery, so grading on it would be unfair to them."""
    with get_db() as db:
        return {r["facility_id"] for r in db.execute(
            "SELECT facility_id FROM hospital_prices GROUP BY facility_id HAVING SUM(set_aside_gross IS NOT NULL) > "
            "SUM(gross_charge IS NOT NULL AND markup_vs_medicare IS NOT NULL)")}
