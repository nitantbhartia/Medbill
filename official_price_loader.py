"""Loads CMS's price lists for drugs, medical equipment and surgery centers (validators/official_prices.py uses them).

Each file loads once: data_refresh_log keeps its name, so a corrected file only needs its new name here. A file that fails
leaves what was loaded before alone, and with nothing loaded those charges simply aren't compared."""

from __future__ import annotations

import csv
import io
import json
import logging
import re
import tempfile
import zipfile
from datetime import datetime
from pathlib import Path
from urllib.request import urlretrieve

from db import get_db

log = logging.getLogger(__name__)

CMS_ZIP = "https://www.cms.gov/files/zip/"

# Medicare Part B drug payment limits. CMS posts one list a quarter, and corrects older ones.
DRUG_FILES = {  # first day in effect: file
    "2026-01-01": "january-2026-medicare-part-b-payment-limit-files.zip",
    "2026-04-01": "april-2026-medicare-part-b-payment-limit-files-final-file.zip",
    "2026-07-01": "july-2026-medicare-part-b-payment-limit-files.zip",
    "2026-10-01": "october-2026-medicare-part-b-payment-limit-files-final.zip",
    "2027-01-01": "january-2027-medicare-part-b-payment-limit-files-12-22-2026-final-file.zip",
}
# One list a year for these two. The four 2026 releases of each gave no code a different price, only new codes, so the
# last one covers the year. Check that again before 2027's later releases replace January's.
EQUIPMENT_FILES = {2026: "dme26-d.zip", 2027: "dme27.zip"}
SURGERY_CENTER_FILES = {
    2026: "october-2026-asc-approved-hcpcs-code-payment-rates.zip",
    2027: "2027-fr-addendum-aa-bb-dd1-dd2-ee-ff-updated-11-10-2026.zip",
}

# Each real file holds more; fewer means CMS changed the layout.
MIN_DRUGS, MIN_EQUIPMENT, MIN_AREA_FEES, MIN_AREA_ZIPS, MIN_SURGERIES = 700, 3000, 500, 25_000, 3000

_HCPCS = re.compile(r"[A-Z]\d{4}")  # CMS's own codes. The five-digit ones and their wording belong to the AMA
_SURGERY = re.compile(r"\d{4}[0-9T]|[A-Z]\d{4}")


def _amount(text: str) -> float:
    try:
        return float(text.replace(",", "").replace("$", "").strip() or 0)
    except ValueError:  # "N/A": the local contractor sets it
        return 0.0


def _rows(archive: zipfile.ZipFile, name_pattern: str) -> list[list[str]]:
    """The rows of the one CSV in the ZIP whose file name matches."""
    found = [m for m in archive.namelist() if re.search(name_pattern, Path(m).name, re.I)]
    if len(found) != 1:
        raise FileNotFoundError(f"Expected one CSV like {name_pattern}, found {found}")
    raw = archive.read(found[0])
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:  # CMS saves some lists in Windows' older encoding
        text = raw.decode("cp1252", errors="replace")
    return [[cell.strip() for cell in row] for row in csv.reader(io.StringIO(text, newline=""))]


def _table(rows: list[list[str]], first_column: str) -> tuple[list[str], list[list[str]]]:
    """(header, rows below it). The title lines above the header are dropped."""
    at = next(i for i, row in enumerate(rows) if row and row[0] == first_column)
    header = [" ".join(name.split()) for name in rows[at]]
    return header, [row for row in rows[at + 1:] if len(row) >= len(header) and row[0]]


def load_drugs(archive: zipfile.ZipFile, starts_on: str) -> int:
    rows = _rows(archive, r"payment limit file.*\.csv$")
    period = next(m for row in rows for m in [re.match(r"Effective (\w+ \d+, \d{4}) through (\w+ \d+, \d{4})", row[0] if row else "")] if m)
    first, last = (datetime.strptime(day, "%B %d, %Y").date().isoformat() for day in period.groups())
    if first != starts_on:
        raise ValueError(f"The drug list for {starts_on} says it starts on {first}")
    header, body = _table(rows, "HCPCS Code")
    name, dosage, limit = (header.index(column) for column in ("Short Description", "HCPCS Code Dosage", "Payment Limit"))
    drugs = [(row[0], first, last, row[name], " ".join(row[dosage].split()), _amount(row[limit]))
             for row in body if _HCPCS.fullmatch(row[0]) and _amount(row[limit]) > 0]
    if len(drugs) < MIN_DRUGS:
        raise ValueError(f"The drug list for {starts_on} held only {len(drugs)} drugs")
    with get_db() as db:
        db.execute("DELETE FROM drug_price_limits WHERE starts_on = ?", (first,))
        db.executemany("INSERT INTO drug_price_limits (code, starts_on, ends_on, description, dosage, payment_limit) VALUES (?, ?, ?, ?, ?, ?)", drugs)
    return len(drugs)


def _equipment_areas(archive: zipfile.ZipFile) -> dict[str, str]:
    """{ZIP: "rural" or the name of the former bidding area}. CMS pays its own amounts in both. No ZIP is in both."""
    _, rural = _table(_rows(archive, r"rural zip code.*\.csv$"), "STATE")
    _, bidding = _table(_rows(archive, r"former cba zip code.*\.csv$"), "CBA State")
    return {**{row[1].zfill(5): "rural" for row in rural}, **{row[1].zfill(5): row[2] for row in bidding}}


def load_equipment(archive: zipfile.ZipFile, year: int) -> int:
    header, body = _table(_rows(archive, r"^DMEPOS.*\.csv$"), "HCPCS")
    states = [(i, *re.fullmatch(r"([A-Z]{2}) \((NR|R)\)", name).groups()) for i, name in enumerate(header) if re.fullmatch(r"[A-Z]{2} \((NR|R)\)", name)]
    area_header, area_body = _table(_rows(archive, r"former cba fee.*\.csv$"), "HCPCS")
    area_fees = {(row[0], row[1], row[2]): {area_header[i]: _amount(row[i]) for i in range(5, len(area_header) - 1) if _amount(row[i])}
                 for row in area_body if not row[3]}
    fees = []
    for row in body:
        if not _HCPCS.fullmatch(row[0]):
            continue
        by_state: dict[str, dict[str, float]] = {}
        for i, state, kind in states:
            if _amount(row[i]):
                by_state.setdefault(state, {})[kind] = _amount(row[i])
        fees.append((row[0], row[1], row[2], year, row[len(header) - 1], json.dumps(by_state), json.dumps(area_fees.get(tuple(row[:3]), {}))))
    areas = _equipment_areas(archive)
    if len(fees) < MIN_EQUIPMENT or len(area_fees) < MIN_AREA_FEES or len(areas) < MIN_AREA_ZIPS:
        raise ValueError(f"The {year} equipment files held too little: {len(fees)} fees, {len(area_fees)} area fees, {len(areas)} ZIP codes")
    with get_db() as db:
        db.execute("DELETE FROM equipment_fees WHERE year = ?", (year,))
        db.execute("DELETE FROM equipment_zip_areas WHERE year = ?", (year,))
        db.executemany("INSERT INTO equipment_fees (code, modifier, modifier2, year, description, state_fees, area_fees) VALUES (?, ?, ?, ?, ?, ?, ?)", fees)
        db.executemany("INSERT INTO equipment_zip_areas (zip, year, area) VALUES (?, ?, ?)", [(z, year, area) for z, area in areas.items()])
    return len(fees)


def load_surgery_centers(archive: zipfile.ZipFile, year: int) -> int:
    """Surgeries Medicare pays a surgery center for. The file's wording is the AMA's, so only codes and amounts are kept."""
    header, body = _table(_rows(archive, r"ASC[- ]AA\.csv$"), "HCPCS Code")
    rate_at = next(i for i, name in enumerate(header) if name.endswith("Payment Rate"))
    rates = [(row[0], _amount(row[rate_at]), year) for row in body if _SURGERY.fullmatch(row[0]) and _amount(row[rate_at]) > 0]
    if len(rates) < MIN_SURGERIES:
        raise ValueError(f"The {year} surgery center list held only {len(rates)} rates")
    with get_db() as db:
        db.execute("DELETE FROM asc_medicare_rates WHERE effective_year = ?", (year,))
        db.executemany("INSERT INTO asc_medicare_rates (cpt_code, medicare_asc_rate, effective_year, is_covered_asc_procedure) VALUES (?, ?, ?, 1)", rates)
    return len(rates)


def _load_once(load, period, filename: str) -> bool:
    from hospital_seo import log_refresh

    source = f"cms_file:{filename}"
    with get_db() as db:
        if db.execute("SELECT 1 FROM data_refresh_log WHERE source = ? AND status = 'success' LIMIT 1", (source,)).fetchone():
            return False
    try:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "cms.zip"
            urlretrieve(CMS_ZIP + filename, path)
            with zipfile.ZipFile(path) as archive:
                loaded = load(archive, period)
    except Exception as exc:
        log.exception("Loading %s failed; it will retry on the next deploy", filename)
        log_refresh(source, 0, "error", str(exc)[:200])
        return False
    log_refresh(source, loaded, "success", str(period))
    log.warning("Loaded %s prices from %s", loaded, filename)
    return True


def ensure_official_prices() -> int:
    """Load every price list not loaded yet. Returns how many loaded."""
    jobs = [(load_drugs, DRUG_FILES), (load_equipment, EQUIPMENT_FILES), (load_surgery_centers, SURGERY_CENTER_FILES)]
    return sum([_load_once(load, period, filename) for load, files in jobs for period, filename in files.items()])
