# insurer_denials.csv

Claims denials and appeals for each issuer in each state, from CMS's Transparency in Coverage public use file (PUF) for HealthCare.gov (federally facilitated) marketplace plans.

## Source

- Index page: https://www.cms.gov/marketplace/resources/data/public-use-files (the URL in the task brief, `.../transparency-coverage-data`, returns 404).
- Claims year 2025: https://download.cms.gov/marketplace-puf/2027/transparency-in-coverage-puf.zip
  - The zip contains `transparency-in-coverage-puf.xlsx` (dated 2026-10-29 inside the zip; SHA-256 26a06a26…ac30).
  - Data are on the sheet "Transparency 2027 - Ind QHP".
- Claims year 2024: https://download.cms.gov/marketplace-puf/2026/transparency-in-coverage-puf.zip
  - The zip contains `Transparency_in_Coverage_PUF.xlsx` (dated 2025-10-27 inside the zip; SHA-256 27379dc7…4b1f).
  - Data are on the sheet "Transparency 2026 - Ind QHP". This is the file KFF used for its 2024 analysis.
- Data dictionary: https://www.cms.gov/files/document/transparency-coverage-datadictionary-py27.pdf
  - It says: "PUF data always reflect data from the plan year that was two years prior."
  - So the PY2027 PUF holds 2025 claims, and the PY2026 PUF holds 2024 claims.
  - The `year` column in the CSV is the claims year, not the PUF plan year.
- Downloaded 2026-12-18. The PY2025 PUF (2023 claims) is also in `raw/` but is not used.

## Rows

- There are 337 rows: 152 for 2025 (29 states) and 185 for 2024 (30 states). Each row is one issuer in one state.
- Only the Individual medical QHP sheet is used. Stand-alone dental (SADP) and SHOP small-group sheets are excluded, as KFF does.
- The PUF repeats issuer-level values on every plan row. I checked that all issuer-level fields are identical across an issuer's plan rows, then kept one row per issuer and state.
- Scripts: `scripts/extract.py` → `scripts/build_denials.py` → `scripts/totals.py`.

## Column mapping

| CSV column | 2024 claims (PY2026 PUF) | 2025 claims (PY2027 PUF) |
|---|---|---|
| state | State | State |
| issuer_id | Issuer_ID (HIOS) | Issuer_ID |
| issuer_name | Issuer_Name | Issuer_Name |
| in_network_claims | Issuer_Claims_Received_In_Network | Issuer_Claims_Received_In_Network |
| in_network_denied | Issuer_Claims_Denied_In_Network | Issuer_Claims_Denied_In_Network |
| out_of_network_claims | Issuer_Claims_Received_Out_of_Network | Issuer_Claims_Received_Out_Of_Network |
| out_of_network_denied | Issuer_Claims_Denied_Out_of_Network | Issuer_Claims_Denied_Out_Of_Network |
| internal_appeals_filed | Issuer_Internal_Appeals_Filed | Issuer_Internal_Appeals_Claims_Filed |
| internal_appeals_overturned | Issuer_Number_Internal_Appeals_Overturned | Issuer_Number_Internal_Appeals_Claims_Overturned |
| external_appeals_filed | Issuer_External_Appeals_Filed | Issuer_External_Appeals_Claims_Filed |
| external_appeals_overturned | Issuer_Number_External_Appeals_Overturned | Issuer_Number_External_Appeals_Claims_Overturned |

Derived columns:

- `in_network_denial_rate` = in_network_denied / in_network_claims.
- `internal_overturn_rate` = internal_appeals_overturned / internal_appeals_filed, computed from the counts rather than taken from the PUF's percent column.
- Both rates are 0–1, rounded to 4 decimals.
- Both rates are left blank when the issuer has fewer than 1,000 in-network claims (KFF uses the same threshold) or when an input is suppressed or missing.
- `notes` lists, for each row, why a cell is blank.

PY2027 changes to watch:

- New pre-service (prior authorization) fields: `Issuer_Pre_Service_Benefit_Requests_*` and the matching internal and external appeals fields. They are not in the CSV, but national totals are given below.
- The 2025 appeals columns cover claims appeals only. From 2025 on, pre-service appeals are reported separately.

`marketplace_brand` is my own mapping (regex rules in `scripts/build_denials.py`):

- Only well-established parent/brand links are used. These include:
  - Centene subsidiaries → "Ambetter"
  - Elevance's Anthem entities → "Anthem Blue Cross and Blue Shield"
  - Simply and Wellpoint → "Wellpoint"
  - Arkansas's USAble Mutual and HMO Partners → "Arkansas Blue Cross and Blue Shield"
  - Health Options → "Florida Blue"
  - HMO Louisiana → "Blue Cross and Blue Shield of Louisiana"
- Any other issuer keeps its own name, with the corporate suffix removed.
- Aetna CVS Health does not appear in either file. The PUF covers only issuers offering plans in the PUF plan year, and Aetna left the marketplace after 2025.

## Blanks and suppression codes

The PUF uses these codes; all of them become blank cells, with the reason given in `notes`:

- `**`: suppressed because the count is under 10.
- `*`: not available.
- `***`: not required.
- `N/A`: issuer new to the exchange, so there is no data.

Rows with no in-network claim data, by year:

- **2025 (18 rows: 17 with no data, 2 under the 1,000-claim threshold, Capital Health Plan withheld).**
  - New to the exchange (N/A):
    - AL Oscar Insurance Company
    - AZ UnitedHealthcare Benefits of Texas
    - FL Community Care Network
    - FL Oscar HMO of Florida
    - IA Avera Health Plans
    - IN AmeriHealth Caritas Indiana
    - LA AmeriHealth Caritas Louisiana
    - MS Oscar Health Plan
    - NE Celtic Insurance Company
    - OH AmeriHealth Caritas Ohio
    - OH Medical Mutual of Ohio
    - SC Oscar Health Plan
    - TX Antidote Health of TX
    - TX Harbor Health
    - TX UnitedHealthcare Benefits of Texas
    - WV Peak Health
  - Under the 1,000-claim threshold:
    - HI Kaiser (0 claims)
    - UT Imperial Health Plan of the Southwest (840 claims)
  - Rate withheld: **FL Capital Health Plan (66966).** Its counts imply a 96.2% in-network denial rate, against 6.5% in 2024. This is almost certainly a reporting error; the counts are kept as published.
- **2024 (28 rows).**
  - New to the exchange (N/A):
    - AL Oscar Insurance Company
    - AZ Antidote Health Plan of Arizona
    - FL Centene Venture Company Florida
    - FL Cigna HealthCare of Florida
    - FL Community Care Network
    - FL Oscar HMO of Florida
    - FL Simply/Wellpoint Florida
    - IA Avera Health Plans
    - IA Iowa Total Care
    - IA UnitedHealthcare Plan of the River Valley
    - IN Coordinated Care Indiana
    - IN UnitedHealthcare Insurance Company
    - LA AmeriHealth Caritas Louisiana
    - MI HAP CareSource
    - MS Oscar Health Plan
    - NE Celtic Insurance Company
    - NE UnitedHealthcare Insurance Company
    - NH Boston Medical Center Health Plan
    - OH Antidote Health Plan of Ohio
    - SC InStil Health
    - TN Alliant Health Plans
    - TX Community Health Choice Texas
    - TX Harbor Health
    - TX UnitedHealthcare Benefits of Texas
    - TX Wellpoint Insurance Company
    - WY UnitedHealthcare Insurance Company
  - Under the 1,000-claim threshold:
    - MT PacificSource (41 claims)
    - UT Imperial Health Plan of the Southwest (261 claims)
- **Other blanks:**
  - Internal and external appeal cells are blank wherever CMS suppressed a count under 10. That covers 54 of 152 (2025) and 85 of 185 (2024) external_appeals_filed cells; `notes` says which.
  - `internal_overturn_rate` is blank when either appeal count is suppressed.
- **Rates that are odd but look plausible:**
  - AZ Imperial Insurance Companies 2025: 50.1% in-network denial rate on 8,920 claims (33% in 2024).
  - Sanford (ND and SD) and Avera (SD): 2.5–3.5% denial rates with internal appeal overturn rates around 70%.
  - These rows are kept as published.

## Caveats

- **Marketplace plans only.** The data cover HealthCare.gov individual-market QHPs in FFE, state-performing-plan-management and SBE-FP states. Employer plans, Medicare, Medicaid and fully state-run exchanges (for example CA, NY, PA, NJ, IL from 2026, GA from 2025) are not included.
- **Issuers that left are missing.** An issuer that has left the marketplace by the PUF plan year is not in the file.
- **Self-reported.** CMS's disclaimer says the data are reported by the issuers themselves and "not necessarily indicative of issuer strength or plan quality".
- **What "denied" means.** It counts claims with a date of service in the year that were denied in that year, for any reason. That includes administrative reasons, duplicates, member not covered, missing referral or prior authorization, exclusions and medical necessity.
  - The data reflect the final adjudication status: a claim denied and later paid is not counted as denied, per KFF.
  - Resubmitted claims are reported separately and not used here.
  - A denied claim is not the same as a denied service, and many denials are routine billing rejections.
- **Appeals.** Appeal counts are at the issuer level. Overturned includes appeals overturned in whole or in part.

## National totals (all rows with data; scripts/totals.py)

| | 2024 claims | 2025 claims |
|---|---|---|
| In-network claims | 451,249,792 | 533,960,787 |
| In-network denied | 84,502,749 | 83,907,852 |
| In-network denial rate (pooled) | 18.73% | 15.71% (15.64% excluding Capital Health Plan) |
| Unweighted mean of issuer rates | 18.70% (n=157) | 17.54% (n=133) |
| Out-of-network denial rate | 37.10% | 32.65% |
| All-claims denial rate | 20.37% | 17.25% |
| Internal appeals filed | 263,021 | 241,596 (claims appeals only) |
| Internal appeals ÷ in-network denials | 0.31% | 0.29% |
| Internal appeals ÷ all denials | 0.26% | 0.24% |
| Internal appeals overturned | 85,807 (32.6%) | 64,647 (26.8%) |
| External appeals filed | 5,881 | 4,918 |
| External appeals overturned | 1,929 | 1,092 |

For 2025, pre-service requests, reported for the first time, add these totals:

- 12,079,025 requests received.
- 1,250,441 requests denied.
- 85,421 internal appeals filed, of which 33,215 were overturned.
- 2,488 external appeals filed.

All totals treat suppressed values as 0, as KFF does.

### Cross-check against KFF (2024)

Source: https://www.kff.org/affordable-care-act/claims-denials-and-appeals-in-aca-marketplace-plans-in-2024/

| KFF figure | My figure | Result |
|---|---|---|
| About 451M in-network claims, about 85M denied, "19%" | 451.2M, 84.5M, 18.7% | Matches |
| "Fewer than 1%" of denials appealed; at least 262,982 appealed | 262,982 among insurers with ≥1,000 claims; 263,021 for all issuers | Matches |
| External appeals at least 5,881 | 5,881 | Matches |
| 157 insurers | 157 issuer-state rows with a rate | Matches |
| Out-of-network denial rate 37%; all claims 20% | 37.1%; 20.4% | Matches |
| 165,863 internal appeals upheld (66%) | 177,175 (filed minus overturned) | Does not match exactly |

The upheld figure is the one real difference. KFF probably computed it only where neither count was suppressed. Treat 66% upheld (KFF) versus 67.4% (filed minus overturned) as consistent within the effect of suppression.

The 2025 claims data (PY2027 PUF, posted October 2026) are newer than any KFF analysis I found, so they have no outside check.
