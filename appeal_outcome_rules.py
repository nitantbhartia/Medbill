"""What an insurer's answer to an appeal means, by kind of plan: a partial yes, a request for information, and outside review.

Pure rules with no database or network, like appeal_rules.py. Every rule was read at its official source on 2026-12-21:
- Paying part of a claim is a denial of the rest: 29 CFR 2560.503-1(m)(4) for job-based plans, which 45 CFR 147.136(a)(2)(i)
  applies to individual plans; https://www.dol.gov/agencies/ebsa/about-ebsa/our-activities/resource-center/publications/filing-a-claim-for-your-health-benefits
  Medicare Advantage: 42 CFR 422.590(a)(2) and (b)(2), 422.592(a). Medicaid: 42 CFR 438.400(b), 438.408(e)(2). Original Medicare: 42 CFR 405.960.
- Job-based plans may require two appeals (29 CFR 2560.503-1(c)(2)), each decided in half the time ((i)(2)), and the rule sets no
  number of days to file the second (Department of Labor FAQ D-5). Individual plans have one level: 45 CFR 147.136(b)(3)(ii)(G).
  Medicaid plans have one level: 42 CFR 438.402(b).
- Federal external review: 45 CFR 147.136(d) and 29 CFR 2590.715-2719(d), the same text. State external review: 45 CFR 147.136(c)(2).
The sources open at https://www.ecfr.gov/current/title-45/section-147.136 and the same pattern for the others.
"""

from __future__ import annotations

from datetime import date, timedelta

import appeal_rules as rules

FUNDING = {
    "self_funded": "My employer pays the claims itself",
    "insured": "An insurance company pays them",
}
# Plans that may ask for a second appeal before the outside review. "unknown" might be one of them.
TWO_LEVEL_PLANS = ("employer", "unknown")
# Plans whose reviewer the plan itself has to send the case to (42 CFR 422.590(a)(2), (b)(2)).
AUTOMATIC_PLANS = ("medicare_advantage",)

INFO_ITEMS = {
    # key: (what the person sees, how the cover letter names it, the kind of page it is filed under)
    "records": ("Medical records or visit notes", "Medical records", "records"),
    "doctor_letter": ("A letter from my doctor", "A letter from my doctor", "doctor_letter"),
    "itemized_bill": ("An itemized bill", "An itemized bill", "requested"),
    "test_results": ("Test or lab results", "Test results", "records"),
    "prior_auth": ("A referral or approval number", "A referral or approval record", "requested"),
    "other_insurance": ("Details of other insurance", "Details of my other insurance", "requested"),
    "accident": ("Details of an accident or injury", "Details of the accident or injury", "requested"),
    "form": ("A form they sent me to sign", "The form you sent me", "requested"),
}
MAX_CUSTOM_ITEMS = 5

REVIEW_STATUSES = ("accepted", "refused", "won", "partly", "lost")
REFUSALS = {
    "incomplete": "Something was missing",
    "not_finished": "They say I have to finish the plan's own appeals first",
    "not_eligible": "They say this kind of decision can't go to independent review",
    "late": "They say I asked too late",
    "unsure": "I'm not sure",
}
OUTCOME = {"won": "The reviewer agreed with you", "partly": "The reviewer agreed with part of it", "lost": "The reviewer agreed with your plan"}

EBSA_PHONE = "1-866-444-3272"  # on the Department of Labor page named above
EBSA_URL = "https://www.dol.gov/agencies/ebsa"
MEDICARE_URL = "https://www.medicare.gov/providers-services/claims-appeals-complaints/appeals"
MEDICARE_PHONE = "1-800-633-4227"  # 1-800-MEDICARE
LEGAL_AID_URL = "https://www.lsc.gov/about-lsc/what-legal-aid/i-need-legal-help"
FEDERAL_REVIEW_URL = "https://www.healthcare.gov/appeal-insurance-company-decision/external-review/"

# A state whose own law gives less than the usual four months: the earlier date is the safe one to show.
# Kentucky: KRS 304.17A-623, 60 days; see data/published/state_external_review_README.md.
SHORTER_STATE_DAYS = {"KY": 60}
# 42 CFR 422.602(b) and 405.1002(a): 60 days after getting the notice. Counted from its date, to be safe.
MEDICARE_HEARING_DAYS = 60
# 45 CFR 147.136(c)(2)(xii) and (d)(2)(iii)(B)(6); 422.590 and the CMS reviewer's own limits (30 and 60 days);
# 42 CFR 405.970(a). Urgent: 72 hours, 45 CFR 147.136(d)(3)(iv).
REVIEW_DAYS = {"employer": 45, "individual": 45, "unknown": 45, "medicare": 60}
# 42 CFR 438.408(c), 422.590(f) and 405.946(b): the plan may take up to 14 more days when information is still coming.
EXTRA_INFO_DAYS = 14


def plan_kind(plan_type: str | None, funding: str | None) -> str:
    """self_funded, insured, individual, medicare_advantage, medicare, medicaid, employer (we don't know who pays) or unknown."""
    if plan_type == "employer" and funding in FUNDING:
        return funding
    return plan_type if plan_type in rules.PLAN_TYPES else "unknown"


def may_have_second_appeal(plan_type: str | None, level: int) -> bool:
    return plan_type in TWO_LEVEL_PLANS and level < 2


def route(plan_type: str | None, another_appeal: str | None, level: int) -> str:
    """Where the part they refused goes next: back to the plan, to the outside reviewer, or there by itself."""
    if plan_type in AUTOMATIC_PLANS:
        return "automatic"
    if another_appeal == "yes" and may_have_second_appeal(plan_type, level):
        return "internal"
    return "external"


def partial_meaning(plan_type: str | None) -> str:
    """Whether the rest can still be contested, in one plain answer."""
    return {
        "employer": "Yes, you can still contest the rest. When a job-based plan pays less than all of a claim, federal rules treat what it didn't pay as a denial.",
        "individual": "Yes, you can still contest the rest. Federal rules treat the part your plan didn't pay as a denial.",
        "medicare_advantage": "Yes, the rest is still open. When a Medicare plan says no to any part, it must send that part to Medicare's independent reviewer itself.",
        "medicare": "Yes. If you're not satisfied with any part of the decision, you can ask for an independent review, called a reconsideration.",
        "medicaid": "Yes, you can still contest the rest. When a Medicaid plan doesn't fully decide for you, you can ask your state for an independent review, called a State fair hearing.",
    }.get(plan_type or "", "Usually, yes. Most plans have to treat the part they didn't approve as a denial. Your letter must say how to contest it.")


SHARE_NOTE = "If what's left is only your deductible, copay or coinsurance, that's your share under your plan. You can still ask them to check the math."


def next_deadline(plan_type: str, level_route: str, decided: date | None, printed: date | None,
                  state: str | None = None, funding: str | None = None) -> tuple[date | None, str]:
    """The last day for the next step, and why. The date printed on the letter always wins."""
    if printed:
        return printed, "The date printed on your letter."
    if level_route == "automatic":
        return None, "You don't have to ask. Your plan must send your case to Medicare's independent reviewer. Watch for the letter that says it did."
    if level_route == "internal":
        return None, "Plans set their own time limit for a second appeal, and it can be shorter than the first one. Find the date in your letter and add it here."
    days = rules.NEXT_LEVEL_DAYS.get(plan_type, rules.NEXT_LEVEL_DAYS["unknown"])
    short = SHORTER_STATE_DAYS.get((state or "").upper())
    if short and (plan_type == "individual" or (plan_type == "employer" and funding != "self_funded")):
        days = min(days, short)
    if not decided:
        return None, "Your letter must say how long you have. Add its date here."
    why = {
        "medicaid": f"{days} days from their decision, the shortest time a state may give. Your letter may allow longer.",
        "medicare": f"{days} days from their decision, under Medicare's rules.",
        "unknown": f"{days} days from their decision, the usual limit. We don't know your plan type, so check your letter.",
    }.get(plan_type, f"{days} days from their decision. Most plans allow about four months; your letter wins if it gives another date.")
    if short and days == short:
        why = f"{days} days from their decision, the time {state.upper()} law gives. Your letter wins if it gives another date."
    return decided + timedelta(days=days), why


def second_appeal_days(timing: str) -> int:
    """29 CFR 2560.503-1(i)(2): a plan with two appeals has half the time for each. Urgent stays 72 hours."""
    return {"urgent": 3, "pre_service": 15}.get(timing, 30)


def clock_note(plan_type: str | None, timing: str) -> str | None:
    """What their question does to the date they must decide by."""
    if plan_type in ("employer", "individual"):
        # Department of Labor FAQ C-5: on appeal, the plan can't extend the time by itself; the person can agree to it.
        return "Asking you for information usually doesn't give them longer to decide your appeal. They need your OK to take more time."
    if plan_type == "medicaid" or (plan_type == "medicare_advantage" and timing != "post_service"):
        return "They can take up to 14 more days in some cases, and they must tell you why in writing."
    if plan_type == "medicare":
        return "Each time you send more, Medicare gets up to 14 more days to decide."
    return None


def extra_days(plan_type: str | None, timing: str) -> int:
    if plan_type in ("medicaid", "medicare") or (plan_type == "medicare_advantage" and timing != "post_service"):
        return EXTRA_INFO_DAYS
    return 0


# ---------------------------------------------------------------- outside review


def add_business_days(day: date, count: int) -> date:
    while count:
        day += timedelta(days=1)
        count -= day.weekday() < 5
    return day


def acceptance_due(kind: str, asked: date | None) -> date | None:
    """Federal process: the plan checks a request in five business days and writes to the person within one more
    (45 CFR 147.136(d)(2)(ii)). Only self-funded plans surely use it; states have their own steps."""
    return add_business_days(asked, 6) if asked and kind == "self_funded" else None


def review_due(plan_type: str, timing: str, start: date | None) -> date | None:
    """About when the outside decision is due, counted from the day they took the case (or were asked)."""
    if not start or plan_type == "medicaid":
        return None  # a hearing's time counts from the first appeal and has exceptions (42 CFR 431.244(f))
    if plan_type == "medicare_advantage":  # https://www.cms.gov/medicare/appeals-grievances/managed-care/review-part-c-independent-entitiy
        return start + timedelta(days={"urgent": 3, "pre_service": 30}.get(timing, 60))
    return start + timedelta(days=REVIEW_DAYS.get(plan_type, 45))


def review_facts(kind: str) -> dict:
    """Who decides, how long it takes and what the decision does, for one kind of plan."""
    federal = {
        "who": "An independent review organization your plan hires. It must not be paid more for siding with the plan.",
        "how": "Ask the plan in writing. It must check your request and hand your file to the reviewer.",
        "accepted": "The reviewer has your case and looks at it fresh. You have about 10 business days from their notice to send anything new.",
        "time": "Usually within 45 days after the reviewer gets your request, or 72 hours if it's urgent.",
        "binding": "Your plan has to follow the decision.",
    }
    state = {
        "who": "An independent reviewer chosen through your state's process, or the federal one if your state uses it.",
        "how": "Your denial letter says where to send the request: your state's office or your insurer.",
        "accepted": "The reviewer has your case. The notice says how many days you have to send anything new.",
        "time": "Usually within 45 days after the reviewer gets your request, or 72 hours if it's urgent. Some states are faster.",
        "binding": "Your insurer has to follow the decision.",
    }
    return {
        "self_funded": federal,
        "insured": state,
        "individual": state,
        "employer": {**federal,
                     "who": "An independent reviewer, not your insurer. If your employer pays claims itself, the plan hires one under federal rules. If it buys insurance, your state's process usually applies.",
                     "how": "Your denial letter says where to send the request. HR can tell you who pays the claims.",
                     "accepted": "The reviewer has your case. The notice says how many days you have to send anything new."},
        "medicare_advantage": {
            "who": "Medicare's Independent Review Entity. It doesn't work for your plan.",
            "how": "Your plan must send the case itself. You'll get a letter saying it did, with how to send more information.",
            "accepted": "The reviewer has your case. Send anything new right away; their letter says where.",
            "time": "Usually within 60 days for care you already had, 30 days for care you haven't had, or 72 hours if it's urgent.",
            "binding": "Your plan has to follow the decision.",
        },
        "medicare": {
            "who": "A Qualified Independent Contractor. It took no part in the first decision.",
            "how": "Use the form or address in your redetermination notice. They must have it by the deadline.",
            "accepted": "The reviewer has your case. Send anything new right away.",
            "time": "Usually within 60 days.",
            "binding": "Medicare follows the decision unless someone appeals it.",
        },
        "medicaid": {
            "who": "A hearing officer from your state. Some states also offer an independent medical review.",
            "how": "Your plan's letter says how to ask. If your care is being cut, ask right away if it can continue until the hearing.",
            "accepted": "You'll get a hearing date. You can bring papers and people, and see your file first.",
            "time": "Ordinarily within 90 days, not counting the days you took to ask for the hearing.",
            "binding": "Your plan has to follow the decision.",
        },
    }.get(kind, {
        "who": "An independent reviewer, not your insurer.",
        "how": "Your plan's letter must say how to ask.",
        "accepted": "The reviewer has your case. The notice says how many days you have to send anything new.",
        "time": "Often within 45 days, or 72 hours if it's urgent. Your letter gives the time for your plan.",
        "binding": "Most plans have to follow the decision.",
    })


# Reasons where an outside review may not apply under the federal process: it covers medical judgment, surprise-bill
# protections and cancelled coverage, not whether the person was enrolled (45 CFR 147.136(d)(1)(i)).
MAY_NOT_QUALIFY = ("coverage_ended", "other_coverage", "not_covered", "timely_filing", "duplicate", "provider_paperwork", "bundled")


def eligibility_note(kind: str, category: str) -> str | None:
    if kind in ("medicare_advantage", "medicare", "medicaid") or category not in MAY_NOT_QUALIFY:
        return None
    return ("Independent review usually covers medical decisions, surprise bills and canceled coverage. A decision about your plan's rules "
            "or enrollment may not qualify. You can still ask: if they turn it down, they must say why.")


def refusal_meaning(kind: str, reason: str | None) -> str:
    if kind == "medicare_advantage":
        return ("A dismissal isn't a decision about your care. The notice must give the reason and say how to ask them to reopen it, "
                "or how to ask for a hearing.")
    if kind in ("medicare", "medicaid"):
        return "This isn't a decision about your care. The notice must give the reason and what you can do about it."
    return {
        "incomplete": "They didn't decide against you. Their notice says what's missing. Send it before your original deadline; under the "
                      "federal process you get at least 48 hours after the notice, even if that date has passed.",
        "not_finished": "They didn't decide against you. Finish the plan's own appeal, then ask again. You may not have to if your plan "
                        "broke its own appeal rules or missed its deadline, so ask about that.",
        "late": "They didn't decide your case. If their letter reached you late, or you have proof of when you asked, send it and ask them to look again.",
        "not_eligible": "They didn't decide whether your care should be covered, only that this kind of decision isn't theirs. The people below can check if that's right.",
    }.get(reason or "", "They didn't decide whether your care should be covered. Their notice must say why they turned it down.")


def won_next(kind: str, timing: str, partly: bool = False) -> str:
    """What the plan has to do after a decision for the person."""
    part = "the part they agreed with" if partly else "your claim"
    if kind == "medicare_advantage":  # 42 CFR 422.618(b)
        return (f"Your plan must pay {part} within 30 days of hearing from the reviewer." if timing == "post_service"
                else "Your plan must approve the care within 72 hours of hearing from the reviewer, or provide it within 14 days.")
    if kind == "medicaid":  # 42 CFR 438.424
        return ("Your plan or the state must pay for care you got while the appeal was open, under your state's rules." if timing == "post_service"
                else "Your plan must approve the care within 72 hours of hearing about the decision.")
    if kind == "medicare":
        return "The reviewer's notice says what Medicare does next. Keep it, and call Medicare if nothing happens in a few weeks."
    if kind == "unknown":
        return f"Ask your plan in writing when it will pay or approve {part}, and keep the reviewer's letter."
    return f"Your plan must now pay or approve {part} without delay. If nothing happens in a few weeks, send them a copy of the reviewer's letter."


def options_after_no(kind: str, decided: date | None, state_help: dict | None, printed: date | None = None) -> list[dict]:
    """Honest choices once the outside reviewer said no. Each: key, title, detail, by (a date or None), url, phone."""
    options: list[dict] = []

    def add(key, title, detail, by=None, url=None, phone=None):
        options.append({"key": key, "title": title, "detail": detail, "by": by.isoformat() if by else None, "url": url, "phone": phone})

    if kind in ("medicare_advantage", "medicare"):
        # The $200 minimum for 2026 and 2027: https://www.medicare.gov/providers-services/claims-appeals-complaints/appeals/medicare-health-plans
        by = printed or (decided + timedelta(days=MEDICARE_HEARING_DAYS) if decided else None)
        add("hearing", "Ask for a Medicare hearing", "The next level is a hearing with the Office of Medicare Hearings and Appeals. You usually have 60 days "
            "from the decision, and at least $200 must be in dispute. The notice says where to send it.", by, MEDICARE_URL, MEDICARE_PHONE)
    elif kind == "medicaid":
        add("hearing", "Check your hearing decision for the next step", "It must tell you if you can ask for another hearing or have a court look at it, "
            "and time limits can be short.", printed)
    if kind in ("insured", "individual", "employer", "unknown") and state_help and (state_help.get("complaint_url") or state_help.get("phone")):
        detail = "Free. They can check if your insurer followed the rules."
        if kind == "employer":
            detail += " If your employer pays claims itself, the Labor Department is the one to call."
        add("complaint", f"File a complaint with {_the(state_help.get('regulator'), state_help['state'])}", detail, None,
            state_help.get("complaint_url"), state_help.get("phone"))
    if kind in ("self_funded", "employer"):
        add("labor", "Call the Labor Department", "Their benefits advisors help people with job-based plans for free, and can check if your plan followed "
            "the rules.", None, EBSA_URL, EBSA_PHONE)
    add("lawyer", "Talk to a lawyer", "Going to court may still be possible, and the time limit can be short, so ask soon. Legal aid is free if you qualify.",
        None, LEGAL_AID_URL)
    add("bill", "Lower what the provider charges", "Check the provider's bill for mistakes, then ask about financial assistance or a payment plan. "
        "Nonprofit hospitals must have an assistance policy.")
    return options


def refusal_help(kind: str, state_help: dict | None) -> list[dict]:
    """Who can say if a refusal was right."""
    kept = {"complaint", "labor"} if kind not in ("medicare_advantage", "medicare", "medicaid") else set()
    found = [option for option in options_after_no(kind, None, state_help) if option["key"] in kept]
    for option in found:
        option["title"] = option["title"].replace("File a complaint with", "Ask")
        option["detail"] = "They can tell you if the reason they gave is right, and what to do next."
    if kind in ("medicare_advantage", "medicare"):
        found.append({"key": "medicare", "title": "Call Medicare", "detail": "They can explain the notice and your next step.", "by": None,
                      "url": MEDICARE_URL, "phone": MEDICARE_PHONE})
    return found


def _the(regulator: str | None, state: str) -> str:
    return f"the {regulator}" if regulator else f"{state}'s insurance department"
