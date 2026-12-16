"""BillKarma's grades for how well state law protects patients from hospital bills.

Each state is described by facts checked in December 2026. Points come only from the tiers below,
so two states with the same facts always get the same grade.
"""

from __future__ import annotations

from debt_limits import STATE_NAMES, ordinary_bill_years
from state_rights import NO_MEDICAID_EXPANSION

CHECKED_ON_TEXT = "December 15, 2026"

# Each category lists (tier key, points, plain-language test), best tier first.
MEDICAID_TIERS = [
    ("adopted", 20, "The state adopted the Medicaid expansion."),
    ("not_adopted", 0, "The state did not adopt it."),
]
SURPRISE_TIERS = [
    ("both", 25, "State law limits what out-of-network providers can bill you for emergency care and for care at in-network facilities."),
    ("one", 15, "State law fully covers only one of those two."),
    ("narrow", 5, "State law covers only ambulance bills, requires a notice or consent, offers a dispute process, or covers only some insurers or the providers they pay."),
    ("none", 0, "We found no state law that limits provider bills. Federal law still applies."),
]
CHARITY_TIERS = [
    ("full", 25, "The law requires free care up to at least 200% of the poverty level and discounts up to at least 300%."),
    ("strong", 18, "The law requires one of those two, but not both."),
    ("some", 10, "The law requires some free care, discounts or capped charges, with lower or no stated income levels, or only at some hospitals."),
    ("process", 4, "The law requires only a policy, a notice or screening."),
    ("none", 0, "We found no state requirement. Federal rules for nonprofit hospitals still apply."),
]
TIME_TIERS = [
    ("short", 15, "3 years or less to sue over an ordinary hospital bill."),
    ("medium", 10, "4 or 5 years."),
    ("long", 5, "6 years."),
    ("longest", 0, "More than 6 years."),
]
WAGE_TIERS = [
    ("barred", 15, "Hospitals cannot take wages for medical debt."),
    ("barred_for_group", 11, "Barred for everyone up to at least 200% of the poverty level, or for heads of family. Allowed for others."),
    ("low_cap", 7, "Allowed, but capped clearly below the federal limit of 25% of take-home pay."),
    ("extra", 3, "The 25% cap applies, but state law protects more pay for some or all workers."),
    ("federal", 0, "Same as the federal limit."),
]
CATEGORIES = {
    "medicaid": ("Medicaid expansion", 20, MEDICAID_TIERS),
    "surprise": ("Surprise billing law beyond federal law", 25, SURPRISE_TIERS),
    "charity": ("Hospital aid required by law", 25, CHARITY_TIERS),
    "time": ("Time limit to sue", 15, TIME_TIERS),
    "wages": ("Wage garnishment for medical debt", 15, WAGE_TIERS),
}
# Lowest score for each letter.
CUTOFFS = [("A", 85), ("B", 70), ("C", 55), ("D", 40), ("F", 0)]

SURPRISE = {
    "both": "CA CO CT DE FL GA IL ME MI MN NH NJ NM NY OH OR TX VA WA",
    "one": "IN MD MO NE NV",
    "narrow": "AL AR AZ KS LA MA MS MT ND OK TN UT",
    "none": "AK DC HI IA ID KY NC PA RI SC SD WI WY",
}
WAGES = {
    "barred": "DE ME NC NY PA RI SC TX",
    "barred_for_group": "DC FL NJ NM",
    "low_cap": "AZ CA CO HI IA IL MA NH SD WA WI WV",
    "extra": "AK CT MD MN MO MS ND NE NV OR VA VT",
    "federal": "AL AR GA ID IN KS KY LA MI MT OH OK TN UT WY",
}
# Percent of the poverty level: (free care required up to, discounts required up to)
CHARITY_LEVELS = {
    "CA": (0, 400), "DC": (200, 500), "IL": (200, 600), "MA": (150, 300), "MD": (200, 500), "ME": (200, 200),
    "NJ": (200, 300), "NY": (200, 400), "OK": (0, 300), "OR": (200, 400), "RI": (200, 300), "VT": (250, 400),
    "WA": (200, 300),
}
CHARITY_SOME = set("CO CT DE GA MN NV OH TN TX".split())
CHARITY_PROCESS = set("FL IN MT NC NM VA".split())

AMBULANCE_UNCONFIRMED = (
    "Other sites report a state rule on ambulance bills. We could not find it in state law, and it would change the grade."
)
NOT_GRADED = {"VT": AMBULANCE_UNCONFIRMED, "WV": AMBULANCE_UNCONFIRMED}

# How the tiers were read where a state's facts did not fit neatly. Shown on the map page.
JUDGMENT_CALLS = [
    "Rules that only limit what an insurer charges or pays, and not what a provider bills, score 0 for surprise billing.",
    "Maryland gets 15 for surprise billing. HMO members are fully covered, but PPO members only in part.",
    "Hospital aid counts only if the law requires it. North Carolina's larger aid program is voluntary, so it does not count.",
    "Where the time limit depends on the bill, we use the one for a hospital bill with no signed contract. "
    "If that is still unclear, we use the longer one.",
    "Yearly caps on wage garnishment in Iowa, and New Hampshire's rule that only wages already earned can be taken, count as a lower cap.",
]

EXTRA_SOURCES = [
    ("Connecticut: hospital charges for uninsured patients (19a-673)", "https://www.cga.ct.gov/current/pub/chap_368z.htm"),
    ("D.C.: emergency care coverage (31-2802)", "https://code.dccouncil.gov/us/dc/council/code/sections/31-2802"),
    ("Kansas: provider charges for service corporation members (40-2,117)", "https://ksrevisor.gov/statutes/chapters/ch40/040_002_0117.html"),
    ("Kentucky: emergency care coverage (304.17A-580)", "https://apps.legislature.ky.gov/law/statutes/statute.aspx?id=49557"),
    ("Minnesota: hospital charges for uninsured patients (144.589)", "https://www.revisor.mn.gov/statutes/cite/144.589"),
    ("North Carolina: emergency care coverage (58-3-190)", "https://www.ncleg.gov/EnactedLegislation/Statutes/PDF/BySection/Chapter_58/GS_58-3-190.pdf"),
    ("Oklahoma: out-of-network ambulances (36-6050.3)", "https://www.oklegislature.gov/OK_Statutes/CompleteTitles/os36.pdf"),
    ("Pennsylvania: emergency services (section 2116)", "https://www.palegis.us/WU01/LI/LI/US/PDF/1921/0/0284..PDF"),
    ("Texas: surprise bills, Department of Insurance", "https://www.tdi.texas.gov/tips/texas-protects-consumers-from-surprise-medical-bills.html"),
    ("Utah: ground ambulance rates and billing (HB 301, 2025)", "https://le.utah.gov/Session/2025/bills/enrolled/HB0301.pdf"),
]


def _tier_by_state(groups: dict[str, str]) -> dict[str, str]:
    return {code: tier for tier, codes in groups.items() for code in codes.split()}


SURPRISE_BY_STATE = _tier_by_state(SURPRISE)
WAGES_BY_STATE = _tier_by_state(WAGES)


def charity_tier(code: str) -> str:
    free_to, discount_to = CHARITY_LEVELS.get(code, (0, 0))
    if free_to >= 200 and discount_to >= 300:
        return "full"
    if free_to >= 200 or discount_to >= 300:
        return "strong"
    if code in CHARITY_SOME:
        return "some"
    return "process" if code in CHARITY_PROCESS else "none"


def time_tier(years: int) -> str:
    if years <= 3:
        return "short"
    if years <= 5:
        return "medium"
    return "long" if years == 6 else "longest"


def state_tiers(code: str) -> dict[str, str]:
    """Return the tier a state meets in each category."""
    return {
        "medicaid": "not_adopted" if code in NO_MEDICAID_EXPANSION else "adopted",
        "surprise": SURPRISE_BY_STATE[code],
        "charity": charity_tier(code),
        "time": time_tier(ordinary_bill_years(code)),
        "wages": WAGES_BY_STATE[code],
    }


def points_for(tiers: dict[str, str]) -> dict[str, int]:
    return {
        category: next(points for key, points, _ in CATEGORIES[category][2] if key == tier)
        for category, tier in tiers.items()
    }


def letter(score: int) -> str:
    return next(grade for grade, lowest in CUTOFFS if score >= lowest)


def grade_state(code: str) -> dict:
    """Return the points, score and grade for a state, or the reason it has none."""
    if code in NOT_GRADED:
        return {"grade": None, "score": None, "points": {}, "reason": NOT_GRADED[code]}
    points = points_for(state_tiers(code))
    score = sum(points.values())
    return {"grade": letter(score), "score": score, "points": points, "reason": ""}


def all_grades() -> dict[str, dict]:
    """Return every state's grade with its rank. States with equal scores share a rank."""
    grades = {code: grade_state(code) for code in STATE_NAMES}
    scores = [g["score"] for g in grades.values() if g["score"] is not None]
    for g in grades.values():
        g["rank"] = None if g["score"] is None else 1 + sum(s > g["score"] for s in scores)
    return grades
