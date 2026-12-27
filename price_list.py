"""Hospitals' full price lists: about 460 procedures, with cash prices and what insurers pay.

Kept apart from hospital_prices, which holds the 68 procedures grades are worked out from. Adding a hospital's lab tests
there would change its grade without its prices changing.

Built offline from hospitals' own standard-charges files. Where departments charge a little differently, gross is the
lowest list price and gross_high the highest."""

from __future__ import annotations

import logging
import statistics
from collections import defaultdict
from datetime import date, timedelta

import config
from db import get_db
from procedure_names import GROUP_OF, GROUPS, NAMES

log = logging.getLogger(__name__)

SOURCE = "hospital_price_lists_2026_12p"
READ_THROUGH = "2026-12-26"  # the last day any shipped file was read. Move it with SOURCE: the tracker measures file ages from it
MIN_HOSPITALS = 5  # a typical price needs at least this many hospitals
STALE_DAYS = 366  # hospitals must update their price file at least once a year
# On no 2026 Medicare list (doctors, hospitals or labs), though hospitals still post prices for them
RETIRED_CODES = frozenset({"77385", "77386", "55700", "37226", "49585", "35476", "00740", "00810"})


def _typical(prices: list[tuple[float, float | None]]) -> tuple:
    """(hospitals, low, typical, high, cash): the middle half of list prices, and the middle cash price."""
    gross = sorted(p[0] for p in prices)
    low, middle, high = statistics.quantiles(gross, n=4, method="inclusive")
    cash = [p[1] for p in prices if p[1]]
    typical_cash = round(statistics.median(cash), 2) if len(cash) >= MIN_HOSPITALS else None
    if typical_cash and typical_cash > middle:
        typical_cash = None  # different hospitals post each, so a "cash price" above the list price says nothing about either
    return len(gross), round(low, 2), round(middle, 2), round(high, 2), typical_cash


def load_price_lists_once() -> int | None:
    """Replace every price list with the shipped file. All or nothing, so a failure leaves the last good lists up."""
    from hospital_seo import log_refresh
    from published_data import _done, _read, _rows
    if _done(SOURCE):
        return None
    number = lambda text: float(text) if text else None
    with get_db() as db:
        ids = {f"{r['state_slug']}/{r['city_slug']}/{r['slug']}": r["facility_id"]
               for r in db.execute("SELECT facility_id, state_slug, city_slug, slug FROM hospitals")}
        for table in ("price_list", "price_list_files", "price_typical"):
            db.execute(f"DELETE FROM {table}")
        db.executemany("INSERT INTO price_list_files VALUES (?, ?, ?)",
                       [(ids[r["hospital"]], r["source_url"], r["updated_on"]) for r in _read("price_list_files.csv.gz") if r["hospital"] in ids])
        db.executemany("INSERT INTO price_list VALUES (?, ?, ?, ?, ?, ?, ?)", (
            (ids[r["hospital"]], r["cpt_code"], float(r["gross"]), *(number(r[k]) for k in ("gross_high", "cash", "insurer_low", "insurer_high")))
            for r in _rows("price_lists.csv.gz") if r["hospital"] in ids and r["cpt_code"] in NAMES))
        for code in NAMES:
            by_scope = defaultdict(list)
            for r in db.execute("SELECT h.state, p.gross, p.cash FROM price_list p JOIN listed_hospitals h ON h.facility_id = p.facility_id WHERE p.cpt_code = ?", (code,)):
                by_scope["US"].append((r["gross"], r["cash"]))
                by_scope[r["state"]].append((r["gross"], r["cash"]))
            db.executemany("INSERT INTO price_typical VALUES (?, ?, ?, ?, ?, ?, ?)",
                           [(scope, code, *_typical(prices)) for scope, prices in by_scope.items() if len(prices) >= MIN_HOSPITALS])
        prices, hospitals = db.execute("SELECT COUNT(*), COUNT(DISTINCT facility_id) FROM price_list").fetchone()
    import cash_price_report
    cash_price_report.forget()
    import city_prices
    city_prices.forget()
    import price_file_tracker
    price_file_tracker.forget()
    log_refresh(SOURCE, prices, "success", f"hospitals={hospitals}")
    log.warning("Hospital price lists loaded: %s prices at %s hospitals", prices, hospitals)
    return prices


def _compare(gross: float, typical: float | None) -> dict | None:
    """How a price sits next to the typical one, in words."""
    if not typical:
        return None
    ratio = gross / typical
    if ratio >= 1.15:
        return {"kind": "above", "text": f"{ratio:.1f}× typical" if ratio >= 2 else f"{(ratio - 1) * 100:.0f}% above typical"}
    if ratio <= 0.85:
        return {"kind": "below", "text": f"{(1 - ratio) * 100:.0f}% below typical"}
    return {"kind": "near", "text": "About typical"}


def for_hospital(facility_id: str) -> dict | None:
    """One hospital's whole list, grouped the way a bill reads, or None when we don't have it."""
    with get_db() as db:
        file = db.execute("SELECT source_url, updated_on FROM price_list_files WHERE facility_id = ?", (facility_id,)).fetchone()
        rows = db.execute(
            "SELECT p.*, t.typical, t.hospitals FROM price_list p "
            "LEFT JOIN price_typical t ON t.scope = 'US' AND t.cpt_code = p.cpt_code WHERE p.facility_id = ?", (facility_id,)).fetchall()
    if not file or not rows:
        return None
    grouped = defaultdict(list)
    for row in rows:
        grouped[GROUP_OF[row["cpt_code"]]].append({**dict(row), "name": NAMES[row["cpt_code"]], "compare": _compare(row["gross"], row["typical"])})
    order = {code: i for i, code in enumerate(NAMES)}
    compared = [r["compare"]["kind"] for group in grouped.values() for r in group if r["compare"]]
    return {
        "groups": [{"name": g, "rows": sorted(grouped[g], key=lambda r: order[r["cpt_code"]])} for g in GROUPS if g in grouped],
        "count": len(rows),
        "above": compared.count("above"),
        "below": compared.count("below"),
        "has_insurers": any(r["insurer_low"] for r in rows),
        "source_url": file["source_url"],
        "updated_on": file["updated_on"],
        "starts_later": file["updated_on"] > date.today().isoformat(),
        "stale": file["updated_on"] < (date.today() - timedelta(days=STALE_DAYS)).isoformat(),
    }


def directory() -> list[dict]:
    """Every procedure with a typical price, grouped."""
    with get_db() as db:
        typical = {r["cpt_code"]: dict(r) for r in db.execute("SELECT * FROM price_typical WHERE scope = 'US'")}
    groups = []
    for group in GROUPS:
        rows = [{**typical[c], "name": NAMES[c]} for c in NAMES if GROUP_OF[c] == group and c in typical]
        if rows:
            groups.append({"name": group, "rows": rows})
    return groups


def typical_prices(names: dict[str, str]) -> list[dict]:
    """Typical US list prices for these {code: name} services, in order, leaving out any we don't have."""
    with get_db() as db:
        found = {r["cpt_code"]: r["typical"] for r in db.execute("SELECT cpt_code, typical FROM price_typical WHERE scope = 'US'")}
    return [{"code": c, "name": name, "typical": found[c]} for c, name in names.items() if c in found]


def hospital_count() -> int:
    with get_db() as db:
        return db.execute("SELECT COUNT(*) FROM price_list_files").fetchone()[0]


def sitemap_paths() -> list[str]:
    paths = [f"/prices/{row['cpt_code']}/" for group in directory() for row in group["rows"]]
    return ["/prices/", *paths] if paths else []


def for_procedure(cpt_code: str) -> dict | None:
    """What one procedure costs: across the country, by state, and at the lowest-priced hospital in each state."""
    if cpt_code not in NAMES:
        return None
    from hospital_seo import _display_city, _display_name, state_display_name
    with get_db() as db:
        us = db.execute("SELECT * FROM price_typical WHERE scope = 'US' AND cpt_code = ?", (cpt_code,)).fetchone()
        if not us:
            return None
        states = [dict(r) for r in db.execute(
            "SELECT t.*, (SELECT h.state_slug FROM hospitals h WHERE h.state = t.scope LIMIT 1) AS state_slug FROM price_typical t "
            "WHERE t.cpt_code = ? AND t.scope != 'US' ORDER BY t.typical", (cpt_code,))]
        with_page = {r["cpt_code"] for r in db.execute("SELECT cpt_code FROM price_typical WHERE scope = 'US'")}
        insurers = db.execute("SELECT insurer_low AS low, insurer_high AS high FROM price_list WHERE cpt_code = ? AND insurer_low IS NOT NULL",
                              (cpt_code,)).fetchall()
        hospitals = [dict(r) for r in db.execute(
            "SELECT h.name, h.facility_id, h.city, h.state, h.state_slug, h.city_slug, h.slug, p.gross, p.gross_high, p.cash, p.insurer_low, p.insurer_high "
            "FROM price_list p JOIN listed_hospitals h ON h.facility_id = p.facility_id WHERE p.cpt_code = ? ORDER BY p.gross LIMIT ?",
            (cpt_code, config.PRICE_LIST_LOWEST_SHOWN))]
    for row in hospitals:
        row["name"], row["city"] = _display_name(row["name"], row["facility_id"]), _display_city(row["city"])
    for row in states:
        row["name"] = state_display_name(row["scope"])
    return {
        "code": cpt_code,
        "name": NAMES[cpt_code],
        "group": GROUP_OF[cpt_code],
        "retired": cpt_code in RETIRED_CODES,
        "hourly": cpt_code == "G0378",
        "us": dict(us),
        "insurer_low": statistics.median(r["low"] for r in insurers) if len(insurers) >= MIN_HOSPITALS else None,
        "insurer_high": statistics.median(r["high"] for r in insurers) if len(insurers) >= MIN_HOSPITALS else None,
        "states": states,
        "lowest": hospitals,
        "related": [{"code": c, "name": NAMES[c]} for c in NAMES if GROUP_OF[c] == GROUP_OF[cpt_code] and c != cpt_code and c in with_page][:12],
    }


def without_prices(hospital: dict) -> dict:
    """For a hospital we have no prices from: why, what its state's hospitals typically charge, and the nearest ones with a price list."""
    from hospital_seo import _display_city, _display_name, state_display_name
    from procedure_pages import _haversine_miles
    exempt = (hospital.get("ownership") or "") in config.PRICE_POSTING_EXEMPT_OWNERS
    psychiatric = "psychiatric" in (hospital.get("hospital_type") or "").lower()
    found = {"exempt": exempt, "psychiatric": psychiatric, "scope": None, "typical": [], "near": []}
    if exempt or psychiatric:
        return found  # other hospitals' scan and ER prices say nothing about a VA copay or a psychiatric stay
    lat, lon = hospital.get("lat"), hospital.get("lon")
    with get_db() as db:
        state = (hospital.get("state_slug") or "").upper()  # "state" is the full name here
        for scope, name in ((state, state_display_name(state)), ("US", "US")):
            prices = {r["cpt_code"]: r for r in db.execute("SELECT * FROM price_typical WHERE scope = ?", (scope,))}
            rows = [{"code": c, "name": label, **{k: prices[c][k] for k in ("low", "typical", "high", "cash")}}
                    for c, label in config.HOMEPAGE_PRICES.items() if c in prices]
            if len(rows) * 2 > len(config.HOMEPAGE_PRICES):  # most of them, or the country's prices say more
                found["scope"], found["typical"] = name, rows
                break
        near = db.execute(
            "SELECT h.name, h.facility_id, h.city, h.state_slug, h.city_slug, h.slug, h.lat, h.lon, COUNT(p.cpt_code) AS services "
            "FROM listed_hospitals h JOIN price_list p ON p.facility_id = h.facility_id "
            "WHERE h.lat BETWEEN ? AND ? AND h.lon IS NOT NULL GROUP BY h.facility_id", (lat - 1, lat + 1)).fetchall() if lat is not None and lon is not None else []
    for row in near:
        miles = _haversine_miles(lat, lon, row["lat"], row["lon"])
        if miles <= config.PRICE_LIST_RADIUS_MILES:
            found["near"].append({**dict(row), "miles": round(miles, 1), "name": _display_name(row["name"], row["facility_id"]), "city": _display_city(row["city"])})
    found["near"] = sorted(found["near"], key=lambda r: r["miles"])[:config.PRICE_LIST_NEARBY_HOSPITALS]
    return found


def near_zip(cpt_code: str, zip_code: str) -> list[dict] | None:
    """Hospitals within reach of a ZIP code, cheapest first. None when we don't know the ZIP."""
    from hospital_seo import _display_city, _display_name
    from procedure_pages import _haversine_miles, get_zip_latlon
    here = get_zip_latlon(zip_code)
    if not here:
        return None
    with get_db() as db:
        rows = db.execute(
            "SELECT h.name, h.facility_id, h.city, h.state, h.state_slug, h.city_slug, h.slug, h.lat, h.lon, "
            "p.gross, p.gross_high, p.cash, p.insurer_low, p.insurer_high "
            "FROM price_list p JOIN listed_hospitals h ON h.facility_id = p.facility_id "
            "WHERE p.cpt_code = ? AND h.lat BETWEEN ? AND ?", (cpt_code, here[0] - 1.5, here[0] + 1.5)).fetchall()
    near = []
    for row in rows:
        if row["lon"] is None:
            continue
        miles = _haversine_miles(*here, row["lat"], row["lon"])
        if miles <= config.PRICE_LIST_RADIUS_MILES:
            near.append({**dict(row), "miles": round(miles, 1), "name": _display_name(row["name"], row["facility_id"]), "city": _display_city(row["city"])})
    return sorted(near, key=lambda r: r["gross"])[:config.PRICE_LIST_NEAR_SHOWN]
