# Hospital facts: fields, sources and rules

Files in `data/published`, built by `scripts/build_hospital_facts.py`, loaded by `hospital_facts.py`. Built December 26, 2026.
All of it comes from CMS, a US government agency, and is free to reuse. DRG and APC groups are CMS's; the plain names are ours.

## Sources

| Source | Period | File |
|---|---|---|
| [Hospital Provider Cost Report](https://data.cms.gov/provider-compliance/cost-reports/hospital-provider-cost-report) | Reporting years that began in 2024 (2023 where the 2024 one isn't a full year) | posted October 2026, checked against the raw filings of October 2026 |
| [Medicare Inpatient Hospitals, by Provider and Service](https://data.cms.gov/provider-summary-by-type-of-service/medicare-inpatient-hospitals/medicare-inpatient-hospitals-by-provider-and-service) | 2024 | RY26 |
| [Medicare Outpatient Hospitals, by Provider and Service](https://data.cms.gov/provider-summary-by-type-of-service/medicare-outpatient-hospitals/medicare-outpatient-hospitals-by-provider-and-service) | 2024 | RY26 |
| [Hospital General Information](https://data.cms.gov/provider-data/dataset/xubh-q36u) | November 2026 release | |
| [Hospital Enrollments](https://data.cms.gov/provider-characteristics/hospitals-and-other-facilities/hospital-enrollments) | November 2026 | |

## hospital_facts.csv.gz, one row per hospital

| Field | Meaning | From |
|---|---|---|
| `ccn` | CMS certification number, 6 characters | all |
| `name`, `state` | As CMS lists it. One number can cover several campuses | directory, else cost report |
| `kind` | STH acute care, CAH critical access, PH psychiatric, RH rehabilitation, LTCH long-term care, CH children's, others as filed | cost report |
| `year_start`, `year_end` | The cost report's own year. Applies to every cost report field | cost report |
| `beds` | Beds available at the end of that year | S-3 Part I line 14 column 2 |
| `charges_to_cost` | Total charges divided by total costs, all patients. Not proof that a bill is wrong | C Part I line 202, columns 8 and 3 |
| `peer_ratio`, `peer_scope`, `peer_hospitals` | Middle `charges_to_cost` of the same kind of hospital in the state, or `US` when the state has fewer than 10; how many hospitals | worked out here |
| `charity_cost` | Cost of care given free or at a discount under the hospital's policy, after what those patients paid | S-10 line 23 column 3 |
| `charity_pct` | `charity_cost` as a percentage of `net_patient_revenue` | worked out here |
| `uncompensated_cost` | Cost of charity care plus unpaid bills, except Medicare's share | S-10 line 30 |
| `net_patient_revenue` | Patient revenue after insurers' discounts and allowances | G-3 line 3 |
| `stars` | CMS overall hospital quality rating, 1 to 5. Blank: CMS gives none | directory |
| `ownership` | Ownership type on file with CMS | directory |

## hospital_services.csv.gz

Each hospital's 15 most common inpatient stays and 10 most common outpatient services for people with Original Medicare, 2024.

| Field | Meaning |
|---|---|
| `ccn`, `setting`, `code` | Hospital; `inpatient` (code is an MS-DRG) or `outpatient` (code is a comprehensive APC) |
| `cases` | Discharges, or services |
| `charge` | Average amount the hospital billed |
| `paid` | Inpatient: average total payment, with the patient's share and any other insurer's. Can be more than the charge: teaching and safety-net hospitals get extra. Outpatient: average Medicare allowed amount, with the patient's share |

`hospital_service_names.csv.gz` has the plain name and US averages of each code. Inpatient averages are CMS's national figures.
Outpatient ones are worked out here from the hospitals whose counts aren't suppressed, weighted by services.
Outpatient data covers comprehensive APCs only: procedures and observation, not ordinary ER visits, scans or lab tests.

## hospital_npi_ccn.csv.gz

`npi`, `ccn`: only NPIs that CMS's enrollment file ties to exactly one hospital. Used for our pages listed under an NPI. No name matching.

## Looked at and not used

- Patient survey (HCAHPS) and ER waiting times: CMS's site refused the download on December 26, 2026. The site's older survey figures are unchanged.
- Owner names in Hospital All Owners: self-reported and often a subsidiary's or an old name, so not good enough to print.

## When a figure is left out

A blank means not reported or not reliable, never zero. Cost reports are filed by hospitals and contain errors, so:

- Only reports covering 350 to 380 days are used.
- `charges_to_cost`: must be 1 to 25, match the hospital's own stated cost-to-charge ratio within 1% where it gives one, and be within 1.5 times the year before, up or down.
- `charity_cost`, `uncompensated_cost`: above zero, at most half of total costs, and within 3 times the year before, up or down.
- `net_patient_revenue`: 0.2 to 3 times total costs. `beds`: 1 to 3,000.
- Any cost report figure that differs by more than 5% from the newest raw filing for the same year ([HCRIS](https://downloads.cms.gov/FILES/HCRIS/HOSP10FY2024.ZIP)), which can be amended or settled after the summary file was made.
- Counts CMS suppresses (10 or fewer patients) stay suppressed.
- Stays whose CMS name is cut off in the file are left out, unless finished by hand in the script.
