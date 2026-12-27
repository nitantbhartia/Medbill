# assistance_filings.csv.gz

What 2,759 hospitals reported to the IRS about free and discounted care, one row per hospital page (`hospital` is state/city/slug). Built 2026-12-26.
2,407 of them are among the 2,902 hospitals CMS lists as nonprofit. The rest are listed by CMS as government or for-profit, or have no CMS listing, but appear in a nonprofit's filing.

## Source

IRS Form 990 e-file XML, https://www.irs.gov/charities-non-profits/form-990-series-downloads (index years 2024 to 2026), Schedule H Part V. Each organisation's newest filing, tax year 2023 or later. `ein` and `object_id` identify the filing.

- `free_fpl`, `discount_fpl`: Section B line 13a, the family income limit as a percentage of the federal poverty level. Left out when below 50 or above 1,000, or when the discounted limit isn't above the free one.
- `looks_at`: other things the hospital ticked on line 13 (assets, insurance, residency, medical indigency).
- `policy_url`, `application_url`: line 16, or the one assistance address in the filing's notes. Kept only if it is a page (not a home page or short link) that opened on 2026-12-26 and mentions financial assistance. About a third of the addresses failed or refused an automated check and are left out.

## Matching

A facility is matched only on the same street address, or on the same name with the same city or ZIP. Two hospitals competing for one page, or two filings that disagree, are settled by the closest name and then the newest year, or dropped.
Read by hand: 40 random matches and 40 of the weakest kinds (renamed at the same address, or same name at another address), none wrong. That doesn't prove zero: with 40 random ones the true rate could still be several percent.
12 rows were compared with the raw XML and all agreed.

## Limits

- Filings run a year or more behind. Pages say which tax year and tell people to ask for the current policy.
- Very small returns (under about 40 KB compressed) were not opened. The smallest with a hospital in it was over 45 KB, and only 3 of the last 998 small ones had one.
- Government and for-profit hospitals mostly don't file. Their pages say so.

To refresh: rebuild the file, then change `ASSISTANCE_SOURCE` in `published_data.py` so servers load it again.
