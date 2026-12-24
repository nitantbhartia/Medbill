# Product principles

What BillKarma is for, and how to choose between two ways of building something.
Details live in `reference/POSITIONING.md` (who it's for, what we don't do) and `reference/PRODUCT_CONTEXT.md` (words we use and avoid).

## The job

Get people money back on medical bills, and do as much of the work for them as we can: read the bill, find what looks wrong, write the letter, mail it, and follow up.

## The numbers that matter, in order

1. The share of people who open the app and finish scanning a bill.
2. The share of those who pay.

Prefer work that moves one of these. Say how you'd know it worked.

## What is sold today

`SLIM_LAUNCH` is on, so the website sells one thing: the Bill Check Report (`REPORT_PRICE_CENTS`, the same price as in the app).
The scan and the preview are free. The other products in `reference/POSITIONING.md`, such as the flat-fee written dispute, are built but hidden (`slim_launch.py`).
`config.py` is the only source for prices. Changing a price is the owner's decision.

## Principles

1. **One main action on every screen.** The next step that gets money back is the big button. Everything else is quiet.
2. **Do it for them.** If we can fill it in, look it up or send it, don't ask the person to.
3. **Only say what is true.** No invented statistics, quotes, patients, reviews or results. "Looks wrong" and "worth asking about", never "you don't owe this".
4. **An honest "we found nothing" is a good result.** Never stretch a finding to make a sale.
5. **Never charge twice, never lose a bill.** When payment or scanning fails, say what happened and what to do next.
6. **Plain words.** Short sentences a worried person can follow the first time.
7. **We help, we don't represent.** No legal advice, no promised outcome, no claim to act as someone's agent.

## What to do without asking

Fix small problems found in the area being worked on and mention them. List bigger ones for the owner to choose from.
Ask before changing a price, a legal promise, or what is sold. List every change to a letter for the lawyer.
