# state_external_review.json

One row per state plus DC: who runs external review for state-regulated health plans, the deadline to ask, the
expedited and standard decision times, the fee, the request page and a phone number. All values were checked on
2026-12-18. `state_external_review.py` reads it; the pages are /external-review/ and /external-review/{state}/.

## Rules

- Every non-null fact has the URL it was read from in `sources`. Sources are state agency pages, state statutes or
  rules on official legislature or secretary of state sites, CMS and HealthCare.gov. No law firm, news or nonprofit pages.
- Blocked sites (403, bot challenge, 429) were not bypassed. Where an agency page was blocked, the state statute or
  rule was used instead, or the fact was left null.
- A null fact means "not confirmed". The page then shows the federal rule (4 months, 72 hours, 45 days, a fee of
  $25 at most; HealthCare.gov and 45 CFR 147.136) and says to check with the state.
- Null `phone` and `request_url` fall back to `state_help.csv` (the regulator's consumer line and pages).
- Federal or state process comes from `state_help.csv`, which follows CMS's list at
  https://www.cms.gov/cciio/resources/files/external_appeals (AL, FL, GA, TX and WI use the federal process).
- `longer` is true when the state gives clearly more than 4 months to ask.

## Not confirmed (shown with the federal rule)

- **TN:** every fact. tn.gov pages and the Secretary of State's copy of the law returned 403 or timed out.
- **VT:** deadline, expedited and standard times (the statute, 8 V.S.A. 4063, gives no day counts; DFR pages blocked).
- **MO:** deadline. The 2012 printing of 20 CSR 100-5.010 lets people file a grievance "at any time"; the page says so
  in a note but still shows 4 months, the safer figure.
- **Fee:** AZ, LA, MD, MI, MN, MO, MS, MT, NE, NH, TN, UT. Official pages and statutes there don't mention a fee.

## Doubts to recheck in a normal browser

- **KY:** KRS 304.17A-623 (effective July 15, 2026) and 806 KAR 17:290 say 60 days to ask, 24 hours expedited and
  21 days standard; the Department's 2017 consumer guide says 4 months, 72 hours and 45 days. The page shows both
  and tells people to ask within 60 days and call the Department.
- **CA:** facts are for Department of Insurance policies. DMHC (HMOs) pages were blocked, so its own deadline and
  times are not shown; the page points to the DMHC Help Center.
- **AR:** Rule 76 (2011) says 4 months; a search snippet of the Department's FAQ said 60 days (page not reachable).
- **SC:** the statute still says 60 days and 3 business days; the 4 months and 72 hours come from Bulletin 2011-04
  for non-grandfathered plans.
- **WV:** figures are from the 2014 rule (114CSR97); the Commissioner's current form may allow 180 days.
- **DC:** the statute says 45 calendar days, the Ombudsman fact sheet says 45 business days.
- **NJ:** the Department says carriers bear the cost; an older $25 fee was seen only in a search summary.
- **MI:** statute says 120 days, the DIFS form says 127 days. Both are shown.
- **DE:** the regulation text is from the archived code (through 2023).
- **UT:** the request form gives 72 hours / 45 days on one page and "typically 7 / 55 days" on its cover.
- **Times measured from different starts:** several states count decision times from when the reviewer gets the
  case (AZ, CT, HI, ID, NM, NV, PA, WA), so the full wait can be longer. Most page values say so; CT's do not.
- **Request forms returned 200 on 2026-12-18 but their contents were not read:** ID, IL, MD, NE and VA. Of all 109 source URLs, only the NH form (403) and the MO page (429) did not answer; the NH form is not linked, and the MO page is linked only through state_help.csv.
