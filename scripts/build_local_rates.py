"""Make the small rate files in data/published from CMS's own ZIPs, so the web server never downloads them (the ZIP code
file alone is 96 MB unpacked). Run it when CMS posts new files, then change local_rates.VERSION.

  python scripts/build_local_rates.py FOLDER     # the folder holds the ZIPs named in SOURCES, downloaded from cms.gov/files/zip/

Only codes and numbers are kept: no AMA descriptions."""

import csv
import gzip
import io
import os
import re
import sys
import zipfile
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config
from local_rates import NATIONAL

# year: (ZIP on cms.gov/files/zip/, the file in it). The relative values are the same releases cms_loader loads.
SOURCES = {
    "relative values": {2026: ("rvu26a-updated-12-29-2025.zip", r"PPRRVU2026_Jan_nonQPP\.csv"), 2027: ("rvu27a-updated-12-17-2026.zip", r"PPRRVU2027_Jan\.csv")},
    "cost indices": {2026: ("rvu26a-updated-12-29-2025.zip", r"GPCI2026\.csv"), 2027: ("rvu27a-updated-12-17-2026.zip", r"GPCI2027\.csv")},
    "ambulance fees": {2026: ("cy-2026-file.zip", r"508.*AFS2026_PUF_ext\.txt"), 2027: ("cy-2027-file.zip", r"508.*AFS2027_PUF_ext\.csv")},
    "ZIP codes": {2026: ("2026-end-year-zip-code-file.zip", r"ZIP5_DEC2026_FINAL\.txt"), 2027: ("zip-code-carrier-locality-file-updated-11-19-2026.zip", r"ZIP5_JAN2027\.txt")},
    "ZIP+4 codes": {2027: ("zip-code-carrier-locality-file-updated-11-19-2026.zip", r"ZIP9_JAN2027\.txt")},
}


def _lines(folder: Path, source: str, year: int):
    zip_name, pattern = SOURCES[source][year]
    with zipfile.ZipFile(folder / zip_name) as zf:
        name = next(n for n in zf.namelist() if re.fullmatch(pattern, Path(n).name))
        with zf.open(name) as raw:
            yield from io.TextIOWrapper(raw, encoding="utf-8-sig", errors="replace", newline="")


def _write(name: str, header: list[str], rows: list) -> None:
    text = io.StringIO()
    writer = csv.writer(text, lineterminator="\n")
    writer.writerow(header)
    writer.writerows(rows)
    path = Path(config.PUBLISHED_DATA_DIR) / name
    path.write_bytes(gzip.compress(text.getvalue().encode(), 9, mtime=0))
    print(f"{name}: {len(rows)} rows, {path.stat().st_size / 1024:.0f} KB")


def relative_values(folder: Path, year: int) -> list[tuple]:
    """The work, practice expense (office and facility) and malpractice values of each code Medicare prices."""
    rows, factor_at = {}, None
    for row in csv.reader(_lines(folder, "relative values", year)):
        if factor_at is None:
            factor_at = row.index("FACTOR") if row and row[0] == "HCPCS" else None
            continue
        code, modifier = row[0].strip(), row[1].strip()
        values = [float(row[at] or 0) for at in (5, 6, 8, 10)]
        if code and not modifier and code not in rows and any(values):
            rows[code] = (year, code, *(f"{value:g}" for value in values), row[factor_at].strip())
    return list(rows.values())


def cost_indices(folder: Path, year: int) -> list[tuple]:
    """Each locality's three indices. The work index is the one with the 1.0 floor: CMS's own published local amounts for
    both years use it (every row of PFREV26A and PFREV27A matches), though the 2027 file's footnote says otherwise."""
    return [(year, row[0] + row[2], row[1].strip(), row[5], row[6], row[7])
            for row in csv.reader(_lines(folder, "cost indices", year)) if len(row) >= 8 and re.fullmatch(r"\d{5}", row[0])]


def ambulance_fees(folder: Path, year: int) -> list[tuple]:
    """Columns: urban, rural, super-rural (the lowest quarter by population density), rural ground miles 1 to 17."""
    lines = list(_lines(folder, "ambulance fees", year))
    rows = csv.reader(lines, delimiter="\t" if "\t" in lines[0] else ",")
    next(rows)
    return [(year, row[0].strip() + row[1].strip(), row[2].strip(), *("" if cell.strip() == "n/a" else cell.strip().strip("$").replace(",", "") for cell in row[6:10]))
            for row in rows if len(row) >= 10]


def zip_codes(folder: Path) -> list[tuple]:
    """(ZIP, locality, 2026 density, 2027 density): U urban, R rural, B super-rural. A ZIP code that CMS splits between
    localities by its last four digits gets the national locality, because bills rarely give those digits."""
    split = defaultdict(set)
    for line in _lines(folder, "ZIP+4 codes", 2027):
        split[line[2:7]].add(line[7:14])
    density, locality = defaultdict(dict), {}
    for year in (2026, 2027):
        for line in _lines(folder, "ZIP codes", year):
            zip_code = line[2:7]
            if locality.setdefault(zip_code, line[7:14]) != line[7:14]:
                raise ValueError(f"{zip_code} changed locality in {year}: give the ZIP file a locality for each year")
            density[zip_code][year] = line[14].strip() or "U"
    return [(z, NATIONAL if len(split.get(z, ())) > 1 else locality[z], density[z].get(2026, ""), density[z].get(2027, "")) for z in sorted(locality)]


def main(folder: Path) -> None:
    years = (2026, 2027)
    indices = [row for year in years for row in cost_indices(folder, year)]
    fees = [row for year in years for row in ambulance_fees(folder, year)]
    zips = zip_codes(folder)
    priced = {row[1] for row in indices} & {row[1] for row in fees}
    unknown = {row[1] for row in zips} - priced - {NATIONAL}
    if unknown:
        print(f"{sum(row[1] in unknown for row in zips)} ZIP codes are in localities without rates: {sorted(unknown)}")
    _write("local_relative_values.csv.gz", ["YEAR", "CODE", "WORK", "OFFICE", "FACILITY", "MALPRACTICE", "CONVERSION_FACTOR"],
           [row for year in years for row in relative_values(folder, year)])
    _write("local_cost_indices.csv.gz", ["YEAR", "LOCALITY", "STATE", "WORK", "PRACTICE", "MALPRACTICE"], indices)
    _write("local_zip_codes.csv.gz", ["ZIP", "LOCALITY", "DENSITY_2026", "DENSITY_2027"], zips)
    _write("ambulance_fees.csv.gz", ["YEAR", "LOCALITY", "CODE", "URBAN", "RURAL", "SUPER_RURAL", "RURAL_MILES_1_17"], fees)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
