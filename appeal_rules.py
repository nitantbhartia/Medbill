"""What an insurance denial means, who has to act on it, and by when.

Pure rules with no database or network, so the app's answer can be checked line by line. Deadlines come from the
federal claims rules: 29 CFR 2560.503-1 (job-based plans), 45 CFR 147.136 (marketplace and individual plans),
42 CFR 422.582 (Medicare Advantage), 42 CFR 405.942 (Original Medicare) and 42 CFR 438.402 (Medicaid managed care).
A deadline printed on the person's own letter wins when it is earlier.
"""

from __future__ import annotations

import re
from datetime import date, timedelta

PLAN_TYPES = {
    "employer": "A job (mine or my family's)",
    "individual": "HealthCare.gov or bought it myself",
    "medicare_advantage": "Medicare Advantage",
    "medicare": "Original Medicare",
    "medicaid": "Medicaid",
    "unknown": "Not sure",
}

TIMINGS = {
    "post_service": "I already had this care",
    "pre_service": "I haven't had it yet",
    "urgent": "I haven't had it, and I need it soon",
}

# Days to ask the plan to look again, counted from the date on the denial.
FILING_DAYS = {"employer": 180, "individual": 180, "medicare_advantage": 65, "medicare": 120, "medicaid": 60, "unknown": 60}
# Days the plan has to decide once it has the appeal.
DECISION_DAYS = {"pre_service": 30, "post_service": 60, "urgent": 3}
# Medicaid managed care decides a standard appeal within 30 days (42 CFR 438.408(b)(2)).
MEDICAID_DECISION_DAYS = 30
# Days after the plan's final no to ask for the next, independent level.
# External review is four months from getting the final no (45 CFR 147.136); 120 days from its date is on the safe side.
# Medicaid: a state may allow as few as 90 days to ask for a hearing (42 CFR 438.408(f)(2)).
NEXT_LEVEL_DAYS = {"employer": 120, "individual": 120, "medicare_advantage": 0, "medicare": 180, "medicaid": 90, "unknown": 120}

NEXT_LEVEL = {
    "employer": ("Independent review", "An independent doctor, not your insurer, decides. Your letter may call it external review. It's free, or $25 at most in some states, and the plan must follow the result."),
    "individual": ("Independent review", "An independent doctor, not your insurer, decides. Your letter may call it external review. It's free, or $25 at most in some states, and the plan must follow the result."),
    "medicare_advantage": ("Independent review", "If your plan still says no, it must send your case to Medicare's independent reviewer itself. Watch for their letter. It may say Independent Review Entity."),
    "medicare": ("Independent review", "Your letter may call it a reconsideration. A Qualified Independent Contractor reviews it. Use the form named in your redetermination letter."),
    "medicaid": ("Independent review", "Your letter may call it a State fair hearing. A hearing officer from your state decides. Your plan's letter says how to ask."),
    "unknown": ("Independent review", "Your plan's final letter must say what the next level is and how to ask for it."),
}

CATEGORIES = {
    # category: (plain title, who acts, explanation)
    "necessity": ("They said it wasn't medically necessary", "you",
                  "Your plan decided the care didn't meet its rules for being needed. Your doctor's records and a letter "
                  "explaining why you needed it are what change these decisions."),
    "prior_auth": ("They said it needed approval first", "you",
                   "Your plan says it should have approved this before you got it. Often the doctor's office asked and the "
                   "plan has no record, or the care couldn't wait. Your appeal asks them to check, and to approve it now."),
    "not_covered": ("They said your plan doesn't cover it", "you",
                    "Your plan says this isn't one of its benefits. Your appeal asks them to show the exact rule, and "
                    "explains why your care fits what the plan does cover."),
    "experimental": ("They called it experimental", "you",
                     "Your plan says this treatment isn't proven. Your doctor can show it's standard care for your condition."),
    "out_of_network": ("They said the provider was out of network", "you",
                       "Your plan paid less, or nothing, because the provider isn't in its network. If it was an emergency, "
                       "or you had no choice of provider at an in-network hospital, federal law limits what you can be charged."),
    "coverage_ended": ("They said you weren't covered on that date", "you",
                       "Your plan says your coverage wasn't active then. If you were covered, your appeal says so and asks them to fix their records."),
    "provider_paperwork": ("This is a paperwork problem, not a no", "provider",
                           "The claim was missing information or had a coding mistake. The provider's office needs to send a corrected claim."),
    "duplicate": ("They think this claim was sent twice", "provider",
                  "Your plan thinks it already got this claim. The provider's office can check and resend it if it was separate care."),
    "timely_filing": ("The provider sent the claim too late", "provider",
                      "The provider missed the plan's deadline for sending the claim. Under most network contracts, that's the provider's loss, not yours."),
    "bundled": ("They said this is part of another charge", "provider",
                "Your plan says this is already covered by its payment for another service on the same claim. An in-network provider usually can't bill you separately for it."),
    "other_coverage": ("They think another plan should pay first", "you",
                       "Your plan thinks you have other insurance that pays first. Call your plan to update your other-coverage details, then ask the provider to resend the claim."),
    "patient_share": ("This isn't a denial", "nobody",
                      "Your plan paid its part. What's left is your share under your plan: your deductible, copay or coinsurance."),
    "other": ("Your claim was denied", "you",
              "Your appeal asks the plan to explain the exact reason and the rule it used, and to look at your claim again."),
}

# Claim adjustment reason codes (the numbers on insurance statements), in our own words. Group codes come before them:
# CO means the provider absorbs it under its contract, PR means it is the patient's share.
CODE_CATEGORY = {
    **dict.fromkeys(["50", "56", "150", "151", "152", "167"], "necessity"),
    **dict.fromkeys(["15", "62", "197", "198"], "prior_auth"),
    **dict.fromkeys(["49", "96", "204", "B1", "35", "119", "A1"], "not_covered"),
    "55": "experimental",
    **dict.fromkeys(["242", "243", "38"], "out_of_network"),
    **dict.fromkeys(["26", "27", "31", "32", "33", "177", "200"], "coverage_ended"),
    **dict.fromkeys(["4", "5", "6", "7", "8", "9", "10", "11", "12", "16", "125", "146", "181", "182", "189", "226", "252"], "provider_paperwork"),
    "18": "duplicate",
    "29": "timely_filing",
    **dict.fromkeys(["97", "234", "B15", "236"], "bundled"),
    **dict.fromkeys(["22", "23"], "other_coverage"),
    **dict.fromkeys(["1", "2", "3", "66", "45", "253"], "patient_share"),
}

# Wording that names a reason even when no code is printed.
WORDING = [
    ("necessity", r"medical(ly)?\s+necess|not\s+necessary|criteria\s+(were\s+)?not\s+met|does\s+not\s+meet\s+(the\s+)?(clinical|medical)"),
    ("prior_auth", r"prior\s+auth|pre-?auth|precert|pre-?certification|referral\s+(was\s+)?(not|required)|authorization\s+(was\s+)?not\s+obtained"),
    ("experimental", r"experimental|investigational"),
    ("out_of_network", r"out[-\s]of[-\s]network|non[-\s]?participating|not\s+in\s+(our|the|your)\s+network"),
    ("not_covered", r"not\s+(a\s+)?covered|excluded|exclusion|benefit\s+maximum|not\s+a\s+benefit"),
    ("coverage_ended", r"coverage\s+(was\s+)?(terminated|ended|not\s+(in\s+)?effect)|not\s+eligible\s+on"),
    ("duplicate", r"duplicate"),
    ("timely_filing", r"timely\s+filing|filed\s+(too\s+)?late|filing\s+limit"),
    ("other_coverage", r"coordination\s+of\s+benefits|other\s+(insurance|coverage)|primary\s+(insurance|carrier)"),
    ("provider_paperwork", r"missing\s+information|incomplete|invalid\s+(code|modifier|diagnosis)|corrected\s+claim|resubmit"),
    ("bundled", r"bundl|included\s+in\s+(the\s+)?(payment|allowance)\s+for\s+another|incidental"),
    ("patient_share", r"deductible|co-?insurance|co-?pay"),
]

CODE = re.compile(r"\b(?:(CO|PR|OA|PI|CR)\s*[-:]?\s*)?([A-Z]?\d{1,3}|B\d{1,2})\b")


def category_for_code(code: str) -> str | None:
    """A code like "CO-50", "PR 2" or "197" as one of our categories."""
    match = CODE.fullmatch(code.strip().upper().replace(" ", "-")) or CODE.search(code.strip().upper())
    return CODE_CATEGORY.get(match.group(2)) if match else None


def classify(codes: list[str], wording: str, payer_paid: float | None, amount_denied: float | None) -> tuple[str, float, str]:
    """The reason category, how sure we are (0 to 1), and what it was based on."""
    found = [(code, category_for_code(code)) for code in codes or []]
    found = [(code, category) for code, category in found if category]
    reasons = [category for _, category in found if category != "patient_share"]
    if reasons:
        # The most serious reason wins: an appealable no comes before paperwork.
        order = list(CATEGORIES)
        category = min(reasons, key=order.index)
        return category, 0.9, ", ".join(code for code, cat in found if cat == category)
    text = " ".join((wording or "").split())
    for category, pattern in WORDING:
        if category == "patient_share":
            continue
        if re.search(pattern, text, re.IGNORECASE):
            return category, 0.75, text[:160]
    if found or re.search(WORDING[-1][1], text, re.IGNORECASE):
        if (payer_paid or 0) > 0 or not amount_denied:
            return "patient_share", 0.8, ", ".join(code for code, _ in found) or text[:160]
    return "other", 0.4, text[:160]


def result_for(category: str, timing: str) -> str:
    """Which of the four answers the person sees: appeal, provider_fix, not_a_denial or urgent."""
    if category == "patient_share":
        return "not_a_denial"
    if timing == "urgent":
        return "urgent"
    if CATEGORIES.get(category, CATEGORIES["other"])[1] == "provider":
        return "provider_fix"
    return "appeal"


def provider_is_responsible(codes: list[str]) -> bool:
    """The statement puts the amount on the provider (group CO) for a paperwork or bundling reason."""
    return any(code.strip().upper().startswith("CO") and category_for_code(code) in ("provider_paperwork", "bundled", "timely_filing", "duplicate")
               for code in codes or [])


def appeal_deadline(plan_type: str, letter_date: date | None, printed: date | None) -> tuple[date | None, str]:
    """Last day to appeal, and why that day."""
    days = FILING_DAYS.get(plan_type, FILING_DAYS["unknown"])
    ours = letter_date + timedelta(days=days) if letter_date else None
    # Not knowing the plan type, we only have a guess to set against what the letter itself says.
    if printed and (not ours or printed <= ours or plan_type not in FILING_DAYS or plan_type == "unknown"):
        return printed, "The date printed on your letter."
    if not ours:
        return None, "Your letter's date is missing, so check the deadline it states."
    why = {
        "employer": f"{days} days from your letter, under federal rules for job-based plans.",
        "individual": f"{days} days from your letter, under federal rules for marketplace and individual plans.",
        "medicare_advantage": f"{days} days from your letter, under Medicare's rules. Your plan must have it by then, so fax it or mail it a week early.",
        "medicare": f"{days} days from your Medicare Summary Notice. Medicare must have it by then, so mail it a week early.",
        "medicaid": f"{days} days from your letter, under federal Medicaid rules. Your state may allow longer.",
        "unknown": f"{days} days from your letter, the shortest common deadline, because we don't know your plan type.",
    }[plan_type if plan_type in FILING_DAYS else "unknown"]
    return ours, why


def final_decision_deadline(plan_type: str, letter_date: date | None, printed: date | None) -> tuple[date | None, str]:
    """The letter is already the plan's final no: the next step is the independent review, not another appeal to the plan."""
    if plan_type == "medicare_advantage":
        return printed, "Your plan must send your case to Medicare's independent reviewer itself. Watch for their letter."
    ours = next_level_deadline(plan_type, letter_date)
    if printed and (not ours or printed <= ours or plan_type == "unknown"):
        return printed, "The date printed on your letter."
    if not ours:
        return None, "Your letter's date is missing, so check the deadline it states."
    what = {"medicaid": "ask for an independent review, called a State fair hearing. Some states allow longer, so check your letter",
            "medicare": "ask for an independent review, called a reconsideration, under Medicare's rules"}.get(plan_type, "ask for an independent review, called external review, under federal rules")
    return ours, f"{NEXT_LEVEL_DAYS.get(plan_type, NEXT_LEVEL_DAYS['unknown'])} days from this final decision to {what}."


def decision_days(timing: str, plan_type: str | None = None) -> int:
    if plan_type == "medicare":
        return DECISION_DAYS["post_service"]  # 60 days however urgent: 42 CFR 405.950(a)
    days = DECISION_DAYS.get(timing, DECISION_DAYS["post_service"])
    return min(days, MEDICAID_DECISION_DAYS) if plan_type == "medicaid" else days


def decision_due(timing: str, sent_on: date | None, plan_type: str | None = None) -> date | None:
    """When the plan must decide, counted from when it got the appeal."""
    if not sent_on:
        return None
    return sent_on + timedelta(days=decision_days(timing, plan_type))


def next_level_deadline(plan_type: str, final_no_on: date | None) -> date | None:
    days = NEXT_LEVEL_DAYS.get(plan_type, NEXT_LEVEL_DAYS["unknown"])
    return final_no_on + timedelta(days=days) if final_no_on and days else None


def strong_case(category: str) -> list[dict]:
    """What makes an appeal for this reason strong. A checklist, never odds."""
    doctor = {"key": "doctor_letter", "title": "A letter from your doctor", "detail": "Why you needed this care, and when"}
    records = {"key": "records", "title": "Your medical records", "detail": "Visit notes, test results, treatments you tried first"}
    rules = {"key": "criteria", "title": "The rule they used", "detail": "Your appeal asks for it. They must send it"}
    plan = {"key": "plan_page", "title": "Your plan's coverage page", "detail": "The page that describes this benefit"}
    return {
        "necessity": [doctor, records, rules],
        "experimental": [doctor, records, rules],
        "prior_auth": [doctor, rules, {"key": "records", "title": "Proof your doctor asked", "detail": "A fax receipt or reference number, if the office has one"}],
        "not_covered": [plan, rules, doctor],
        "out_of_network": [{"key": "records", "title": "Proof it was an emergency, or you had no choice", "detail": "ER records, or the in-network hospital's name"}, rules],
        "coverage_ended": [{"key": "records", "title": "Proof of coverage on that date", "detail": "Your insurance card, a pay stub showing premiums, or an enrollment letter"}, rules],
    }.get(category, [rules, doctor, records])
