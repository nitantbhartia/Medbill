"""The 2026 Insurer Denial Report: HealthCare.gov insurers and states ranked by in-network claim denial rate.

Every figure comes from the same CMS Transparency in Coverage rows the insurer pages use (insurer_stats, insurer_denial_pages),
pinned to config.INSURER_REPORT_YEAR so the numbers people cite don't change when a newer year is loaded.
"""

from __future__ import annotations

import csv
import io
from functools import lru_cache

import config
import insurer_denial_pages
import insurer_stats
from debt_limits import STATE_NAMES

PATH = "/research/2026-insurer-denial-report/"
TITLE = "The 2026 Insurer Denial Report"
CSV_FILES = {"insurers": "insurer-denial-rates-2025.csv", "states": "state-denial-rates-2025.csv"}
SHARE_IMAGES = {"summary": "/og/2026-insurer-denial-report.svg", "insurers": "/og/2026-insurer-denial-report-insurers.svg"}


def _shown(rate: float) -> float:
    """A rate as the page prints it (percent, one decimal). Rankings and ties use this, so a reader sees what we ranked."""
    return round(rate * 100, 1)


def _summary(name: str, state_rows: list[dict], prior_rows: list[dict] | None) -> dict:
    """Totals for an insurer or a state. prior_rows are the same insurer's or state's rows for the prior year, if any."""
    claims = sum(row["claims"] for row in state_rows)
    denied = sum(row["denied"] for row in state_rows)
    filed = sum(row["appeals_filed"] or 0 for row in state_rows)
    paired = [row for row in state_rows if row["appeals_filed"] is not None and row["appeals_overturned"] is not None]
    paired_filed = sum(row["appeals_filed"] for row in paired)
    rate = denied / claims
    prior_rate = sum(row["denied"] for row in prior_rows) / sum(row["claims"] for row in prior_rows) if prior_rows else None
    return {
        "name": name,
        "states": sorted({row["state"] for row in state_rows}),
        "claims": claims,
        "denied": denied,
        "denial_rate": rate,
        "appeals_filed": filed,
        "appeals_per_1000": filed / denied * 1000 if denied else None,
        "overturn_rate": (sum(row["appeals_overturned"] for row in paired) / paired_filed
                          if paired_filed >= config.INSURER_REPORT_MIN_APPEALS else None),
        "prior_rate": prior_rate,
        "change": round(_shown(rate) - _shown(prior_rate), 1) if prior_rate is not None else None,
        "same_states": not prior_rows or {row["state"] for row in prior_rows} == {row["state"] for row in state_rows},
        "ranked": claims >= config.INSURER_REPORT_MIN_CLAIMS,
        "rank": None,
    }


def _rank(items: list[dict]) -> list[dict]:
    """Highest denial rate first. Equal printed rates share a rank (1, 2, 2, 4); unranked rows follow, also by rate."""
    ordered = sorted(items, key=lambda item: (not item["ranked"], -_shown(item["denial_rate"]), item["name"]))
    previous = None
    for position, item in enumerate(ordered, 1):
        if not item["ranked"]:
            break
        if _shown(item["denial_rate"]) != previous:
            rank, previous = position, _shown(item["denial_rate"])
        item["rank"] = rank
    return ordered


@lru_cache(maxsize=1)
def insurers() -> list[dict]:
    current = insurer_denial_pages.brands(config.INSURER_REPORT_YEAR)
    prior = insurer_denial_pages.brands(config.INSURER_REPORT_PRIOR_YEAR)
    live = {page["slug"] for page in insurer_denial_pages.all_pages()}
    rows = []
    for slug, brand in current.items():
        item = _summary(brand["insurer"], brand["states"], prior[slug]["states"] if slug in prior else None)
        rows.append({**item, "slug": slug, "page_url": f"/insurance-denials/{slug}/" if slug in live else None})
    return _rank(rows)


def _by_state(brands: dict[str, dict]) -> dict[str, list[dict]]:
    grouped: dict[str, list[dict]] = {}
    for brand in brands.values():
        for row in brand["states"]:
            grouped.setdefault(row["state"], []).append(row)
    return grouped


@lru_cache(maxsize=1)
def states() -> list[dict]:
    """Each state's insurers pooled, using the same rows as the insurer table, so the two tables add up to the same totals."""
    current = _by_state(insurer_denial_pages.brands(config.INSURER_REPORT_YEAR))
    prior = _by_state(insurer_denial_pages.brands(config.INSURER_REPORT_PRIOR_YEAR))
    rows = []
    for state, state_rows in current.items():
        item = _summary(STATE_NAMES.get(state, state), state_rows, prior.get(state))
        rows.append({**item, "code": state, "insurers": len(state_rows)})
    return _rank(rows)


def _ends(items: list[dict]) -> tuple[list[dict], list[dict]]:
    ranked = [item for item in items if item["rank"]]
    if not ranked:
        return [], []
    last = ranked[-1]["rank"]
    return [item for item in ranked if item["rank"] == 1], [item for item in ranked if item["rank"] == last]


def _withheld(year: int) -> list[dict]:
    """Rows with enough claims whose rate the data file withheld as a likely reporting error. They stay in the national total."""
    number = insurer_stats._number
    found = []
    for row in insurer_stats.rows_for_year(year):
        claims, denied = number(row.get("in_network_claims")), number(row.get("in_network_denied"))
        if claims and claims >= insurer_stats.MIN_CLAIMS and denied is not None and not row.get("in_network_denial_rate"):
            found.append({"name": row.get("marketplace_brand") or row.get("issuer_name"), "state": STATE_NAMES.get(row["state"], row["state"]),
                          "implied_rate": denied / claims})
    return found


@lru_cache(maxsize=1)
def findings() -> dict | None:
    national = insurer_stats.national_for(config.INSURER_REPORT_YEAR)
    if not national:
        return None
    prior = insurer_stats.national_for(config.INSURER_REPORT_PRIOR_YEAR)
    insurer_rows, state_rows = insurers(), states()
    highest, lowest = _ends(insurer_rows)
    highest_states, lowest_states = _ends(state_rows)
    compared = [item for item in insurer_rows if item["rank"] and item["change"] is not None]
    return {
        "year": config.INSURER_REPORT_YEAR,
        "prior_year": config.INSURER_REPORT_PRIOR_YEAR,
        "national": national,
        "prior": prior,
        "change": round(_shown(national["denial_rate"]) - _shown(prior["denial_rate"]), 1) if prior else None,
        "highest": highest,
        "lowest": lowest,
        "highest_states": highest_states,
        "lowest_states": lowest_states,
        "ranked_insurers": sum(1 for item in insurer_rows if item["rank"]),
        "ranked_states": sum(1 for item in state_rows if item["rank"]),
        "insurers_listed": len(insurer_rows),
        "states_listed": len(state_rows),
        "compared": len(compared),
        "fell": sum(1 for item in compared if item["change"] < 0),
        "rose": sum(1 for item in compared if item["change"] > 0),
        "min_claims": config.INSURER_REPORT_MIN_CLAIMS,
        "min_row_claims": insurer_stats.MIN_CLAIMS,
        "withheld": _withheld(config.INSURER_REPORT_YEAR),
        "source": insurer_stats.SOURCE,
        "source_url": insurer_stats.SOURCE_URL,
    }


def _percent(value: float | None) -> str:
    return "" if value is None else f"{value * 100:.1f}"


def _figures(item: dict) -> list:
    return [item["claims"], item["denied"], _percent(item["denial_rate"]), _percent(item["prior_rate"]),
            "" if item["change"] is None else f"{item['change']:+.1f}",
            "" if item["change"] is None else ("yes" if item["same_states"] else "no"), item["appeals_filed"],
            "" if item["appeals_per_1000"] is None else f"{item['appeals_per_1000']:.1f}", _percent(item["overturn_rate"])]


def csv_text(table: str) -> str:
    """The insurer or state table as CSV, one line per table row, in the page's default order."""
    year, prior = config.INSURER_REPORT_YEAR, config.INSURER_REPORT_PRIOR_YEAR
    base = config.APP_URL.rstrip("/")
    figures = [f"in_network_claims_{year}", f"in_network_denied_{year}", f"denial_rate_pct_{year}", f"denial_rate_pct_{prior}",
               "change_pct_points", "same_states_both_years", "internal_appeals_filed", "appeals_per_1000_denials", "appeals_overturned_pct"]
    out = io.StringIO()
    writer = csv.writer(out)
    if table == "insurers":
        writer.writerow(["rank", "insurer", "states", *figures, "insurer_page"])
        for item in insurers():
            page = f"{base}{item['page_url']}" if item["page_url"] else ""
            writer.writerow([item["rank"] or "", item["name"], " ".join(item["states"]), *_figures(item), page])
    else:
        writer.writerow(["rank", "state", "state_name", "insurers", *figures])
        for item in states():
            writer.writerow([item["rank"] or "", item["code"], item["name"], item["insurers"], *_figures(item)])
    return out.getvalue()
