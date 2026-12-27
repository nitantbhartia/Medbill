"""The 2026 Hospital Cash Price Report: how often a hospital's posted cash price is lower than what insurers agreed to pay there.

Every figure comes from hospitals' own price files (price_list), counted once per hospital and service. Worked out once and
kept, because it reads every price we hold."""

from __future__ import annotations

import csv
import io
import statistics
from collections import defaultdict
from functools import lru_cache

import config
from db import get_db
from procedure_names import GROUP_OF, NAMES

PATH = "/research/2026-cash-price-report/"
TITLE = "The 2026 Hospital Cash Price Report"
CSV_FILES = {"services": "hospital-cash-prices-by-service-2026.csv", "states": "hospital-cash-prices-by-state-2026.csv"}
SHARE_IMAGE = "/og/2026-cash-price-report.svg"


def _share(rows: list, column: str) -> float:
    """How many of these cash prices are under the insurers' highest or lowest rate."""
    return sum(1 for r in rows if r["cash"] < r[column]) / len(rows)


def _row(rows: list) -> dict:
    return {
        "hospitals": len({r["facility_id"] for r in rows}),
        "below_highest": _share(rows, "insurer_high"),
        "below_lowest": _share(rows, "insurer_low"),
        "discount": statistics.median(1 - r["cash"] / r["gross"] for r in rows),
    }


@lru_cache(maxsize=1)
def _report() -> dict:
    from hospital_seo import state_display_name
    with get_db() as db:
        rows = db.execute(
            "SELECT h.state, p.* FROM price_list p JOIN listed_hospitals h ON h.facility_id = p.facility_id "
            # A hospital group can post one file for many sites. It's one set of prices, so it counts once.
            "JOIN (SELECT MIN(f.facility_id) AS facility_id FROM price_list_files f JOIN listed_hospitals USING (facility_id) GROUP BY f.source_url) one "
            "ON one.facility_id = p.facility_id WHERE p.cash > 0 AND p.insurer_low > 0 AND p.insurer_high > 0 AND p.gross > 0 AND p.cash <= p.gross").fetchall()
        newest = db.execute("SELECT MAX(updated_on) FROM price_list_files WHERE updated_on <= date('now')").fetchone()[0]
    by_code, by_state = defaultdict(list), defaultdict(list)
    for row in rows:
        by_code[row["cpt_code"]].append(row)
        by_state[row["state"]].append(row)
    services = [{"code": code, "name": NAMES[code], "group": GROUP_OF[code], **_row(by_code[code]),
                 **{key: statistics.median(r[key] for r in by_code[code]) for key in ("gross", "cash", "insurer_low", "insurer_high")}}
                for code in NAMES if len(by_code[code]) >= config.CASH_REPORT_MIN_HOSPITALS_PER_SERVICE]
    states = [{"code": state, "name": state_display_name(state), "slug": state_display_name(state).lower().replace(" ", "-").replace(".", ""), **_row(found)}
              for state, found in by_state.items()]
    states = sorted((s for s in states if s["hospitals"] >= config.CASH_REPORT_MIN_HOSPITALS_PER_STATE), key=lambda s: (-s["below_highest"], s["name"]))
    if not services or not states:
        return {}
    usual = {s["code"]: s["cash"] for s in services}
    for state in states:
        local = defaultdict(list)
        for row in by_state[state["code"]]:
            local[row["cpt_code"]].append(row)
        state["services"] = [
            {"code": code, "name": NAMES[code], "us_cash": usual[code], **_row(local[code]),
             **{key: statistics.median(r[key] for r in local[code]) for key in ("gross", "cash", "insurer_high")}}
            for code in config.CASH_REPORT_STATE_SERVICES if code in usual and len(local[code]) >= config.CASH_REPORT_MIN_HOSPITALS_PER_STATE_SERVICE]
    return {"national": {**_row(rows), "comparisons": len(rows)}, "services": services, "states": states, "newest": newest}


def report() -> dict:
    """Empty until the price lists are loaded, and then looked for again rather than remembered as empty."""
    found = _report()
    if not found:
        _report.cache_clear()
    return found


def forget() -> None:
    """New price lists are in, so work the figures out again."""
    _report.cache_clear()


def state_report(slug: str) -> dict | None:
    """One state's figures, or None when too few of its hospitals post comparable prices."""
    return next((s for s in report().get("states", []) if s["slug"] == slug and s["services"]), None)


def sitemap_paths() -> list[str]:
    return [f"{PATH}{s['slug']}/" for s in report().get("states", []) if s["services"]]


def csv_text(table: str) -> str:
    columns = (["code", "name", "hospitals", "gross", "cash", "insurer_low", "insurer_high"] if table == "services" else ["code", "name", "hospitals"])
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow([*({"gross": "typical_list_price", "cash": "typical_cash_price", "insurer_low": "typical_lowest_insurer_rate",
                        "insurer_high": "typical_highest_insurer_rate"}.get(c, c) for c in columns),
                     "share_cash_below_highest_insurer_rate", "share_cash_below_every_insurer_rate", "typical_cash_discount_off_list"])
    for row in report().get(table, []):
        writer.writerow([*(row[c] for c in columns), *(round(row[k], 4) for k in ("below_highest", "below_lowest", "discount"))])
    return out.getvalue()
