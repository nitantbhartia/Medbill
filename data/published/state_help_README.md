# state_help.csv

There are 51 rows: the 50 states plus DC. All values were checked on 2026-12-18.

- `scripts/state_data.py` holds the hand-compiled values.
- `scripts/build_state_help.py` checks the URLs and writes the CSV.
- `url_check.tsv` lists the check status for every complaint and external review URL.

## Sources and method

1. **CMS external review status, for `external_review_process`.** Source: https://www.cms.gov/cciio/resources/files/external_appeals (table updated July 9, 2024; page modified 08/14/2026).
   - CMS lists AL, FL, GA, TX and WI (plus the territories) under "HHS Administered Process/Independent Review Organization Process". These are marked `federal` and use the HealthCare.gov external review URL.
   - The other 45 states and DC are listed as meeting the NAIC-parallel standard, so they are marked `state`. Arizona is parallel from 1/1/2025.
   - No state is marked `mixed`. In the five federal states, insurers use either the HHS process or an accredited IRO they contract with.
   - Texas has its own page for some plans: https://www.tdi.texas.gov/hmo/fileiroreq.html
   - Wisconsin has its own page for some plans: https://oci.wi.gov/Pages/Consumers/PI-203.aspx
   - The app may want to show those two pages as well.
2. **CMS Consumer Assistance Program pages, for `consumer_assistance_program`.** Source: https://www.cms.gov/cciio/resources/consumer-assistance-grants and its per-state pages (`.../consumer-assistance-grants/<st>`, last modified 09/10/2024).
   - CMS says no CAP currently operates with a federal grant. Programs still running are paid for by other means. So no program is strictly "CMS-funded" today.
   - The column holds the program each state page names in its "CAP Resource" line.
   - In 25 states that program is the insurance department itself, marked "(CMS-listed CAP)".
   - The separate programs are in DC, MN, MS, NV, NY, OR, RI and VT.
   - The cell is blank where the state page has no CAP line. CMS's map legend and its per-state pages disagree for a few states (for example FL and IA), so I went by the state pages.
3. **CMS per-state pages for the insurance department's contact block.** These gave the starting regulator name, phone and website.
4. **State regulator websites (.gov or the state's official domain), for:**
   - `regulator_name`
   - `consumer_phone`
   - `complaint_url`
   - `external_review_url`
   - These were looked up by web search and fetching the pages.
5. **NAIC's map** (https://content.naic.org/state-insurance-departments) returns 403 to automated requests, including robots.txt. It was not used, and the block was not bypassed.

URL checks:

- Each URL was fetched with GET, following redirects, with the user agent `BillKarma-research-script/1.0 (data compilation)`.
- Results: 78 URLs returned 200, 13 returned 403 (bot blocking), 2 hit a bot challenge and 2 were unreachable. See `url_check.tsv`.
- The blocked and unreachable URLs were not bypassed. Each comes from search results showing that exact page on the official domain. They are kept, but **they have not been confirmed live**:
  - AK complaint and external review
  - AZ complaint and external review
  - CO complaint
  - KS complaint
  - LA complaint
  - MA complaint and external review
  - ME complaint and external review
  - MN (Commerce) complaint and external review (bot challenge)
  - NH complaint and external review
  - WV complaint and external review (site timed out)
- Before shipping, check these in a normal browser.

## Blank cells (left blank rather than guessed)

**consumer_phone (5 states)**

| State | Why it is blank | Other numbers found |
|---|---|---|
| AR | The department's own site labels 800-852-5494 as **TTY**, although CMS calls it the help line. | Voice line 501-371-2640 |
| AZ | No toll-free number confirmed, and the site is blocked. | CMS lists 602-364-3100; search shows 602-364-2499 |
| DC | DISB has no toll-free line. | DISB 202-727-8000; the Ombudsman's 877-685-6391 is in the CAP column |
| RI | OHIC has no toll-free line. | 401-462-9517 |
| SD | No toll-free line on the site. | 605-773-3563 |

**external_review_url (5 states, all running their own process)**

| State | Why it is blank |
|---|---|
| CO | The site is blocked and no external review page turned up. The DOI brochure "When Your Health Insurance Company Says No" covers it. |
| HI | The old page now redirects to the division home page after a 2026 redesign. |
| MT | CSI has no consumer page; it only publishes an IRO list at https://csimt.gov/approved-independent-review-organizations/ |
| RI | The OHIC site is blocked, and it is unclear which agency handles external appeals. |
| TN | No consumer page; external review goes through the insurer (TCA 56-61). |

**consumer_assistance_program (18 states)**

AK, AL, AZ, CO, FL, HI, IA, ID, IN, LA, ND, NE, OH, SC, SD, UT, WI and WY have no CAP named on CMS's state page.

## Caveats and doubts

- **Phones confirmed only through search snippets or CMS, not on a live page (site blocked):**
  - AK 800-467-8725 (1-800-INSURAK)
  - CO 800-930-3745
  - LA 800-259-5300
  - MA 877-563-4467
  - ME 800-300-5000
  - MN 800-657-3602
  - NH 800-852-3416
  - WV 888-879-9842
- **Toll-free only inside the state:** AK, IA, ID, KY, NE and WI. Out-of-state callers need the local numbers on the regulator's site.
- **Illinois.** CMS lists 866-445-4364, but the department's own contact page shows 866-445-5364 for the consumer hotline.
  - I used the Office of Consumer Health Insurance line, 877-527-9431, as consumer_phone.
  - The external review line is 877-850-4740.
- **Second agencies that matter for health appeals:**
  - **CA:** the Department of Managed Health Care regulates HMOs and most managed-care plans and runs its own Independent Medical Review. Help Center 888-466-2219, https://www.dmhc.ca.gov/FileAComplaint (blocked). Many Californians belong there, not with the Department of Insurance.
  - **MN:** the Department of Health regulates HMOs and has its own complaint and external review process (800-657-3916).
  - **MA:** external review is run by the Health Policy Commission's Office of Patient Protection, not by the Division of Insurance.
  - **DC:** external appeals go through the Health Care Ombudsman (DHCF), and the external review URL points there.
  - **NV:** external review is run by the Office for Consumer Health Assistance.
  - **MD:** the Attorney General's Health Education and Advocacy Unit (877-261-8807) helps with appeals.
- **External review links that are PDFs, not web pages:** KS, KY, LA and OH. LA's PDF is a general consumer guide.
- **Weaker external review links:**
  - IN: a grievance-procedures page; requests go through the insurer.
  - SC: a page written mainly for review organizations and insurers.
  - ND: an external review section on the general health page.
  - WA and WY: requests go to the insurer; the pages explain the process.
- **Online complaint forms on other hosts.** Many states' complaint forms run on NAIC SBS/SOLAR or Sircon. The `complaint_url` is the state's own page that opens the form.
- **Older domains:**
  - AZ's complaint URL is on the older azdfi.gov domain; the agency now uses difi.az.gov.
  - Ohio's main site, insurance.ohio.gov, returned 404 on every page during checking. Ohio's links are the complaint form on gateway.insurance.ohio.gov (200) and a tip-sheet PDF.
- **Scope of state external review.** It covers state-regulated, fully insured plans. Self-funded employer plans (ERISA) use the federal process or an IRO under the plan's own terms. Point those users to the Department of Labor (866-444-3272).
- **CMS pages are old.** CMS's CAP pages were last updated in 2024, and the external review table in July 2024. Both should be rechecked periodically.
