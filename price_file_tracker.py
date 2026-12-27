"""How recent hospitals' own price files are: the date each file gives, by state and by hospital.

Says only what the files we hold show. Ages run to the day we last collected files (price_list.READ_THROUGH), not to today,
because a hospital may have posted a newer file since. How many cash and insurer prices a file has is left out on purpose:
price_list keeps only prices it can read without doubt, so its counts describe our reading and not the hospital's file."""

from __future__ import annotations

import csv
import io
import statistics
from collections import Counter, defaultdict
from datetime import date, timedelta
from functools import lru_cache

import config
import price_list
from db import get_db

PATH = "/research/hospital-price-file-tracker/"
TITLE = "Hospital Price File Tracker"
CSV_FILES = {"states": "hospital-price-files-by-state.csv", "hospitals": "hospital-price-files-by-hospital.csv"}
DAYS_PER_MONTH = 365.25 / 12


def _date_status(updated_on: str, read: date) -> str:
    """dated, later (takes effect after we read it), or unconfirmed: a date we won't state until we've looked again.

    Old dates are held back because, when we rechecked some, a few were our mistake or an address the hospital had stopped using."""
    try:
        found = date.fromisoformat(updated_on)
    except ValueError:
        return "unconfirmed"
    if found > read:
        return "later" if found <= read + timedelta(days=config.PRICE_FILE_MAX_DAYS_AHEAD) else "unconfirmed"
    return "dated" if found >= read - timedelta(days=price_list.STALE_DAYS) else "unconfirmed"


def _figures(files: list[dict]) -> dict:
    ages = [f["days"] for f in files if f["status"] == "dated"]
    return {
        "files": len(files),
        "pages": sum(len(f["hospitals"]) for f in files),
        "dated": len(ages),
        "later": sum(f["status"] == "later" for f in files),
        "unconfirmed": sum(f["status"] == "unconfirmed" for f in files),
        "median_days": statistics.median(ages) if ages else None,
        "months": round(statistics.median(ages) / DAYS_PER_MONTH) if ages else None,
        "recent": sum(d <= config.PRICE_FILE_RECENT_DAYS for d in ages) / len(ages) if ages else None,
    }


def _files() -> list[dict]:
    """One entry per price file, with every hospital page that uses it. A shared file is one file."""
    from hospital_seo import _display_city, _display_name
    with get_db() as db:
        rows = db.execute(
            "SELECT f.source_url, f.updated_on, h.facility_id, h.name, h.city, h.state, h.state_slug, h.city_slug, h.slug, "
            "(SELECT COUNT(*) FROM price_list p WHERE p.facility_id = f.facility_id) AS services "
            "FROM price_list_files f JOIN listed_hospitals h ON h.facility_id = f.facility_id ORDER BY h.facility_id").fetchall()
    read = date.fromisoformat(price_list.READ_THROUGH)
    files = {}
    for row in rows:
        file = files.get(row["source_url"])
        if not file:
            status = _date_status(row["updated_on"], read)
            days = (read - date.fromisoformat(row["updated_on"])).days if status == "dated" else None
            file = files[row["source_url"]] = {
                "source_url": row["source_url"], "state": row["state"], "status": status, "days": days, "services": row["services"],
                "updated_on": None if status == "unconfirmed" else row["updated_on"], "months": round(days / DAYS_PER_MONTH) if status == "dated" else None, "hospitals": []}
        file["hospitals"].append({"name": _display_name(row["name"], row["facility_id"]), "city": _display_city(row["city"]),
                                  "path": f"/hospitals/{row['state_slug']}/{row['city_slug']}/{row['slug']}/"})
    return list(files.values())


@lru_cache(maxsize=1)
def _tracker() -> dict:
    from hospital_seo import state_display_name
    files = _files()
    national = _figures(files)
    if not national["dated"]:
        return {}
    by_state = defaultdict(list)
    for file in files:
        by_state[file["state"]].append(file)
    states = []
    for code, found in by_state.items():
        figures = _figures(found)
        if figures["dated"] >= config.PRICE_FILE_TRACKER_MIN_FILES_PER_STATE:
            name = state_display_name(code)
            states.append({"code": code, "name": name, "slug": name.lower().replace(" ", "-").replace(".", ""), **figures,
                           "file_list": sorted(found, key=lambda f: (f["hospitals"][0]["city"], f["hospitals"][0]["name"]))})
    dates = Counter(f["updated_on"] for f in files if f["status"] == "dated")
    months = Counter(day[:7] for day in dates.elements())
    common_day, common_files = dates.most_common(1)[0]
    return {"national": national, "files": files, "states": sorted(states, key=lambda s: (s["median_days"], -s["recent"], s["name"])),
            "months": [{"month": m, "files": months[m], "share": months[m] / max(months.values())} for m in sorted(months)],
            "common_day": common_day, "common_share": common_files / national["dated"], "read_through": price_list.READ_THROUGH}


def tracker() -> dict:
    """Empty until the price lists are loaded, and then looked for again rather than remembered as empty."""
    found = _tracker()
    if not found:
        _tracker.cache_clear()
    return found


def forget() -> None:
    """New price lists are in, so work the figures out again."""
    _tracker.cache_clear()


def state_tracker(slug: str) -> dict | None:
    return next((s for s in tracker().get("states", []) if s["slug"] == slug), None)


def sitemap_paths() -> list[str]:
    return [f"{PATH}{s['slug']}/" for s in tracker().get("states", [])]


def csv_text(table: str) -> str:
    out = io.StringIO()
    writer = csv.writer(out)
    found = tracker()
    if table == "states":
        writer.writerow(["code", "name", "files", "files_with_usable_date", "median_age_days_when_collected", "share_dated_in_last_six_months",
                         "files_dated_ahead", "files_with_unconfirmed_date", "collected_through"])
        for s in found.get("states", []):
            writer.writerow([s["code"], s["name"], s["files"], s["dated"], s["median_days"], round(s["recent"], 4), s["later"], s["unconfirmed"], found["read_through"]])
        return out.getvalue()
    writer.writerow(["hospital", "city", "state", "file_date", "date_status", "age_days_when_collected", "services_listed_on_billkarma",
                     "pages_sharing_this_file", "billkarma_page", "source_file", "collected_through"])
    status = {"dated": "dated", "later": "dated ahead", "unconfirmed": "not confirmed"}
    for f in found.get("files", []):
        for h in f["hospitals"]:
            writer.writerow([h["name"], h["city"], f["state"], f["updated_on"] or "", status[f["status"]], "" if f["days"] is None else f["days"], f["services"],
                             len(f["hospitals"]), config.APP_URL.rstrip("/") + h["path"], f["source_url"], found["read_through"]])
    return out.getvalue()
