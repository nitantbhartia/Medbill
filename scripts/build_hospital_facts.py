"""Build the hospital facts files in data/published from CMS's own downloads. Run offline, not on the server.

python scripts/build_hospital_facts.py FOLDER

FOLDER holds the CMS files under these names (dataset pages are in docs/HOSPITAL_FACTS.md):
  cost_new.csv, cost_old.csv   Hospital Provider Cost Report, the newest year and the one before
  filings.zip                  the raw filings for the newest year, https://downloads.cms.gov/FILES/HCRIS/HOSP10FY2024.ZIP
  directory.csv                Hospital General Information
  enrollments.csv              Hospital Enrollments: which NPI belongs to which CMS certification number (CCN)
  inpatient.csv, inpatient_us.csv   Medicare Inpatient Hospitals, by Provider and Service, and by Geography and Service
  outpatient.csv               Medicare Outpatient Hospitals, by Provider and Service

Every rule that drops a figure is a constant here and is explained in docs/HOSPITAL_FACTS.md."""

from __future__ import annotations

import csv
import gzip
import io
import os
import re
import statistics
import sys
import zipfile
from collections import defaultdict
from datetime import datetime

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "published")
FULL_YEAR_DAYS = (350, 380)
RATIO_LIMITS = (1.0, 25.0)  # charges divided by costs
RATIO_YEAR_CHANGE = 1.5
CARE_YEAR_CHANGE = 3.0
CARE_MAX_SHARE_OF_COSTS = 0.5
REVENUE_TO_COSTS = (0.2, 3.0)
MAX_BEDS = 3000
MIN_PEERS = 10
SHOWN = {"inpatient": 15, "outpatient": 10}
FILING_DIFFERENCE = 0.05  # the raw filings are often newer than CMS's summary file: amended, or settled after an audit
FILING_CELLS = {("C000001", "20200", "00300"): "costs", ("C000001", "20200", "00800"): "charges", ("S300001", "01400", "00200"): "beds",
                ("G300000", "00300", "00100"): "net_patient_revenue", ("S100001", "02300", "00300"): "charity_cost", ("S100001", "03000", "00100"): "uncompensated_cost"}
CARE_FIELDS = {"charity_cost": "Cost of Charity Care", "uncompensated_cost": "Cost of Uncompensated Care"}
FIELDS = ("ccn name state kind year_start year_end beds charges_to_cost peer_ratio peer_scope peer_hospitals "
          "charity_cost charity_pct uncompensated_cost net_patient_revenue stars ownership").split()

# CMS's group names, in the words a patient would use. Longest first when matching.
PLAIN = {
    "SEPTICEMIA OR SEVERE SEPSIS WITHOUT MV >96 HOURS": "Sepsis",
    "SEPTICEMIA OR SEVERE SEPSIS WITH MV >96 HOURS": "Sepsis, more than 96 hours on a ventilator",
    "HEART FAILURE AND SHOCK": "Heart failure",
    "SIMPLE PNEUMONIA AND PLEURISY": "Pneumonia",
    "RESPIRATORY INFECTIONS AND INFLAMMATIONS": "Serious lung infection",
    "PULMONARY EDEMA AND RESPIRATORY FAILURE": "Respiratory failure",
    "CHRONIC OBSTRUCTIVE PULMONARY DISEASE": "COPD",
    "PULMONARY EMBOLISM": "Blood clot in the lung",
    "KIDNEY AND URINARY TRACT INFECTIONS": "Kidney or urinary tract infection",
    "OTHER KIDNEY AND URINARY TRACT DIAGNOSES": "Other kidney or urinary problem",
    "RENAL FAILURE": "Kidney failure",
    "ESOPHAGITIS, GASTROENTERITIS AND MISCELLANEOUS DIGESTIVE DISORDERS": "Stomach or digestive illness",
    "GASTROINTESTINAL HEMORRHAGE": "Bleeding in the digestive tract",
    "GASTROINTESTINAL OBSTRUCTION": "Blocked bowel",
    "OTHER DIGESTIVE SYSTEM DIAGNOSES": "Other digestive problem",
    "MISCELLANEOUS DISORDERS OF NUTRITION, METABOLISM, FLUIDS AND ELECTROLYTES": "Dehydration or a nutrition or electrolyte problem",
    "ACUTE MYOCARDIAL INFARCTION, DISCHARGED ALIVE": "Heart attack",
    "INTRACRANIAL HEMORRHAGE OR CEREBRAL INFARCTION": "Stroke",
    "TRANSIENT ISCHEMIA WITHOUT THROMBOLYTIC": "Mini-stroke (TIA)",
    "CARDIAC ARRHYTHMIA AND CONDUCTION DISORDERS": "Irregular heartbeat",
    "SYNCOPE AND COLLAPSE": "Fainting or collapse",
    "CIRCULATORY DISORDERS EXCEPT AMI, WITH CARDIAC CATHETERIZATION": "Heart problem with cardiac catheterization",
    "PERCUTANEOUS CARDIOVASCULAR PROCEDURES WITH INTRALUMINAL DEVICE": "Heart stent",
    "PERCUTANEOUS AND OTHER INTRACARDIAC PROCEDURES": "Procedure inside the heart through a catheter",
    "ENDOVASCULAR CARDIAC VALVE REPLACEMENT AND SUPPLEMENT PROCEDURES": "Heart valve replacement through a catheter",
    "CORONARY BYPASS WITHOUT CARDIAC CATHETERIZATION": "Heart bypass surgery",
    "CORONARY BYPASS WITH CARDIAC CATHETERIZATION OR OPEN ABLATION": "Heart bypass surgery with catheterization",
    "PERMANENT CARDIAC PACEMAKER IMPLANT": "Pacemaker implant",
    "OTHER VASCULAR PROCEDURES": "Other blood vessel procedure",
    "OTHER CIRCULATORY SYSTEM DIAGNOSES": "Other circulation problem",
    "MAJOR HIP AND KNEE JOINT REPLACEMENT OR REATTACHMENT OF LOWER EXTREMITY": "Hip or knee replacement",
    "HIP REPLACEMENT WITH PRINCIPAL DIAGNOSIS OF HIP FRACTURE": "Hip replacement after a hip fracture",
    "HIP AND FEMUR PROCEDURES EXCEPT MAJOR JOINT": "Hip or thigh bone surgery",
    "REVISION OF HIP OR KNEE REPLACEMENT": "Repeat hip or knee replacement",
    "MAJOR JOINT OR LIMB REATTACHMENT PROCEDURES OF UPPER EXTREMITIES": "Shoulder or other arm joint replacement",
    "SPINAL FUSION EXCEPT CERVICAL": "Spinal fusion, mid or lower back",
    "CERVICAL SPINAL FUSION": "Spinal fusion, neck",
    "COMBINED ANTERIOR AND POSTERIOR SPINAL FUSION": "Spinal fusion, front and back",
    "MEDICAL BACK PROBLEMS": "Back problem without surgery",
    "MAJOR SMALL AND LARGE BOWEL PROCEDURES": "Major bowel surgery",
    "MAJOR CHEST PROCEDURES": "Major chest surgery",
    "CRANIOTOMY AND ENDOVASCULAR INTRACRANIAL PROCEDURES": "Brain surgery",
    "INFECTIOUS AND PARASITIC DISEASES WITH O.R. PROCEDURES": "Serious infection with surgery",
    "RED BLOOD CELL DISORDERS": "Anemia or another red blood cell problem",
    "ORGANIC DISTURBANCES AND INTELLECTUAL DISABILITY": "Dementia or a related condition",
    "PSYCHOSES": "Serious mental illness",
    "ALCOHOL, DRUG ABUSE OR DEPENDENCE WITH REHABILITATION THERAPY": "Alcohol or drug treatment with rehabilitation",
    "ALCOHOL, DRUG ABUSE OR DEPENDENCE WITHOUT REHABILITATION THERAPY": "Alcohol or drug treatment",
    "ALCOHOL, DRUG ABUSE OR DEPENDENCE, LEFT AMA": "Alcohol or drug treatment, left early",
    "POISONING AND TOXIC EFFECTS OF DRUGS": "Poisoning or drug overdose",
    "DEGENERATIVE NERVOUS SYSTEM DISORDERS": "Nervous system disease",
    "OTHER CEREBROVASCULAR DISORDERS": "Other blood vessel problem in the brain",
    "RESPIRATORY SYSTEM DIAGNOSIS WITH VENTILATOR SUPPORT <=96 HOURS": "Lung problem, up to 96 hours on a ventilator",
    "RESPIRATORY SYSTEM DIAGNOSIS WITH VENTILATOR SUPPORT >96 HOURS": "Lung problem, more than 96 hours on a ventilator",
    "FRACTURE, SPRAIN, STRAIN AND DISLOCATION EXCEPT FEMUR, HIP, PELVIS AND THIGH": "Fracture, sprain or dislocation",
}
COMPLICATIONS = {" WITH CC/MCC": "with complications", " WITHOUT CC/MCC": "no complications", " WITHOUT MCC": "no major complications",
                 " WITH MCC": "with major complications", " WITH CC": "with complications"}
# CMS cuts names off near 88 characters. These are the ones often enough on a page to finish from CMS's own list of groups.
FINISHED = {
    "003": "Long-term ventilator or ECMO with major surgery", "004": "Tracheostomy with a long time on a ventilator",
    "023": "Brain surgery with a major implant, with major complications",
    "065": "Stroke, with complications or a clot-dissolving drug", "175": "Blood clot in the lung, with major complications",
    "219": "Heart valve surgery, with major complications", "220": "Heart valve surgery, with complications",
    "321": "Heart stent, with major complications or 4 or more arteries",
}
OUTPATIENT = {
    "Excision/ Biopsy/ Incision and Drainage": "Skin or tissue removal, biopsy or drainage",
    "Breast/Lymphatic Surgery and Related Procedures": "Breast or lymph node surgery",
    "Musculoskeletal Procedures": "Bone, joint or muscle procedure",
    "Airway Endoscopy": "Airway scope", "ENT Procedures": "Ear, nose or throat procedure",
    "Vascular Procedures": "Blood vessel procedure", "Endovascular Procedures": "Procedure inside a blood vessel",
    "Electrophysiologic Procedures": "Heart rhythm procedure", "Pacemaker and Similar Procedures": "Pacemaker procedure",
    "ICD and Similar Procedures": "Implanted defibrillator procedure", "Upper GI Procedures": "Upper digestive tract procedure",
    "Lower GI Procedures": "Lower digestive tract procedure", "Complex GI Procedures": "Complex digestive tract procedure",
    "Abdominal/Peritoneal/Biliary and Related Procedures": "Abdominal procedure", "Laparoscopy and Related Services": "Laparoscopic surgery",
    "Urology and Related Services": "Urology procedure", "Gynecologic Procedures": "Gynecologic procedure", "Nerve Procedures": "Nerve procedure",
    "Neurostimulator and Related Procedures": "Nerve stimulator procedure", "Intraocular Procedures": "Procedure inside the eye",
    "Extraocular, Repair, and Plastic Eye Procedures": "Eye or eyelid repair", "Comprehensive Observation Services": "Observation stay",
    "Radiation Therapy": "Radiation therapy", "Cochlear Implant Procedure": "Cochlear implant",
    "Implantation of Drug Infusion Device": "Drug pump implant",
}


def rows(folder: str, name: str):
    with open(os.path.join(folder, name), newline="", encoding="utf-8-sig", errors="replace") as f:
        yield from csv.DictReader(f)


def outpatient_rows(folder: str):
    """CMS blanks the count where there were too few patients. Those rows stay out of everything."""
    return (r for r in rows(folder, "outpatient.csv") if r["CAPC_Srvcs"] and r["Bene_Cnt"] and r["Avg_Tot_Sbmtd_Chrgs"])


def number(value: str | None) -> float | None:
    try:
        return float((value or "").replace(",", ""))
    except ValueError:
        return None


def steady(new: float, old: float | None, most: float) -> bool:
    return bool(old and old > 0 and 1 / most <= new / old <= most)


def stay_name(code: str, official: str) -> str | None:
    """A plain name for a Medicare stay group. None when CMS's own name is cut off and we haven't finished it by hand."""
    if code in FINISHED:
        return FINISHED[code]
    base, ending = official.strip(), ""
    for suffix, words in COMPLICATIONS.items():
        if base.endswith(suffix):
            base, ending = base[: -len(suffix)], words
            break
    if base in PLAIN:
        return ", ".join(filter(None, (PLAIN[base], ending)))
    if len(official) >= 85:
        return None
    text = base.replace("O.R.", "operating room").lower().capitalize()
    return ", ".join(filter(None, (re.sub(r"\bhiv\b", "HIV", text, flags=re.I), ending)))


def outpatient_name(official: str) -> str:
    match = re.match(r"Level (\d) (.+)$", official.strip())
    level, base = (match.group(1), match.group(2)) if match else (None, official.strip())
    return OUTPATIENT.get(base, base) + (f", level {level}" if level else "")


def report_ratio(report: dict) -> float | None:
    """Total charges divided by total costs (Worksheet C, line 202), as filed."""
    costs, charges = number(report["Total Costs"]), number(report["Combined Outpatient + Inpatient Total Charges"])
    return charges / costs if costs and charges and costs > 0 and charges > 0 else None


def full_year_reports(folder: str) -> dict[str, list[tuple]]:
    """{CCN: [(end, start, report), ...]}, newest first. Short and long reporting periods are left out."""
    found = defaultdict(dict)
    for name in ("cost_new.csv", "cost_old.csv"):
        for r in rows(folder, name):
            start, end = (datetime.strptime(r[f"Fiscal Year {k} Date"], "%m/%d/%Y").date() for k in ("Begin", "End"))
            if FULL_YEAR_DAYS[0] <= (end - start).days + 1 <= FULL_YEAR_DAYS[1]:
                found[r["Provider CCN"].zfill(6)].setdefault(end, (end, start, r))
    return {ccn: sorted(by_end.values(), key=lambda x: x[0], reverse=True) for ccn, by_end in found.items()}


def report_facts(reports: list[tuple]) -> dict:
    end, start, new = reports[0]
    old = reports[1][2] if len(reports) > 1 else None
    costs, revenue, beds = number(new["Total Costs"]), number(new["Net Patient Revenue"]), number(new["Number of Beds"])
    facts = {"year_start": start.isoformat(), "year_end": end.isoformat()}
    if beds and 1 <= beds <= MAX_BEDS:
        facts["beds"] = int(beds)
    ratio, stated = report_ratio(new), number(new["Cost To Charge Ratio"])
    agrees = stated is None or (ratio and stated > 0 and abs(ratio * stated - 1) <= 0.01)
    if ratio and agrees and RATIO_LIMITS[0] <= ratio <= RATIO_LIMITS[1] and steady(ratio, old and report_ratio(old), RATIO_YEAR_CHANGE):
        facts["charges_to_cost"] = round(ratio, 2)
    if costs and revenue and REVENUE_TO_COSTS[0] <= revenue / costs <= REVENUE_TO_COSTS[1]:
        facts["net_patient_revenue"] = round(revenue)
    for field, column in CARE_FIELDS.items():
        value = number(new[column])
        if value and costs and 0 < value <= costs * CARE_MAX_SHARE_OF_COSTS and steady(value, old and number(old[column]), CARE_YEAR_CHANGE):
            facts[field] = round(value)
    if facts.get("charity_cost") and facts.get("net_patient_revenue"):
        facts["charity_pct"] = round(100 * facts["charity_cost"] / facts["net_patient_revenue"], 1)
    return facts


def add_peers(hospitals: dict[str, dict]) -> None:
    """The middle ratio of the same kind of hospital in the state, or in the US where the state has too few."""
    groups = defaultdict(list)
    for h in hospitals.values():
        if h.get("charges_to_cost"):
            for scope in (h["state"], "US"):
                groups[scope, h["kind"]].append(h["charges_to_cost"])
    for h in hospitals.values():
        for scope in (h["state"], "US"):
            peers = groups[scope, h["kind"]]
            if h.get("charges_to_cost") and len(peers) >= MIN_PEERS:
                h.update(peer_ratio=round(statistics.median(peers), 2), peer_scope=scope, peer_hospitals=len(peers))
                break


def newest_filings(folder: str) -> dict[tuple[str, str], dict]:
    """{(CCN, year end): figures} from the raw filings."""
    with zipfile.ZipFile(os.path.join(folder, "filings.zip")) as z:
        files = {name.rsplit("_", 1)[1]: name for name in z.namelist()}
        with z.open(files["rpt.csv"]) as f:
            who = {r[0]: (r[2].strip().zfill(6), datetime.strptime(r[6], "%m/%d/%Y").date().isoformat()) for r in csv.reader(io.TextIOWrapper(f))}
        found = defaultdict(dict)
        with z.open(files["nmrc.csv"]) as f:
            for record, sheet, line, column, value in csv.reader(io.TextIOWrapper(f)):
                if (sheet, line, column) in FILING_CELLS and record in who:
                    found[who[record]][FILING_CELLS[sheet, line, column]] = float(value)
    for filing in found.values():
        if filing.get("costs") and filing.get("charges"):
            filing["charges_to_cost"] = filing["charges"] / filing["costs"]
    return found


def drop_outdated(facts: dict, filing: dict | None) -> None:
    """Take out what a newer filing for the same year has changed."""
    for field in ("beds", "charges_to_cost", "net_patient_revenue", *CARE_FIELDS):
        if filing and field in facts and abs((filing.get(field) or 0) / facts[field] - 1) > FILING_DIFFERENCE:
            del facts[field]
    if not (facts.get("charity_cost") and facts.get("net_patient_revenue")):
        facts.pop("charity_pct", None)


def build_hospitals(folder: str) -> dict[str, dict]:
    hospitals, filings = {}, newest_filings(folder)
    for ccn, reports in full_year_reports(folder).items():
        new = reports[0][2]
        hospitals[ccn] = {"ccn": ccn, "name": new["Hospital Name"].strip(), "state": new["State Code"], "kind": new["CCN Facility Type"], **report_facts(reports)}
        drop_outdated(hospitals[ccn], filings.get((ccn, hospitals[ccn]["year_end"])))
    add_peers(hospitals)
    for r in rows(folder, "directory.csv"):
        h = hospitals.setdefault(r["Facility ID"], {"ccn": r["Facility ID"], "state": r["State"]})
        h.update(name=r["Facility Name"], ownership=r["Hospital Ownership"],
                 stars=r["Hospital overall rating"] if r["Hospital overall rating"].isdigit() else "")
    return hospitals


def npi_to_ccn(folder: str) -> dict[str, str]:
    """Only an NPI that Medicare ties to exactly one hospital. A letter in the third place marks a unit inside a hospital."""
    found = defaultdict(set)
    for r in rows(folder, "enrollments.csv"):
        if re.fullmatch(r"\d{6}", r["CCN"]) and re.fullmatch(r"\d{10}", r["NPI"]):
            found[r["NPI"]].add(r["CCN"])
    return {npi: next(iter(ccns)) for npi, ccns in found.items() if len(ccns) == 1}


def most_common(source, setting: str, code: str, count: str, charge: str, paid: str, names: dict[str, str]) -> list[dict]:
    by_hospital = defaultdict(list)
    for r in source:
        if r[code] in names:
            by_hospital[r["Rndrng_Prvdr_CCN"]].append({"ccn": r["Rndrng_Prvdr_CCN"], "setting": setting, "code": r[code], "cases": int(float(r[count])),
                                                       "charge": round(float(r[charge])), "paid": round(float(r[paid]))})
    return [row for found in by_hospital.values() for row in sorted(found, key=lambda r: (-r["cases"], r["code"]))[: SHOWN[setting]]]


def build_services(folder: str) -> tuple[list[dict], list[dict]]:
    """(each hospital's most common services, what each service is called and its US average)."""
    names = []
    for r in rows(folder, "inpatient_us.csv"):
        name = stay_name(r["DRG_Cd"], r["DRG_Desc"]) if r["Rndrng_Prvdr_Geo_Lvl"] == "National" else None
        if name:
            names.append({"setting": "inpatient", "code": r["DRG_Cd"], "name": name,
                          "us_charge": round(float(r["Avg_Submtd_Cvrd_Chrg"])), "us_paid": round(float(r["Avg_Tot_Pymt_Amt"]))})
    totals = defaultdict(lambda: [0.0, 0.0, 0.0])
    labels = {}
    for r in outpatient_rows(folder):
        n, total = float(r["CAPC_Srvcs"]), totals[r["APC_Cd"]]
        labels[r["APC_Cd"]] = r["APC_Desc"]
        for i, value in enumerate((n, n * float(r["Avg_Tot_Sbmtd_Chrgs"]), n * float(r["Avg_Mdcr_Alowd_Amt"]))):
            total[i] += value
    for code, (n, charges, paid) in sorted(totals.items()):
        if code != "5881":  # care given as a patient dies: not a comparison to show anyone
            names.append({"setting": "outpatient", "code": code, "name": outpatient_name(labels[code]), "us_charge": round(charges / n), "us_paid": round(paid / n)})
    known = {s: {r["code"] for r in names if r["setting"] == s} for s in SHOWN}
    services = most_common(rows(folder, "inpatient.csv"), "inpatient", "DRG_Cd", "Tot_Dschrgs", "Avg_Submtd_Cvrd_Chrg", "Avg_Tot_Pymt_Amt", known["inpatient"])
    services += most_common(outpatient_rows(folder), "outpatient", "APC_Cd", "CAPC_Srvcs", "Avg_Tot_Sbmtd_Chrgs", "Avg_Mdcr_Alowd_Amt", known["outpatient"])
    used = {(r["setting"], r["code"]) for r in services}
    return services, [r for r in names if (r["setting"], r["code"]) in used]


def write(name: str, fields, data) -> None:
    path = os.path.join(OUT, name)
    with open(path, "wb") as raw, gzip.GzipFile("", "wb", 9, raw, mtime=0) as packed:  # no date inside, so the same data gives the same file
        text = io.TextIOWrapper(packed, encoding="utf-8", newline="")
        out = csv.DictWriter(text, fields, restval="", lineterminator="\n")
        out.writeheader()
        out.writerows(data)
        text.flush()
    print(f"{name}: {len(data):,} rows, {os.path.getsize(path):,} bytes")


def main() -> None:
    folder = sys.argv[1]
    hospitals = build_hospitals(folder)
    services, names = build_services(folder)
    write("hospital_facts.csv.gz", FIELDS, [hospitals[c] for c in sorted(hospitals)])
    write("hospital_services.csv.gz", "ccn setting code cases charge paid".split(), services)
    write("hospital_service_names.csv.gz", "setting code name us_charge us_paid".split(), names)
    write("hospital_npi_ccn.csv.gz", ["npi", "ccn"], [{"npi": n, "ccn": c} for n, c in sorted(npi_to_ccn(folder).items())])
    for field in FIELDS:
        print(f"  {field}: {sum(h.get(field) not in (None, '') for h in hospitals.values()):,}")


if __name__ == "__main__":
    main()
