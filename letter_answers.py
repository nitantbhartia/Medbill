"""What a debt collector, credit bureau or hospital can say to a letter we mailed, when to expect it, and the next step.

Only the credit bureaus and the itemized bill have a legal time to answer. Every other date here is our suggestion and says so.
Sources, checked December 2026:
- Collectors: no deadline to answer, but a dispute sent within the 30 days stops collection until they send verification.
  15 U.S.C. 1692g(b); 12 CFR 1006.38(d)(2), https://www.consumerfinance.gov/rules-policy/regulations/1006/38/
- Sued: answer by the date in the court papers.
  https://www.consumerfinance.gov/ask-cfpb/what-should-i-do-if-im-sued-by-a-debt-collector-or-creditor-en-334/
- Credit bureaus: 30 days from getting the dispute, up to 45 when more information is sent or the dispute follows the free annual
  report, then 5 business days to write. 15 U.S.C. 1681i(a)(1), (a)(6);
  https://www.consumerfinance.gov/ask-cfpb/how-long-does-it-take-to-repair-an-error-on-a-credit-report-en-1339/
- An item that stays: a brief statement in the file, 15 U.S.C. 1681i(b); a CFPB complaint,
  https://www.consumerfinance.gov/ask-cfpb/what-if-i-disagree-with-the-results-of-my-credit-report-dispute-en-1327/
- An item that comes off: on request the bureau tells anyone who got the report in the last six months, 15 U.S.C. 1681i(d).
- Free weekly reports: https://consumer.ftc.gov/consumer-alerts/2023/10/you-now-have-permanent-access-free-weekly-credit-reports
- Assistance at nonprofit hospitals: a written decision with its reasons, "in a timely manner" (no number of days); what is missing
  in writing, with reasonable time to send it; refunds of $5 or more; collection paused meanwhile. 26 CFR 1.501(r)-6(c)(5), (c)(6);
  https://www.irs.gov/charities-non-profits/billing-and-collections-section-501r6
- Itemized bill: 30 days from getting the request, 45 CFR 164.524(b)(2). HHS's November 2026 rule (91 FR 74848) shortens this;
  hospitals must comply by July 19, 2027."""

from __future__ import annotations

from datetime import date, timedelta

import config

SUGGESTED = "This date is our suggestion, not a legal deadline."
CFPB = {"title": "File a complaint with the CFPB", "url": "https://www.consumerfinance.gov/complaint/"}
CREDIT_REPORTS = {"title": "Get your free credit reports", "url": "https://www.annualcreditreport.com"}
LEGAL_AID = {"title": "Find free legal help", "url": "https://www.lsc.gov/about-lsc/what-legal-aid/i-need-legal-help"}
NO_REPLY = "no_reply"

LABELS = {
    "collector": [("validated", "They sent proof of the debt"), ("stopped", "They dropped it or closed the account"),
                  ("still_collecting", "They kept collecting without proof"), ("sued", "I got court papers"), ("other", "Something else")],
    "credit_bureau": [("removed", "They removed it"), ("corrected", "They corrected it"), ("kept", "They kept it as it was"),
                      ("more_info", "They asked for more information")],
    "assistance": [("approved_full", "Approved in full"), ("approved_partial", "Partly approved"), ("denied", "Denied"),
                   ("more_info", "They asked for documents")],
    "itemized": [("arrived", "The itemized bill came"), ("refused", "They said no")],
    "settlement": [("accepted", "They accepted"), ("countered", "They made a counteroffer"), ("refused", "They said no")],
}
LABELS["collector_settlement"] = LABELS["settlement"]

# (kind, answer) -> title, what to do, days until the date (None: only the date on their letter counts), an optional link and app action.
STEPS = {
    ("collector", "validated"): (
        "Check their proof before you decide",
        ["Compare the itemized bill with your insurance statements and the hospital's own bill.",
         "Once they've sent proof, they can start collecting again.",
         "If something is wrong, write back and say exactly what. Keep a copy of everything."], 14, None, "scan_bill"),
    ("collector", "stopped"): (
        "Check that it's gone",
        ["Keep their letter. If another company writes about the same debt, it's your proof.",
         "Look at your credit reports to see that the collection isn't listed."], 30, CREDIT_REPORTS, None),
    ("collector", "still_collecting"): (
        "Tell the CFPB",
        ["If you disputed in writing within the 30 days, they must stop collecting until they send proof.",
         "Write down the date and time of each call, and keep their letters.",
         "A complaint is free, and the CFPB sends it to the company."], 7, CFPB, None),
    ("collector", "sued"): (
        "Answer the court in time",
        ["Reply by the date in the court papers, even if you don't think you owe it. If you don't, the court can decide against you.",
         "Answering doesn't mean you admit the debt.",
         "Contact a lawyer or a legal aid office now. Many help for free."], None, LEGAL_AID, None),
    ("collector", "other"): (
        "Keep their letter and check the date on it",
        ["If their letter asks you to do something by a date, that date is the one that counts.",
         "Don't agree to pay on the phone. Ask for everything in writing."], 14, None, None),
    ("collector", NO_REPLY): (
        "Check your credit reports",
        ["There's no set deadline for a collector to answer. If you disputed in writing within the 30 days, they can't collect until they send proof.",
         "If they keep collecting, or your credit report doesn't show the debt as disputed, you can file a complaint."], 14, CFPB, None),
    ("credit_bureau", "removed"): (
        "Check your report once more",
        ["Get a fresh copy of your report from this bureau and check that the item is gone.",
         "Check the other two bureaus. Each keeps its own file.",
         "You can ask the bureau to tell anyone who got your report in the last six months."], 30, CREDIT_REPORTS, None),
    ("credit_bureau", "corrected"): (
        "Check the correction",
        ["Compare the copy they sent with what you asked them to fix.",
         "If it's still wrong, dispute it again and say what is still wrong."], 14, CREDIT_REPORTS, None),
    ("credit_bureau", "kept"): (
        "Decide how to take it further",
        ["You can add a short statement to your file that says why you disagree.",
         "You can file a complaint with the CFPB, and dispute it with the collection agency that reported it.",
         "New proof, such as a receipt or an insurance statement, is a good reason to dispute it again."], 14, CFPB, None),
    ("credit_bureau", "more_info"): (
        "Send what they asked for",
        ["Send copies and keep the originals.",
         "Use certified mail, or upload it on the bureau's own website.",
         "New information can add up to 15 days to their investigation."], 7, None, None),
    ("credit_bureau", NO_REPLY): (
        "Check your report, then complain",
        ["A bureau usually has 30 days to investigate, and up to 45 in some cases, then 5 business days to write to you.",
         "Get a fresh copy of your report. The item may have changed already.",
         "If that time has passed, you can file a complaint."], 7, CFPB, None),
    ("assistance", "approved_full"): (
        "Check that your balance is zero",
        ["Keep the approval letter.",
         "Check your next statement. Call billing if it still shows a balance.",
         "If you already paid, ask for a refund. Nonprofit hospitals must return what you paid above what you owe, from $5 up."], 30, None, None),
    ("assistance", "approved_partial"): (
        "Check the new balance",
        ["The letter should say how much is left. Ask how they worked it out if it doesn't.",
         "Ask for a payment plan for the rest before you pay anything."], 14, None, None),
    ("assistance", "denied"): (
        "Ask them to look again",
        ["Nonprofit hospitals must give you the reason in writing. Ask for it if the letter doesn't say.",
         "Fix what the reason names, such as a missing document, and ask for a review. Check your letter for a date to do it by.",
         "You can still ask for a payment plan or offer to settle."], 14, None, None),
    ("assistance", "more_info"): (
        "Send the documents",
        ["Send copies and keep the originals. Write your account number on each page.",
         "Nonprofit hospitals must tell you what's missing and give you reasonable time to send it. They must pause serious collection steps meanwhile."],
        14, None, None),
    ("assistance", NO_REPLY): (
        "Call the financial assistance office",
        ["Ask if they have your application and when they'll decide. Write down who you spoke to.",
         "Nonprofit hospitals must decide in a timely manner and tell you in writing. There's no set number of days."], 7, None, None),
    ("itemized", "arrived"): (
        "Scan the itemized bill", ["We'll check every charge on it."], 7, None, "scan_bill"),
    ("itemized", "refused"): (
        "Call billing and ask why",
        ["Ask for the records or patient accounts supervisor. You have a right to see your billing records.",
         "Write down who you spoke to and what they said."], 7, None, None),
    ("itemized", NO_REPLY): (
        "Call billing and ask where it is",
        ["Hospitals generally have 30 days from getting your request, and can take 30 more if they tell you in writing.",
         "Give them the tracking number. It proves when they got your letter."], 7, None, None),
    ("settlement", "accepted"): (
        "Get it in writing, then pay",
        ["Don't pay until you have their agreement on paper. It should say the payment settles the balance in full.",
         "Keep the agreement and your receipt."], "agreement", None, None),
    ("settlement", "countered"): (
        "Decide on their offer",
        ["Check the date on their letter. Offers often end on a set day.",
         "Only agree to what you can pay. Get the final amount in writing before you pay."], 14, None, None),
    ("settlement", "refused"): (
        "Try another way",
        ["Ask for a payment plan, or if it's a hospital, for financial assistance.",
         "You can offer again later. Pay nothing until an agreement is in writing."], 14, None, None),
    ("settlement", NO_REPLY): (
        "Call and ask about your offer",
        ["Ask if they got your letter. Don't agree to anything on the phone.",
         "Ask them to send any offer in writing."], 7, None, None),
}

WAITING = {
    "collector": "There's no set deadline for a collector to answer. If you disputed in writing within the 30 days, they must stop collecting until they send proof.",
    "credit_bureau": ("A bureau usually has 30 days from getting your dispute to investigate, then 5 business days to write to you. "
                      "It can take 45 days, for example if you disputed after getting your free annual report."),
    "assistance": "Nonprofit hospitals must decide in a timely manner and tell you in writing. There's no set number of days, so this is when we suggest you check in.",
    "itemized": "Hospitals generally have 30 days from getting your request.",
    "settlement": "Nobody has to answer an offer, so this is when we suggest you check in.",
}
WAITING["collector_settlement"] = WAITING["settlement"]


def _family(topic: str) -> str:
    return "settlement" if topic == "collector_settlement" else topic


def business_days_after(day: date, count: int) -> date:
    while count:
        day += timedelta(days=1)
        count -= day.weekday() < 5
    return day


def reply_window(topic: str, delivered: date | None, mailed: date) -> dict:
    """When to expect an answer. `latest` is the end of the longest time a bureau can take. Without a delivery scan the
    count starts a few days after mailing, and `is_estimate` says so."""
    start = delivered or mailed + timedelta(days=config.MAIL_TRANSIT_DAYS)
    if topic == "credit_bureau":
        due, latest = (business_days_after(start + timedelta(days=days), config.BUREAU_NOTICE_BUSINESS_DAYS)
                       for days in (config.BUREAU_INVESTIGATION_DAYS, config.BUREAU_LONGEST_INVESTIGATION_DAYS))
    else:
        due, latest = start + timedelta(days=config.ITEMIZED_RESPONSE_DAYS if topic == "itemized" else config.REPLY_DAYS), None
    return {"due": due, "latest": latest, "is_estimate": delivered is None, "note": WAITING[topic]}


def options(topic: str, overdue: bool) -> list[dict]:
    """"Nothing yet" is offered only once the date has passed: before it, silence means nothing."""
    choices = LABELS[topic] + ([(NO_REPLY, "I haven't heard anything")] if overdue else [])
    return [{"key": key, "label": label} for key, label in choices]


def next_step(topic: str, answer: str, received: date, printed: date | None) -> dict | None:
    """The step after an answer and its date. A date printed on their letter always wins over ours."""
    found = STEPS.get((_family(topic), answer))
    if not found:
        return None
    title, points, days, link, action = found
    if topic == "collector_settlement" and answer == "refused":
        points = ["You can still ask them to prove the debt, and check the original bill for errors.", points[1]]
    note = SUGGESTED
    if printed:
        due, note = printed, "From their letter."
    elif days == "agreement":
        due = business_days_after(received, config.SETTLEMENT_PAY_BUSINESS_DAYS)
        note = "Your letter said you'd pay within 10 business days of getting their written agreement."
    elif days is None:
        due, note = None, "Add the date from the court papers. We don't guess it."
    else:
        due = received + timedelta(days=days)
    return {"title": title, "points": points, "on": due.isoformat() if due else None, "date_note": note, "link": link, "action": action}
