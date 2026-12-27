"""What each hospital's own Medicare filings say: charges next to costs, free care, and what it charges and is paid for common care.

Built offline by scripts/build_hospital_facts.py from CMS downloads. docs/HOSPITAL_FACTS.md has every field, its source and period,
and the rules that leave a figure out. A hospital is found by its CMS certification number (CCN), never by its name. A page listed
under an NPI uses the one CCN that Medicare's enrollment file ties to that NPI."""

from __future__ import annotations

import logging
from datetime import date

from db import get_db

log = logging.getLogger(__name__)

SOURCE = "hospital_facts_2026_12a"
STARS_RELEASE = "November 2026"
SERVICES_YEAR = 2024
SOURCES = {
    "costs": "https://data.cms.gov/provider-compliance/cost-reports/hospital-provider-cost-report",
    "inpatient": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-inpatient-hospitals/medicare-inpatient-hospitals-by-provider-and-service",
    "outpatient": "https://data.cms.gov/provider-summary-by-type-of-service/medicare-outpatient-hospitals/medicare-outpatient-hospitals-by-provider-and-service",
    "directory": "https://data.cms.gov/provider-data/dataset/xubh-q36u",
}
KINDS = {"STH": "acute-care hospital", "CAH": "critical access (small rural) hospital", "PH": "psychiatric hospital",
         "RH": "rehabilitation hospital", "LTCH": "long-term care hospital", "CH": "children's hospital"}
# Joins a hospital row "h" to its facts "f"
JOIN = "LEFT JOIN hospital_npi_ccn n ON n.npi = h.facility_id LEFT JOIN hospital_facts f ON f.ccn = COALESCE(n.ccn, h.facility_id)"
TABLES = {"hospital_facts": "hospital_facts.csv.gz", "hospital_services": "hospital_services.csv.gz",
          "hospital_service_names": "hospital_service_names.csv.gz", "hospital_npi_ccn": "hospital_npi_ccn.csv.gz"}


def _fill(db, table: str, rows) -> int:
    columns = [r["name"] for r in db.execute(f"PRAGMA table_info({table})")]
    db.execute(f"DELETE FROM {table}")
    return db.executemany(f"INSERT INTO {table} ({', '.join(columns)}) VALUES ({', '.join('?' * len(columns))})",
                          ([row[c] or None for c in columns] for row in rows)).rowcount


def _update_shared_columns(db) -> set[str]:
    """The star rating and charity care share that lists, comparisons and tips already read. Returns the hospitals whose tips change."""
    found = db.execute(f"SELECT h.facility_id, f.stars, f.ownership, f.charity_cost, f.charity_pct, f.net_patient_revenue, f.year_end FROM hospitals h {JOIN} "
                       "WHERE f.ccn IS NOT NULL").fetchall()
    rated = [(r["stars"], r["facility_id"]) for r in found if r["ownership"]]  # in the directory, so a blank rating means CMS gives none
    db.executemany("UPDATE hospitals SET cms_star_rating = ? WHERE facility_id = ?", rated)
    db.executemany("UPDATE hospital_directory SET overall_rating = ? WHERE facility_id = ?", rated)
    care = [r for r in found if r["charity_pct"] is not None]
    db.executemany("UPDATE hospitals SET charity_care_pct = ?, charity_care_reported = 1, charity_care_report_year = ? WHERE facility_id = ?",
                   [(r["charity_pct"], int(r["year_end"][:4]), r["facility_id"]) for r in care])
    db.executemany(
        "INSERT INTO hospital_financials (facility_id, charity_care_costs, charity_care_pct_revenue, net_patient_revenue, cost_report_year) "
        "SELECT facility_id, ?, ?, ?, ? FROM hospital_directory WHERE facility_id = ? "  # the table only accepts hospitals in the directory
        "ON CONFLICT(facility_id) DO UPDATE SET charity_care_costs = excluded.charity_care_costs, charity_care_pct_revenue = excluded.charity_care_pct_revenue, "
        "net_patient_revenue = excluded.net_patient_revenue, cost_report_year = excluded.cost_report_year",
        [(r["charity_cost"], r["charity_pct"], r["net_patient_revenue"], int(r["year_end"][:4]), r["facility_id"]) for r in care])
    return {r["facility_id"] for r in care}


def load_hospital_facts_once() -> int | None:
    from hospital_seo import generate_and_save_hospital_content, log_refresh
    from published_data import _done, _rows
    if _done(SOURCE):
        return None
    with get_db() as db:
        counts = {table: _fill(db, table, _rows(name)) for table, name in TABLES.items()}
        changed = _update_shared_columns(db)
    generate_and_save_hospital_content(only_facility_ids=changed)
    log_refresh(SOURCE, counts["hospital_facts"], "success", f"services={counts['hospital_services']}, pages with charity care={len(changed)}")
    log.warning("Hospital facts loaded: %s hospitals", counts["hospital_facts"])
    return counts["hospital_facts"]


def for_hospital(facility_id: str) -> dict | None:
    from hospital_seo import _ownership_display_label, state_display_name
    with get_db() as db:
        row = db.execute(f"SELECT f.* FROM hospitals h {JOIN} WHERE h.facility_id = ?", (facility_id,)).fetchone()
        if not row or not row["ccn"]:
            return None
        services = [dict(r) for r in db.execute(
            "SELECT s.*, n.name, n.us_charge, n.us_paid FROM hospital_services s JOIN hospital_service_names n ON n.setting = s.setting AND n.code = s.code "
            "WHERE s.ccn = ? ORDER BY s.cases DESC, s.code", (row["ccn"],))]
    facts = dict(row)
    facts["year_ending"] = date.fromisoformat(row["year_end"]).strftime("%B %-d, %Y") if row["year_end"] else None
    if row["peer_ratio"] and row["kind"] in KINDS:
        facts["peers"] = f"{KINDS[row['kind']]} in {'the US' if row['peer_scope'] == 'US' else state_display_name(row['peer_scope'])}"
    for setting in ("inpatient", "outpatient"):
        facts[setting] = [s for s in services if s["setting"] == setting]
    facts["owner"] = _ownership_display_label(row["ownership"]) if row["ownership"] else None
    facts["highlights"] = bool(row["charges_to_cost"] or row["charity_cost"] or any(s["paid"] < s["charge"] for s in services))
    return {**facts, "sources": SOURCES, "services_year": SERVICES_YEAR, "stars_release": STARS_RELEASE}
