"""CMS data sourcing, transformation, and load helpers."""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Iterable
from urllib.request import urlretrieve
import zipfile

from data_refresh import refresh_medicare_rates, refresh_opps_rates, refresh_ncci_edits


# The NCCI practitioner edit pairs CMS publishes each quarter (January, April, July, October). Update both with
# config.NCCI_EDITS_VERSION; production loads a new release once (hospital_bootstrap.ensure_current_ncci_edits).
NCCI_QUARTER = "2026q4"
NCCI_RELEASE = "v323r0"

RAW_CMS_URLS_2026 = {
    "rvu26a.zip": "https://www.cms.gov/files/zip/rvu26a-updated-12-29-2025.zip",
    "opps_addendum_b_jan2026.zip": "https://www.cms.gov/files/zip/january-2026-opps-addendum-b.zip",
    # Blood tests and other lab work are paid on the Clinical Laboratory Fee Schedule, not the physician fee schedule.
    "clfs_2026q1.zip": "https://www.cms.gov/files/zip/26clabq1.zip",
    **{
        f"ncci_{NCCI_QUARTER}_pra_f{part}.zip": (
            "https://www.cms.gov/files/zip/"
            f"medicare-ncci-{NCCI_QUARTER}-practitioner-ptp-edits-ccipra-{NCCI_RELEASE}-f{part}.zip"
        )
        for part in range(1, 5)
    },
}


def _parse_float(value: str) -> float | None:
    if value is None:
        return None
    cleaned = str(value).strip().replace(",", "").replace("$", "")
    if cleaned == "":
        return None
    try:
        return float(cleaned)
    except ValueError:
        return None


def _to_date_ymd(value: str) -> str | None:
    val = (value or "").strip()
    if not val or val == "*":
        return None
    if len(val) == 8 and val.isdigit():
        return f"{val[0:4]}-{val[4:6]}-{val[6:8]}"
    return None


def download_cms_2026(raw_dir: str = "data/cms/raw") -> dict[str, str]:
    """Download required CMS 2026 source ZIP files into raw_dir."""
    raw_path = Path(raw_dir)
    raw_path.mkdir(parents=True, exist_ok=True)
    downloaded = {}
    for filename, url in RAW_CMS_URLS_2026.items():
        dest = raw_path / filename
        if not dest.exists():
            urlretrieve(url, dest)
        downloaded[filename] = str(dest)
    return downloaded


NCCI_CSV_NAME = f"ncci_ptp_{NCCI_QUARTER}_practitioner.csv"


def _extract_ncci(raw_path: Path) -> list[str]:
    """The four practitioner edit-pair text files of the current release (the spreadsheets in the same ZIPs are skipped)."""
    paths = []
    for part in range(1, 5):
        output_dir = raw_path / f"ncci_{NCCI_QUARTER}_f{part}"
        output_dir.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(raw_path / f"ncci_{NCCI_QUARTER}_pra_f{part}.zip") as zf:
            for member in zf.namelist():
                name = Path(member).name
                if name.lower() == f"ccipra-{NCCI_RELEASE}-f{part}.txt":
                    target = output_dir / name
                    with zf.open(member) as src, target.open("wb") as dst:
                        dst.write(src.read())
                    paths.append(str(target))
    if len(paths) < 4:
        raise FileNotFoundError(f"Could not find all 4 NCCI practitioner PTP TXT files for {NCCI_QUARTER}")
    return sorted(paths)


def refresh_ncci_release(raw_dir: str = "data/cms/raw", processed_dir: str = "data/cms/processed") -> int:
    """Download, transform and load the current NCCI release on its own. Returns the number of edit pairs loaded."""
    raw_path, processed_path = Path(raw_dir), Path(processed_dir)
    raw_path.mkdir(parents=True, exist_ok=True)
    for filename, url in RAW_CMS_URLS_2026.items():
        if filename.startswith(f"ncci_{NCCI_QUARTER}_") and not (raw_path / filename).exists():
            urlretrieve(url, raw_path / filename)
    out = processed_path / NCCI_CSV_NAME
    txt_paths = _extract_ncci(raw_path)
    if build_ncci_ptp_csv(txt_paths, str(out)) == 0:
        raise ValueError(f"The NCCI {NCCI_QUARTER} files held no edit pairs")
    loaded = refresh_ncci_edits(str(out))
    # About 340 MB of downloads and working files: nothing reads them again once the pairs are in the database.
    for path in [*txt_paths, str(out), *(str(raw_path / f"ncci_{NCCI_QUARTER}_pra_f{part}.zip") for part in range(1, 5))]:
        Path(path).unlink(missing_ok=True)
    return loaded


def _extract_zip(zip_path: Path, output_dir: Path) -> list[Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    files = []
    with zipfile.ZipFile(zip_path) as zf:
        for member in zf.namelist():
            zf.extract(member, output_dir)
            files.append(output_dir / member)
    return files


def build_medicare_rates_csv_from_rvu(
    pprrvu_csv_path: str,
    output_csv_path: str,
    effective_year: int = 2026,
) -> int:
    """
    Build medicare_rates import CSV from PPRRVU CSV.
    Uses national locality ('0000000') based on total RVUs * conversion factor.
    """
    input_path = Path(pprrvu_csv_path)
    output_path = Path(output_csv_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    rows_written = 0
    seen = set()
    with input_path.open(newline="", encoding="utf-8-sig") as f_in, output_path.open(
        "w", newline="", encoding="utf-8"
    ) as f_out:
        reader = csv.reader(f_in)
        writer = csv.writer(f_out)
        writer.writerow(
            [
                "HCPCS",
                "DESCRIPTION",
                "LOCALITY",
                "STATE",
                "NON_FACILITY_RATE",
                "FACILITY_RATE",
                "EFFECTIVE_YEAR",
            ]
        )

        header_found = False
        for row in reader:
            if not header_found:
                # By name: 2027 moved the conversion factor. The first FACTOR and TOTALs are the ones for all doctors;
                # 2027 adds a second set for those in alternative payment models.
                if row and row[0] == "HCPCS" and "FACTOR" in row and row.count("TOTAL") >= 2:
                    header_found = True
                    factor_at = row.index("FACTOR")
                    non_facility_at = row.index("TOTAL")
                    facility_at = row.index("TOTAL", non_facility_at + 1)
                continue

            if len(row) <= factor_at:
                continue
            hcpcs = row[0].strip()
            modifier = row[1].strip()
            description = row[2].strip()
            total_non_fac_rvu = _parse_float(row[non_facility_at]) or 0.0
            total_fac_rvu = _parse_float(row[facility_at]) or 0.0
            conversion_factor = _parse_float(row[factor_at])

            if not hcpcs or modifier or conversion_factor is None:
                continue
            if hcpcs in seen:
                continue

            non_facility_rate = round(total_non_fac_rvu * conversion_factor, 2)
            facility_rate = round(total_fac_rvu * conversion_factor, 2)

            if non_facility_rate <= 0 and facility_rate <= 0:
                continue

            writer.writerow(
                [
                    hcpcs,
                    description,
                    "0000000",
                    "",
                    f"{non_facility_rate:.2f}",
                    f"{facility_rate:.2f}",
                    str(effective_year),
                ]
            )
            seen.add(hcpcs)
            rows_written += 1

    return rows_written


def append_lab_rates(clfs_csv_path: str, medicare_csv_path: str) -> int:
    """Add Clinical Laboratory Fee Schedule rates to the medicare_rates CSV for codes the physician schedule lacks."""
    existing = set()
    with open(medicare_csv_path, newline="", encoding="utf-8") as f:
        existing = {row[0] for row in csv.reader(f)}

    added = 0
    header_found = False
    with open(clfs_csv_path, newline="", encoding="utf-8-sig", errors="ignore") as f_in, open(
        medicare_csv_path, "a", newline="", encoding="utf-8"
    ) as f_out:
        writer = csv.writer(f_out)
        for row in csv.reader(f_in):
            if not header_found:
                header_found = len(row) > 6 and row[0] == "YEAR" and row[1] == "HCPCS"
                continue
            if len(row) < 7 or row[2].strip():  # skip modifier rows
                continue
            code, rate = row[1].strip(), _parse_float(row[5])
            if not code or code in existing or not rate or rate <= 0:
                continue
            writer.writerow([code, row[6].strip(), "0000000", "", f"{rate:.2f}", f"{rate:.2f}", row[0].strip()])
            existing.add(code)
            added += 1
    return added


def build_opps_rates_csv(
    addendum_b_csv_path: str,
    output_csv_path: str,
    effective_year: int = 2026,
) -> int:
    """Build OPPS import CSV from Addendum B CSV."""
    input_path = Path(addendum_b_csv_path)
    output_path = Path(output_csv_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    best_by_code: dict[str, tuple[str | None, str, float]] = {}
    with input_path.open(newline="", encoding="utf-8-sig", errors="ignore") as f_in:
        reader = csv.reader(f_in)

        header_found = False
        for row in reader:
            if not header_found:
                if row and row[0].strip() == "HCPCS Code":
                    header_found = True
                continue

            if len(row) < 6:
                continue
            code = row[0].strip()
            desc = row[1].strip()
            apc = row[3].strip() or None
            payment = _parse_float(row[5])

            if not code or payment is None or payment <= 0:
                continue
            if code not in best_by_code or payment > best_by_code[code][2]:
                best_by_code[code] = (apc, desc, payment)

    with output_path.open("w", newline="", encoding="utf-8") as f_out:
        writer = csv.writer(f_out)
        writer.writerow(
            ["HCPCS", "APC", "DESCRIPTION", "NATIONAL_PAYMENT_RATE", "EFFECTIVE_YEAR"]
        )
        for code, (apc, desc, payment) in sorted(best_by_code.items()):
            writer.writerow([code, apc or "", desc, f"{payment:.2f}", str(effective_year)])

    return len(best_by_code)


def build_ncci_ptp_csv(txt_paths: Iterable[str], output_csv_path: str) -> int:
    """Build NCCI import CSV from one or more CMS PTP TXT files."""
    output_path = Path(output_csv_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    rows_written = 0
    with output_path.open("w", newline="", encoding="utf-8") as f_out:
        writer = csv.writer(f_out)
        writer.writerow(
            ["COLUMN_1", "COLUMN_2", "EFFECTIVE_DATE", "DELETION_DATE", "MODIFIER_INDICATOR"]
        )

        for txt_path in txt_paths:
            with Path(txt_path).open(encoding="utf-8", errors="ignore") as f_in:
                reader = csv.reader(f_in, delimiter="\t")
                started = False
                for row in reader:
                    if not started:
                        if len(row) >= 2 and row[0].strip() == "Column 1" and row[1].strip() == "Column 2":
                            started = True
                        continue

                    if len(row) < 6:
                        continue
                    col1 = row[0].strip()
                    col2 = row[1].strip()
                    eff = _to_date_ymd(row[3])
                    deletion = _to_date_ymd(row[4])
                    modifier = row[5].strip() or "0"

                    if not col1 or not col2 or eff is None:
                        continue

                    writer.writerow([col1, col2, eff, deletion or "", modifier])
                    rows_written += 1

    return rows_written


def transform_cms_2026(
    raw_dir: str = "data/cms/raw",
    processed_dir: str = "data/cms/processed",
) -> dict[str, int]:
    """Transform downloaded CMS files into the app's expected CSV schemas."""
    raw_path = Path(raw_dir)
    processed_path = Path(processed_dir)
    processed_path.mkdir(parents=True, exist_ok=True)

    # Extract ZIP sources to stable subdirs.
    extracted_rvu = _extract_zip(raw_path / "rvu26a.zip", raw_path / "rvu26a")
    _extract_zip(raw_path / "opps_addendum_b_jan2026.zip", raw_path / "opps_jan2026")
    ncci_txt_paths = _extract_ncci(raw_path)

    # 2026 shipped two files, for doctors in and out of alternative payment models; 2027 puts both in one.
    pprrvu_candidates = [p for p in extracted_rvu if p.name.startswith("PPRRVU") and p.suffix == ".csv" and not p.name.endswith("_QPP.csv")]
    if not pprrvu_candidates:
        raise FileNotFoundError("Could not find the PPRRVU CSV in the RVU ZIP")
    pprrvu_path = str(pprrvu_candidates[0])

    opps_csv_path = raw_path / "opps_jan2026" / "508 Version 2026 January Web Addendum B" / (
        "2026 January Web Addendum B.12.29.25.csv"
    )
    if not opps_csv_path.exists():
        raise FileNotFoundError(f"Could not find expected OPPS Addendum B CSV at {opps_csv_path}")

    clfs_zip = raw_path / "clfs_2026q1.zip"
    clfs_csvs = [p for p in _extract_zip(clfs_zip, raw_path / "clfs_2026q1") if p.suffix.lower() == ".csv"] if clfs_zip.exists() else []


    medicare_out = processed_path / "medicare_pfs_2026.csv"
    opps_out = processed_path / "opps_rates_2026.csv"
    ncci_out = processed_path / NCCI_CSV_NAME

    counts = {
        "medicare_rates": build_medicare_rates_csv_from_rvu(pprrvu_path, str(medicare_out), 2026),
        "opps_rates": build_opps_rates_csv(str(opps_csv_path), str(opps_out), 2026),
        "lab_rates": append_lab_rates(str(clfs_csvs[0]), str(medicare_out)) if clfs_csvs else 0,
        "ncci_edits": build_ncci_ptp_csv(ncci_txt_paths, str(ncci_out)),
    }
    return counts


def load_transformed_cms_2026(processed_dir: str = "data/cms/processed") -> dict[str, int]:
    """Load transformed CSVs into the application database."""
    processed_path = Path(processed_dir)
    medicare_csv = processed_path / "medicare_pfs_2026.csv"
    opps_csv = processed_path / "opps_rates_2026.csv"
    ncci_csv = processed_path / NCCI_CSV_NAME

    if not (medicare_csv.exists() and opps_csv.exists() and ncci_csv.exists()):
        raise FileNotFoundError("Expected transformed CSVs were not found in data/cms/processed")

    return {
        "medicare_rates": refresh_medicare_rates(str(medicare_csv)),
        "opps_rates": refresh_opps_rates(str(opps_csv)),
        "ncci_edits": refresh_ncci_edits(str(ncci_csv)),
    }


# Medically unlikely edits (most units of a code per patient per day), published quarterly with the NCCI edits.
MUE_QUARTER = "2026-q4"
MUE_VERSION = "2026 Q4"
MUE_EFFECTIVE_DATE = "2026-10-01"
MUE_TABLES = {
    "practitioner": f"https://www.cms.gov/files/zip/medicare-ncci-{MUE_QUARTER}-practitioner-services-mue-table.zip",
    "outpatient": f"https://www.cms.gov/files/zip/medicare-ncci-{MUE_QUARTER}-facility-outpatient-hospital-services-mue-table.zip",
}


def refresh_mue_release(raw_dir: str = "data/cms/raw") -> dict[str, int]:
    """Download and load the current practitioner and outpatient hospital MUE tables. Returns limits loaded per setting."""
    raw_path = Path(raw_dir)
    raw_path.mkdir(parents=True, exist_ok=True)
    loaded = {}
    for setting, url in MUE_TABLES.items():
        zip_path = raw_path / f"mue_{MUE_QUARTER}_{setting}.zip"
        urlretrieve(url, zip_path)
        with zipfile.ZipFile(zip_path) as zf:
            member = next(m for m in zf.namelist() if m.lower().endswith(".csv"))
            csv_path = raw_path / f"mue_{MUE_QUARTER}_{setting}.csv"
            csv_path.write_bytes(zf.read(member))
        try:
            loaded[setting] = load_mue_limits(str(csv_path), setting, MUE_VERSION, MUE_EFFECTIVE_DATE)
        finally:
            csv_path.unlink(missing_ok=True)
            zip_path.unlink(missing_ok=True)
        if loaded[setting] < 1000:
            raise ValueError(f"The {setting} MUE table held only {loaded[setting]} limits")
    return loaded


def load_mue_limits(csv_path: str, setting: str, version: str, effective_date: str) -> int:
    """Load a CMS medically unlikely edits file (practitioner, outpatient hospital or equipment) into mue_limits.
    The CSV has a header row with 'HCPCS/CPT Code' and a column whose name contains 'MUE Values'; lines above it are ignored."""
    from db import get_db

    # CMS's copyright notice above the table isn't UTF-8, and its header cell breaks the line ("HCPCS/\nCPT Code").
    with open(csv_path, newline="", encoding="utf-8-sig", errors="replace") as handle:
        rows = list(csv.reader(handle))

    def squash(text: str) -> str:
        return "".join(text.split()).upper()

    header_index = next(i for i, row in enumerate(rows) if row and squash(row[0]) == "HCPCS/CPTCODE")
    header = rows[header_index]
    value_column = next(i for i, name in enumerate(header) if "MUEVALUES" in squash(name))
    loaded = 0
    with get_db() as db:
        for row in rows[header_index + 1:]:
            if len(row) <= value_column or not row[0].strip() or not row[value_column].strip().isdigit():
                continue
            db.execute("INSERT OR REPLACE INTO mue_limits (code, max_units, setting, version, effective_date) VALUES (?, ?, ?, ?, ?)",
                       (row[0].strip().upper(), int(row[value_column]), setting, version, effective_date))
            loaded += 1
    return loaded
