---
name: verify
description: Check a BillKarma website or server change end to end before it is committed, merged or called done. Use for any change to pages, guides, scans, letters, prices, payments, mail or the app's API.
---

# Verify the website and server

Match the checking to the risk. Report what you ran, what you saw, and what you did not check.

| Change | Do |
|---|---|
| Words on a page, one guide | 1 (the matching tests), then 2 for that page |
| Any code | 1, 2 |
| Money, letters, mail, faxes, appeals, sign-in, uploads, deleting data | 1, 2, 3 |
| Before merging (merging publishes the site) | the full test run, once |
| After merging | 4 |

## 1. Tests

```bash
[ -x ~/.venvs/billkarma/bin/python ] || python3.12 -m venv ~/.venvs/billkarma
~/.venvs/billkarma/bin/pip install -q -r requirements-dev.txt
~/.venvs/billkarma/bin/python -m pytest -q tests/test_landing.py     # the files that match the change
~/.venvs/billkarma/bin/python -m pytest -q                           # everything: about 15 minutes, run in the background
```

Never weaken a test to make it pass. Change one only when it asserts something you changed on purpose, and say so.
A change to scanning, findings or reading denial letters must also pass `python scripts/accuracy_gate.py`, which blocks the deploy if accuracy drops.

## 2. Look at it

Start a local copy with an empty database. The blank keys stop it from reaching any paid or outside service.

```bash
GEMINI_API_KEY= STRIPE_SECRET_KEY= LOB_API_KEY= RESEND_API_KEY= DB_PATH="$(mktemp -d)/local.db" ALLOW_TEST_PURCHASES=1 \
  ~/.venvs/billkarma/bin/python -m uvicorn main:app --port 8020
~/.venvs/billkarma/bin/python scripts/check_site.py http://localhost:8020 --sample 3
```

An empty database has no prices, so `/sitemap-procedures.xml: missing or empty` is expected locally. Anything else is a real problem.

Open the changed pages in a browser at phone width (375) and desktop width. Look for:

- one clear next step, and nothing competing with it
- text cut off, overlapping or too pale to read
- every link and button on the changed part going where its words say
- prices matching `config.py`, and words allowed by `reference/PRODUCT_CONTEXT.md`
- every fact on a guide matching a source you opened today

## 3. Try to break it

Go through the whole flow as a customer, with a made-up bill. Then try the likely accidents:

- the same button twice, the same payment twice, Back in the middle, a reload while it waits
- an empty file, a photo of something else, a bill with only a total, a very long bill
- someone else's bill or letter address in the URL: it must be refused
- the outside service being down: the person must be told what happened and never charged twice

Read any changed letter from start to finish. It must be true, promise nothing, and claim to represent nobody.

## 4. After it is live

```bash
~/.venvs/billkarma/bin/python scripts/check_site.py
```

Then open each changed page on billkarma.app and confirm the new version is showing.

## Never, while checking

- Never mail, fax, call or buy for real, and never use a real person's bill.
- Never use, print or list keys, tokens or Railway variables.
- Never delete live data.
