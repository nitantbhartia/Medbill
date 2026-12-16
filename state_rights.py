"""State medical billing rights for the /rights/ pages, the /map/ page and the bill advisor.

Facts were checked against state law in December 2026. A state missing from a table means we
did not confirm a state rule, not that none exists. Time limits live in debt_limits.py.
"""

from __future__ import annotations

from debt_limits import DEBT_LIMITS, STATE_NAMES, describe_limit, describe_payment_rule, years_label

NO_MEDICAID_EXPANSION = {"AL", "FL", "GA", "KS", "MS", "SC", "TN", "TX", "WI", "WY"}

# Limits on out-of-network bills beyond the federal No Surprises Act
BALANCE_BILLING_LAWS = {
    "AL": "Ground ambulance companies may collect only your in-network cost share.",
    "AZ": "You can use a state dispute process for surprise bills of $1,000 or more. It is not a ban.",
    "AR": "For ambulance bills, the insurer's minimum payment counts as payment in full, apart from your cost share.",
    "CA": "Doctors you did not choose at in-network facilities, and ground ambulances, can bill only your in-network cost share.",
    "CO": "Covers most emergency care, out-of-network providers at in-network facilities and private ground ambulances.",
    "CT": "You pay only in-network cost sharing for emergency care and surprise bills.",
    "DE": "Out-of-network providers may not bill insured patients extra for emergencies, or at in-network facilities without written consent.",
    "FL": "Covers emergency care, and other care at in-network facilities when you had no choice of provider.",
    "GA": "Covers emergency care and non-emergency care at in-network facilities.",
    "IL": "Limits out-of-network bills for emergency care and care at in-network facilities. Ground ambulances are added January 1, 2027.",
    "IN": "Out-of-network practitioners at in-network facilities cannot charge more than your plan's rate without advance notice and your written consent.",
    "KS": "Members of one type of insurer, a service corporation, cannot be billed extra by professionals they did not choose at in-network facilities.",
    "LA": "In-network providers cannot bill you beyond your cost share.",
    "ME": "State law limits surprise bills to your in-network cost share.",
    "MD": "HMO members cannot be billed for covered care beyond their cost share. PPO members are protected from on-call and hospital-based doctors who accept assignment.",
    "MA": "Providers must tell you in advance if they are out of network, or collect only in-network cost sharing.",
    "MI": "In covered surprise situations, out-of-network providers can collect only your in-network cost share.",
    "MN": "Covers emergency care, and other care at in-network facilities unless you consented.",
    "MS": "A provider that takes payment from your insurer must treat it as payment in full, apart from your cost share and noncovered items.",
    "MO": "Out-of-network professionals at an in-network facility may bill only your cost share from emergency arrival to discharge.",
    "MT": "State law covers certain out-of-network air ambulance bills only.",
    "NE": "Limits emergency bills to your in-network cost share.",
    "NV": "Limits out-of-network emergency bills, with arbitration between the provider and the insurer.",
    "NH": "Bans balance bills for emergency care, most care at in-network facilities and ground ambulances.",
    "NJ": "Limits bills for emergency care and accidental out-of-network care at in-network facilities.",
    "NM": "Out-of-network providers cannot knowingly send a surprise bill.",
    "NY": "Out-of-network providers can bill only your in-network cost share for emergency care and surprise bills.",
    "ND": "State law sets rules for certain out-of-network ambulance bills.",
    "OH": "Bars balance bills for emergency care and unexpected out-of-network care at in-network facilities.",
    "OK": "Out-of-network ambulance services cannot bill you beyond your cost share once your insurer pays the state minimum.",
    "OR": "Bars balance bills for emergency care and other care at in-network facilities, with exceptions if you chose the provider. Ground ambulances are covered too.",
    "TN": "A facility must give written notice and get your signature before it collects out-of-network charges.",
    "TX": "Bans balance bills for emergency care and care at in-network hospitals in state-regulated plans. Providers and plans settle payment through the state.",
    "UT": "State law sets ground ambulance rates and bars balance bills for ground ambulances.",
    "VA": "Bars balance bills for emergency care and for surgical or related care at in-network facilities.",
    "WA": "Bars balance bills for emergency care and certain care at in-network facilities.",
}

# State charity care rules beyond the federal 501(r) policy requirement. FPL is the federal poverty level.
CHARITY_CARE_LAWS = {
    "CA": "Hospitals must offer charity care or discounts up to 400% FPL if you are uninsured or have high medical costs.",
    "CO": "Hospitals must discount care up to 250% FPL, with payments capped by income.",
    "CT": "Hospitals cannot charge uninsured patients at or below 250% FPL more than the cost of care, if they do not qualify for Medicaid.",
    "DE": "From January 1, 2027: free care at 300% FPL or below, and discounts to 400% FPL.",
    "DC": "Hospital aid policies must give free care up to 200% FPL and discounts up to 500% FPL.",
    "FL": "Hospitals must tell patients about their financial assistance policy.",
    "GA": "Hospitals in the Indigent Care Trust Fund must give free care below 125% FPL and reduced-price care to 200% FPL, until they spend the required amount.",
    "IL": "Most hospitals must give uninsured patients free care up to 200% FPL and discounts to 600% FPL. Rural hospitals have lower limits.",
    "IN": "Hospitals must give written notice of payment assistance. Each hospital sets its own income levels.",
    "ME": "Hospitals must give free care at or below 200% FPL.",
    "MD": "Hospitals must give free care up to 200% FPL and discounts to 300% FPL, or 500% FPL for hardship.",
    "MA": "The Health Safety Net helps pay for care up to 300% FPL.",
    "MN": "Hospitals must check whether uninsured patients qualify for help before collections. The law also limits what they charge patients with income below $125,000.",
    "MT": "Nonprofit hospitals must have, follow and publish a charity care policy.",
    "NV": "Major hospitals must cut bills by at least 30% for uninsured inpatients who do not qualify for public coverage and set up payments within 30 days.",
    "NJ": "All acute care hospitals must give free care up to 200% FPL and discounts up to 300% FPL, with an asset test.",
    "NM": "Health care facilities must offer to check whether you qualify for insurance or aid before they seek payment.",
    "NY": "Hospitals must waive charges below 200% FPL and discount bills to 400% FPL if you are uninsured or underinsured.",
    "NC": "Hospitals in the state debt program discount bills by 50% to 100% up to 300% FPL.",
    "OH": "Hospitals in the state program must give free basic care at or below the poverty level.",
    "OK": "Every hospital must discount bills for self-pay patients up to 300% FPL.",
    "OR": "Nonprofit hospitals must give free care up to 200% FPL and discounts to 400% FPL.",
    "RI": "Hospitals must give uninsured residents free care up to 200% FPL and discounts to 300% FPL, with an asset test.",
    "TN": "Hospitals cannot charge uninsured patients more than 175% of the cost of care.",
    "TX": "Nonprofit hospitals must provide charity care. The law sets no single statewide income level.",
    "VA": "Hospitals must screen uninsured patients for Medicaid and hospital aid, and offer payment plans to those who qualify for aid.",
    "VT": "Uninsured patients get free care up to 250% FPL and 40% off to 400% FPL.",
    "WA": "Large hospitals must give free care up to 300% FPL and discounts to 400% FPL. Other hospitals have lower limits.",
}

# Debt collection and credit reporting rules beyond federal law
COLLECTION_PROTECTIONS = {
    "CA": "Hospitals must wait 180 days before suing. Providers and collectors cannot report medical debt to credit bureaus.",
    "CO": "Credit bureaus cannot list medical debt. Interest on medical debt is capped at 3%.",
    "CT": "Providers and collectors cannot report medical debt to credit bureaus. Hospitals cannot foreclose on your main home.",
    "DC": "Collection cannot start until 180 days after the first bill. Providers and collectors cannot report medical debt to credit bureaus.",
    "IL": "Credit bureaus cannot list medical debt. Credit card debt is not covered.",
    "ME": "Credit bureaus cannot list medical debt. Liens on main homes are banned for medical debt.",
    "MD": "Hospitals must wait 240 days before suing. Credit bureaus cannot list medical debt.",
    "MN": "Credit bureaus cannot list medical debt, and collectors cannot report it.",
    "NV": "A collection agency must wait 60 days after mailing you a notice before it collects or reports a medical debt.",
    "NJ": "Providers and collectors cannot report medical debt for care received after the 2024 law took effect.",
    "NM": "Medical debt cannot be collected from you if your household income is at or below 200% FPL.",
    "NY": "Hospitals, licensed health professionals and ambulance services cannot report medical debt to credit bureaus.",
    "OR": "Medical debt cannot be reported to credit bureaus.",
    "RI": "Credit bureaus cannot list medical debt.",
    "VT": "Credit bureaus cannot list medical debt, and large facilities and collectors cannot report it.",
    "VA": "Health care facilities, ambulance services and their collectors cannot report medical debt to credit bureaus.",
    "WA": "Providers and collectors cannot report medical debt to credit bureaus.",
}

FEDERAL_GARNISHMENT = "Up to 25% of take-home pay (federal limit)"

# The most a creditor can take from pay for a medical debt, after winning in court
WAGE_GARNISHMENT = {
    "AL": FEDERAL_GARNISHMENT,
    "AK": "Up to 25%, and at least $473 a week is protected",
    "AZ": "Up to 10%",
    "AR": FEDERAL_GARNISHMENT,
    "CA": "Up to 20%",
    "CO": "Up to 20%",
    "CT": "Up to 25%. None by a hospital if you qualify for its bed fund",
    "DE": "None by hospitals and their collectors. Up to 15% for others",
    "DC": "Up to 25% of pay above 40 times the minimum wage. None below 500% FPL",
    "FL": "None for a head of family earning up to $750 a week. Others up to 25%",
    "GA": FEDERAL_GARNISHMENT,
    "HI": "5% to 20%, depending on pay",
    "ID": FEDERAL_GARNISHMENT,
    "IL": "Up to 15% of gross pay",
    "IN": FEDERAL_GARNISHMENT,
    "IA": "Up to 25%, with yearly caps based on earnings",
    "KS": "Up to 25%",
    "KY": "Up to 25%",
    "LA": "Up to 25%",
    "ME": "None for medical debt",
    "MD": "Up to 25%. None if you qualify for hospital aid",
    "MA": "Up to 15% of gross pay",
    "MI": FEDERAL_GARNISHMENT,
    "MN": "10% to 25%, depending on income",
    "MS": "Up to 25%, after 30 fully protected days",
    "MO": "Up to 25%, or 10% for a head of family",
    "MT": "Up to 25%",
    "NE": "Up to 25%, or 15% for a head of family",
    "NV": "18% to 25%, depending on pay",
    "NH": "Pay you earn after the order is served is protected",
    "NJ": "None if your income is below 600% FPL",
    "NM": "Up to 25%. No collection at or below 200% FPL",
    "NY": "None for hospital and health professional bills",
    "NC": "None in general. Some public ambulance bills are an exception",
    "ND": "Up to 25%, less for each dependent",
    "OH": "Up to 25%",
    "OK": "Up to 25%",
    "OR": "Up to 25%",
    "PA": "None for medical debt",
    "RI": "None for medical debt",
    "SC": "None for medical debt",
    "SD": "Up to 20%, less for each dependent",
    "TN": FEDERAL_GARNISHMENT,
    "TX": "None for medical debt",
    "UT": "Up to 25%",
    "VT": "Up to 25%",
    "VA": "Up to 25%. None if you qualify for hospital aid",
    "WA": "Up to 20%",
    "WV": "Up to 20%",
    "WI": "Up to 20%. None if household income is below the poverty line",
    "WY": "Up to 25%",
}

FEDERAL_RIGHTS = [
    "No Surprises Act protects against balance billing for emergency services and at in-network facilities.",
    "FDCPA protects against abusive debt collection practices. You can demand debt validation within 30 days.",
    "IRS 501(r) requires nonprofit hospitals to offer financial assistance policies.",
    "Hospitals must provide a Good Faith Estimate to uninsured/self-pay patients before scheduled services.",
]


def _slug(name: str) -> str:
    return name.lower().replace(" ", "-")


def get_all_states() -> list[dict]:
    """Return all states with basic rights data, sorted by name."""
    return [
        {
            "code": code,
            "name": name,
            "slug": _slug(name),
            "sol_label": years_label(code),
            "has_balance_billing_law": code in BALANCE_BILLING_LAWS,
            "has_charity_care_law": code in CHARITY_CARE_LAWS,
            "has_collection_protections": code in COLLECTION_PROTECTIONS,
        }
        for code, name in sorted(STATE_NAMES.items(), key=lambda x: x[1])
    ]


def get_state_rights(slug: str) -> dict | None:
    """Return full rights data for a single state by slug."""
    code = next((c for c, name in STATE_NAMES.items() if _slug(name) == slug.lower()), None)
    if not code:
        return None

    laws = [BALANCE_BILLING_LAWS.get(code), CHARITY_CARE_LAWS.get(code), COLLECTION_PROTECTIONS.get(code)]
    return {
        "code": code,
        "name": STATE_NAMES[code],
        "slug": slug,
        "sol_label": years_label(code),
        "limit_text": describe_limit(code),
        "payment_text": describe_payment_rule(code),
        "law": DEBT_LIMITS[code]["law"],
        "law_url": DEBT_LIMITS[code]["url"],
        "garnishment": WAGE_GARNISHMENT[code],
        "federal_rights": FEDERAL_RIGHTS,
        "state_rights": [law for law in laws if law],
        "balance_billing": BALANCE_BILLING_LAWS.get(code),
        "charity_care": CHARITY_CARE_LAWS.get(code),
        "collection_protections": COLLECTION_PROTECTIONS.get(code),
    }


def get_map_facts() -> dict[str, dict]:
    """Return the facts shown for each state on the /map/ page."""
    return {
        code: {
            "name": name,
            "slug": _slug(name),
            "medicaid": code not in NO_MEDICAID_EXPANSION,
            "surprise": BALANCE_BILLING_LAWS.get(code, "Federal law. No broader state law confirmed."),
            "charity": CHARITY_CARE_LAWS.get(code, "Federal rules for nonprofit hospitals. No state rule confirmed."),
            "sol": years_label(code),
            "garnish": WAGE_GARNISHMENT[code],
        }
        for code, name in STATE_NAMES.items()
    }
