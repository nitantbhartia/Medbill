# insurer_appeal_contacts.json

Member appeal contacts for the insurers on /insurance-denials/, keyed by the page slug. All values were checked on 2026-12-18.
They are shown on the web pages only. Nothing that mails or faxes an appeal reads this file (a test enforces that); the app
sends only to the address or fax printed on the person's own denial letter.

## Rules

- A value is listed only if it was read on the insurer's own domain (or Florida Blue's parent, guidewell.com), on a member page
  or member plan document, and `source` names that page. Each entry's `domains` lists the hosts its sources may use.
- Every listed fax, phone and address number was fetched a second time from `source` and matched digit for digit.
- Provider appeal addresses and faxes, civil-rights grievance contacts, complaint-only contacts and search-result snippets are
  never used.
- Pages blocked by robots.txt or refusing automated fetches were not used, and the block was not worked around.
- When two of an insurer's own documents disagree, the value is left out.
- An insurer with no `contacts` (or no entry) shows the "check your denial letter" fallback; `note` says what the insurer
  itself tells members, when it says something.

## Left out, worth a manual check

- **Oscar**: the 2027 evidence of coverage PDFs (P.O. Box 52146, Phoenix; fax (888) 977-2062) are on a CloudFront host, not
  hioscar.com, and its robots.txt disallows fetching. TX documents disagree on the fax ((855) vs (888) 977-2062).
- **UnitedHealthcare**: uhc.com refuses automated fetches; memberforms.uhc.com disallows them in robots.txt. The exchange
  appeals P.O. Box seen in search is on uhcprovider.com (provider-facing).
- **Arkansas Blue Cross, USAble HMO (Octave), Blue Cross Blue Shield of Arizona, Antidote**: their appeal forms are on
  third-party file hosts (contentstack.io, sitecorecloud.io, storage.googleapis.com). Arkansas's individual certificate uses
  a street address while its form uses P.O. Box 2181.
- **Medica, Dean, Security Health, MercyCare, Avera, Health First, Wellmark's claims page**: sites refused automated fetches.
- **Alliant**: robots.txt disallows PDFs. **Blue Cross NC 2027 booklet, BCBS South Carolina policy**: paths disallowed.
- **Harvard Pilgrim**: only a 2024 sample employer handbook was found. **QualChoice**: the 2026 form doesn't cover individual
  plans, so only its employer entry is listed.
- **Conflicts**: Ambetter Florida fax (web page vs 2026 form), Florida Blue HMO P.O. Box, Blue KC ZIP+4, University of Utah
  street address, Imperial and Antidote appeal addresses, AmeriHealth Caritas Next P.O. Boxes by year.
- Highmark's commercial appeal address appears only in its provider manual, so it isn't listed.

## Capital Health Plan

Its contacts were verified, but its insurer page is withheld: its 2025 CMS counts imply a 96.2% denial rate, a likely reporting error (see the 2026 insurer denial report). Add its contacts back if the page returns.
