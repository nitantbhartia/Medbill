"""BillKarma's grades for how well state law protects patients from hospital bills.

Each state is described by facts checked in December 2026. Points come only from the tiers below,
so two states with the same facts always get the same grade.
"""

from __future__ import annotations

from debt_limits import STATE_NAMES, ordinary_bill_years
from state_rights import LAWS_CHECKED_TEXT, NO_MEDICAID_EXPANSION

CHECKED_ON_TEXT = LAWS_CHECKED_TEXT

# Each category lists (tier key, points, plain-language test), best tier first.
MEDICAID_TIERS = [
    ("adopted", 20, "The state adopted the Medicaid expansion."),
    ("not_adopted", 0, "The state did not adopt it."),
]
SURPRISE_TIERS = [
    ("both", 25, "State law limits what out-of-network providers can bill you for emergency care and for care at in-network facilities."),
    ("one", 15, "State law fully covers only one of those two."),
    ("narrow", 5, "State law covers only ambulance bills, requires a notice or consent, offers a dispute process, or covers only some insurers or the providers they pay."),
    ("none", 0, "We found no state law that limits provider bills when we checked. Federal law still applies."),
]
CHARITY_TIERS = [
    ("full", 25, "The law requires free care up to at least 200% of the poverty level and discounts up to at least 300%."),
    ("strong", 18, "The law requires one of those two, but not both."),
    ("some", 10, "The law requires some free care, discounts or capped charges, with lower or no stated income levels, or only at some hospitals."),
    ("process", 4, "The law requires only a policy, a notice or screening."),
    ("none", 0, "We found no state requirement when we checked. Federal rules for nonprofit hospitals still apply."),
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
    "narrow": "AK AL AR AZ DC HI ID KS KY LA MA MS MT NC ND OK PA RI SC SD TN UT WI WY",
    "none": "IA",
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
CHARITY_SOME = set("AR CO CT DE GA IA LA MI MN MS NH NV OH SC TN TX WY".split())
CHARITY_PROCESS = set("FL IN MT NC NE NM PA VA".split())

AMBULANCE_UNCONFIRMED = (
    "Other sites report a state rule on ambulance bills. We could not find it in state law, and it would change the grade."
)
TAX_CONDITION = (
    "Nonprofit hospitals must meet aid rules to keep a property tax exemption. Our method does not say how to score "
    "a rule that applies only to hospitals that want a tax break, and it would change the grade."
)
NOT_GRADED = {
    "ID": TAX_CONDITION,
    "MO": "An old law says patients at some county hospitals must pay unless they are paupers. It does not clearly say "
          "that care for them must be free, and the answer would change the grade.",
    "UT": TAX_CONDITION,
    "VT": AMBULANCE_UNCONFIRMED,
    "WV": AMBULANCE_UNCONFIRMED,
}

# How the tiers were read where a state's facts did not fit neatly. Shown on the map page.
JUDGMENT_CALLS = [
    "Rules that only limit what an insurer charges or pays, and not what a provider bills, score 0 for surprise billing.",
    "Maryland gets 15 for surprise billing. HMO members are fully covered, but PPO members only in part.",
    "Hospital aid counts only if the law requires it. North Carolina's larger aid program is voluntary, so it does not count.",
    "Aid rules written into law for hospitals in a state program count, as in Georgia, Michigan, Ohio and Pennsylvania.",
    "Laws that cover only state teaching or state-run hospitals count as aid at some hospitals, as in Arkansas, Louisiana and Mississippi. "
    "A law that only names care for poor patients as part of a hospital's mission does not count.",
    "State rules that stop only in-network providers from billing you extra get 5 for surprise billing. Many of them cover only HMO members.",
    "Alaska gets 5 for surprise billing because an estimate must say if a provider is out of network. You have to ask for the estimate.",
    "Where the time limit depends on the bill, we use the one for a hospital bill with no signed contract. "
    "If that is still unclear, we use the longer one.",
    "Yearly caps on wage garnishment in Iowa, and New Hampshire's rule that only wages already earned can be taken, count as a lower cap.",
]

EXTRA_SOURCES = [
    ("Alaska: estimates and network status (18.23.400)", "https://www.akleg.gov/basis/statutes.asp#18.23.400"),
    ("Arkansas: patients who cannot pay at the State Medical Center (6-64-504)", "https://codes.findlaw.com/ar/title-6-education/ar-code-sect-6-64-504/"),
    ("Connecticut: hospital charges for uninsured patients (19a-673)", "https://www.cga.ct.gov/current/pub/chap_368z.htm"),
    ("D.C.: HMO providers (31-3412)", "https://code.dccouncil.gov/us/dc/council/code/sections/31-3412"),
    ("D.C.: hospital financial assistance (44-425)", "https://code.dccouncil.gov/us/dc/council/code/sections/44-425"),
    ("Hawaii: in-network providers (431:26-104)", "https://data.capitol.hawaii.gov/hrscurrent/Vol09_Ch0431-0435H/HRS0431/HRS_0431-0026-0104.htm"),
    ("Idaho: in-network providers (41-3915)", "https://legislature.idaho.gov/statutesrules/idstat/Title41/T41CH39/SECT41-3915/"),
    ("Idaho: hospital property tax exemption (63-602D)", "https://legislature.idaho.gov/statutesrules/idstat/Title63/T63CH6/SECT63-602D/"),
    ("Iowa: free care at county hospitals (347.16)", "https://www.legis.iowa.gov/docs/code/347.16.pdf"),
    ("Kansas: provider charges for service corporation members (40-2,117)", "https://ksrevisor.gov/statutes/chapters/ch40/040_002_0117.html"),
    ("Kentucky: in-network providers (304.17A-527)", "https://apps.legislature.ky.gov/law/statutes/statute.aspx?id=17432"),
    ("Louisiana: patients at state-run hospitals (46:6)", "https://www.legis.la.gov/legis/Law.aspx?d=100969"),
    ("Louisiana: charges at state-run hospitals (17:1519.4)", "https://www.legis.la.gov/legis/Law.aspx?d=79873"),
    ("Michigan: hospital charges for uninsured patients (400.105d)", "https://www.legislature.mi.gov/documents/mcl/pdf/mcl-400-105d.pdf"),
    ("Minnesota: hospital charges for uninsured patients (144.589)", "https://www.revisor.mn.gov/statutes/cite/144.589"),
    ("Mississippi: free work at the state teaching hospital (37-115-31, quoted in HB 1452 of 2016)", "https://billstatus.ls.state.ms.us/documents/2016/html/HB/1400-1499/HB1452IN.htm"),
    ("Missouri: county hospital patients (205.270)", "https://revisor.mo.gov/main/OneSection.aspx?section=205.270"),
    ("Nebraska: county hospital boards (23-3505)", "https://nebraskalegislature.gov/laws/statutes.php?statute=23-3505"),
    ("New Hampshire: hospital rates for self-pay patients (151:12-b)", "https://gc.nh.gov/rsa/html/XI/151/151-12-b.htm"),
    ("North Carolina: HMO providers (58-67-115)", "https://www.ncleg.gov/EnactedLegislation/Statutes/PDF/BySection/Chapter_58/GS_58-67-115.pdf"),
    ("North Dakota: HMO providers (26.1-18.1)", "https://ndlegis.gov/cencode/t26-1c18-1.pdf"),
    ("Oklahoma: out-of-network ambulances (36-6050.3)", "https://www.oklegislature.gov/OK_Statutes/CompleteTitles/os36.pdf"),
    ("Pennsylvania: ambulance billing (section 635.7)", "https://www.palegis.us/WU01/LI/LI/US/PDF/1921/0/0284..PDF"),
    ("Pennsylvania: charity care plans, Department of Human Services", "https://www.pa.gov/content/dam/copapwp-pagov/en/dhs/documents/docs/publications/documents/forms-and-pubs-omap/c_268692.pdf"),
    ("Rhode Island: HMO members (27-41-26)", "https://webserver.rilegislature.gov/Statutes/TITLE27/27-41/27-41-26.htm"),
    ("South Carolina: HMO providers (38-33-130)", "https://www.scstatehouse.gov/code/t38c033.php"),
    ("South Carolina: Medically Indigent Assistance Program (44-6-150)", "https://www.scstatehouse.gov/code/t44c006.php"),
    ("South Dakota: in-network providers (58-17F-11)", "https://sdlegislature.gov/Statutes/58-17F-11"),
    ("Texas: surprise bills, Department of Insurance", "https://www.tdi.texas.gov/tips/texas-protects-consumers-from-surprise-medical-bills.html"),
    ("Utah: ground ambulance rates and billing (HB 301, 2025)", "https://le.utah.gov/Session/2025/bills/enrolled/HB0301.pdf"),
    ("Utah: hospital property tax exemption (59-2-1101)", "https://le.utah.gov/xcode/Title59/Chapter2/59-2-S1101.html"),
    ("Wisconsin: HMO members (609.91)", "https://docs.legis.wisconsin.gov/statutes/statutes/609.pdf"),
    ("Wyoming: HMO providers (title 26)", "https://wyoleg.gov/statutes/compress/title26.pdf"),
    ("Wyoming: free care at county hospitals (18-8-106)", "https://wyoleg.gov/statutes/compress/title18.pdf"),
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
