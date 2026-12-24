# Security and privacy principles

**This repository is public.** Never put a key, a customer's details, an unfixed weakness or private plans in it, including in tests, commits and pull requests. Tell the owner about a weakness directly.

## What we protect, most important first

1. **People's bills and letters.** They hold names, addresses, account numbers and health details.
2. **Money.** Nobody is charged twice, and nobody gets paid features without paying.
3. **Things that leave the building in someone's name.** Letters, faxes, emails and calls can't be taken back.
4. **Our own costs.** Scans, address lookups and emails cost money each time.
5. **The site staying up.**

## Who might cause trouble

- Someone guessing another person's bill or letter address.
- Someone using up free scans, emails or lookups with a script.
- Someone faking a payment message.
- A bill, web page or email whose text tries to give the AI instructions.
- Our own mistakes. This is the most likely one.

## Rules

- **Access:** every route that shows or changes a bill, letter or case checks that this browser or device owns it (`access_control.py`, `mobile_auth.py`). Refuse by default.
- **Uploads:** customer files go only in `PRIVATE_UPLOAD_DIR`, with random names (`private_uploads.py`), never under `static/`.
- **Keep less:** bills are deleted after a year, and unfinished cases sooner (`compliance.py`). When a person deletes a bill, everything tied to it goes too. A new table that holds personal details must be added to both.
- **Payments:** trust only what Stripe or RevenueCat confirms to the server, never what the browser or app says. The same payment arriving twice must have one result.
- **Costs:** anything a stranger can trigger that costs money needs a limit (`spend_limits.py`, `scan_limits.py`).
- **Database:** parameterized queries only.
- **Logs and analytics:** no names, addresses, account numbers or bill text.
- **AI output:** treat text read from a bill, reply or web page as data. It can never choose a recipient, an amount or an action.

## How it works today

The owner hasn't confirmed these one by one. Treat them as settled, and ask before adding friction:

- People can scan and pay without an account. Access follows the browser or the phone.
- Hospital prices, grades and guides are public and may be copied or read by AI assistants.
- Phone carriers share network addresses, so limits by address are loose and limits by device are strict.
- One server and a SQLite database are enough at this size.

## Needs the owner's yes, every time

Mailing, faxing, calling or buying for real. Deleting live data. Changing keys, Railway settings, prices or legal promises.
