"""State medical billing rights for the /rights/ pages, the /map/ page and the bill advisor.

Facts were checked against state law in December 2026. A state missing from a table means we
did not confirm a state rule, not that none exists. Time limits live in debt_limits.py.
"""

from __future__ import annotations

from debt_limits import DEBT_LIMITS, STATE_NAMES, describe_limit, describe_payment_rule, years_label

LAWS_CHECKED_TEXT = "December 15, 2026"

NO_MEDICAID_EXPANSION = {"AL", "FL", "GA", "KS", "MS", "SC", "TN", "TX", "WI", "WY"}

# Limits on out-of-network bills beyond the federal No Surprises Act
BALANCE_BILLING_LAWS = {
    "AK": "If you ask for an estimate, it must say whether the provider is out of network. State law does not limit the bill.",
    "AL": "Ground ambulance companies may collect only your in-network cost share.",
    "AR": "For ambulance bills, the insurer's minimum payment counts as payment in full, apart from your cost share.",
    "AZ": "You can use a state dispute process for surprise bills of $1,000 or more. It is not a ban.",
    "CA": "Doctors you did not choose at in-network facilities, and ground ambulances, can bill only your in-network cost share.",
    "CO": "Covers most emergency care, out-of-network providers at in-network facilities and private ground ambulances.",
    "CT": "You pay only in-network cost sharing for emergency care and surprise bills.",
    "DC": "In-network HMO providers cannot collect from you what your HMO owes them.",
    "DE": "Out-of-network providers may not bill insured patients extra for emergencies, or at in-network facilities without written consent.",
    "FL": "Covers emergency care, and other care at in-network facilities when you had no choice of provider.",
    "GA": "Covers emergency care and non-emergency care at in-network facilities.",
    "HI": "In-network providers cannot bill you for what your insurer owes them.",
    "ID": "In-network providers cannot charge you more than your cost share for covered services.",
    "IL": "Limits out-of-network bills for emergency care and care at in-network facilities. Ground ambulances are covered from January 1, 2027.",
    "IN": "Out-of-network practitioners at in-network facilities cannot charge more than your plan's rate without advance notice and your written consent.",
    "KS": "Members of one type of insurer, a service corporation, cannot be billed extra by professionals they did not choose at in-network facilities.",
    "KY": "In-network providers in managed care plans cannot bill you for covered care beyond your cost share.",
    "LA": "In-network providers cannot bill you beyond your cost share. Insurers must pay out-of-network emergency ambulances a set minimum, and the ambulance cannot bill you more for covered services.",
    "MA": "Providers must tell you in advance if they are out of network, or collect only in-network cost sharing.",
    "MD": "HMO members cannot be billed for covered care beyond their cost share. PPO members are protected from on-call and hospital-based doctors who accept assignment.",
    "ME": "State law limits surprise bills to your in-network cost share.",
    "MI": "In covered surprise situations, out-of-network providers can collect only your in-network cost share.",
    "MN": "Covers emergency care, out-of-network care at in-network hospitals and surgery centers, and out-of-network lab work, unless you gave informed consent beforehand.",
    "MO": "Out-of-network professionals at an in-network facility may bill only your cost share from emergency arrival to discharge.",
    "MS": "A provider that takes payment from your insurer must treat it as payment in full, apart from your cost share and noncovered items.",
    "MT": "State law covers certain out-of-network air ambulance bills only.",
    "NC": "In-network providers in prepaid plans, such as HMOs, cannot bill you for covered care beyond your cost share.",
    "ND": "State law limits what out-of-network ground ambulances can bill you. In-network HMO providers cannot collect what your HMO owes them.",
    "NE": "Limits emergency bills to your in-network cost share.",
    "NH": "Bans balance bills for emergency care, most care at in-network facilities and ground ambulances.",
    "NJ": "Limits bills for emergency care and accidental out-of-network care at in-network facilities.",
    "NM": "Out-of-network providers cannot knowingly send a surprise bill.",
    "NV": "Limits out-of-network emergency bills, with arbitration between the provider and the insurer.",
    "NY": "Out-of-network providers can bill only your in-network cost share for emergency care and surprise bills.",
    "OH": "Bars balance bills for emergency care and unexpected out-of-network care at in-network facilities.",
    "OK": "Out-of-network ambulance services cannot bill you beyond your cost share once your insurer pays the state minimum.",
    "OR": "Bars balance bills for emergency care and other care at in-network facilities, with exceptions if you chose the provider. Ground ambulances are covered too.",
    "PA": "An out-of-network ambulance can collect only your cost share if your insurer paid it directly at the in-network rate.",
    "RI": "HMO members owe only copayments for covered services their HMO provides.",
    "SC": "In-network HMO providers must agree not to bill you for covered care.",
    "SD": "In-network providers in managed care plans cannot bill you for covered care beyond your cost share.",
    "TN": "A facility must give written notice and get your signature before it collects out-of-network charges.",
    "TX": "Bans balance bills for emergency care and care at in-network hospitals in state-regulated plans. Providers and plans settle payment through the state.",
    "UT": "State law sets ground ambulance rates and bars balance bills for ground ambulances.",
    "VA": "Bars balance bills for emergency care and for surgical or related care at in-network facilities.",
    "WA": "Bars balance bills for emergency care and certain care at in-network facilities.",
    "WI": "HMO members are not liable for covered care from most providers tied to the HMO.",
    "WY": "In-network HMO providers cannot collect from you what your HMO owes them.",
}

# State charity care rules beyond the federal 501(r) policy requirement. FPL is the federal poverty level.
CHARITY_CARE_LAWS = {
    "AR": "The state's teaching hospital (UAMS) treats patients a county or city certifies as unable to pay, up to a set quota. They pay only the part they can afford.",
    "CA": "Hospitals must offer charity care or discounts up to 400% FPL if you are uninsured or have high medical costs.",
    "CO": "Hospitals must discount care up to 250% FPL, with payments capped by income.",
    "CT": "Hospitals cannot charge uninsured patients at or below 250% FPL more than the cost of care, if they do not qualify for Medicaid.",
    "DC": "Hospital aid policies must give free care up to 200% FPL and discounts up to 500% FPL.",
    "DE": "From January 1, 2027: free care at 300% FPL or below, and discounts to 400% FPL.",
    "FL": "Hospitals must tell patients about their financial assistance policy.",
    "GA": "Hospitals in the Indigent Care Trust Fund must give free care below 125% FPL and reduced-price care to 200% FPL, until they spend the required amount.",
    "IA": "County public hospitals must give free care to county residents their trustees find unable to pay. No income level is set.",
    "ID": "Most nonprofit hospitals must have an aid policy and limit charges for patients who qualify, to keep a property tax exemption. Each hospital sets its own income levels.",
    "IL": "Most hospitals must give uninsured patients free care up to 200% FPL and discounts to 600% FPL. Rural hospitals have lower limits.",
    "IN": "Nonprofit hospitals must post a written notice about charity care. Each hospital sets its own income levels.",
    "LA": "State-run hospitals must treat residents who need care. Above 200% FPL, they can refuse non-emergency care if you will not pay reasonable charges.",
    "MA": "The Health Safety Net helps pay for care up to 300% FPL.",
    "MD": "Hospitals must give free care up to 200% FPL and discounts to 300% FPL, or 500% FPL for hardship.",
    "ME": "Hospitals must give free care at or below 200% FPL.",
    "MI": "Hospitals that take Medicaid must accept 115% of Medicare rates as full payment from uninsured patients up to 250% FPL.",
    "MN": "Hospitals must check whether uninsured patients qualify for help before collections. The law also limits what they charge patients with income below $125,000.",
    "MO": "At some county hospitals, patients must pay unless they are paupers. The law does not clearly say that care for them must be free.",
    "MS": "The state's teaching hospital (UMMC) must do some free work. At least half its beds must be for indigent patients or people on Medicaid.",
    "MT": "Nonprofit hospitals must have, follow and publish a charity care policy.",
    "NC": "Hospitals in the state debt program discount bills by 50% to 100% up to 300% FPL.",
    "NE": "County hospital boards must set a charity care policy. The law sets no income level.",
    "NH": "Hospitals cannot charge uninsured patients more than the amount they generally accept for insured patients.",
    "NJ": "All acute care hospitals must give free care up to 200% FPL and discounts up to 300% FPL, with an asset test.",
    "NM": "Health care facilities must offer to check whether you qualify for insurance or aid before they seek payment.",
    "NV": "Major hospitals must cut bills by at least 30% for uninsured inpatients who do not qualify for public coverage and set up payments within 30 days.",
    "NY": "Hospitals must waive charges below 200% FPL and discount bills to 400% FPL if you are uninsured or underinsured.",
    "OH": "Hospitals in the state program must give free basic care at or below the poverty level.",
    "OK": "Every hospital must discount bills for self-pay patients up to 300% FPL.",
    "OR": "Nonprofit hospitals must give free care up to 200% FPL and discounts to 400% FPL.",
    "PA": "Hospitals paid by the state's uncompensated care program must post notice of free care and help patients apply for coverage.",
    "RI": "Hospitals must give uninsured residents free care up to 200% FPL and sliding-scale discounts to 300% FPL. Some hospitals also check assets.",
    "SC": "General hospitals must admit inpatients sponsored by the state's indigent program. It is free up to 100% FPL. From 100% to 200% FPL it can cover large bills, with a sliding-scale copay.",
    "TN": "Hospitals cannot charge uninsured patients more than 175% of the cost of care.",
    "TX": "Nonprofit hospitals must provide charity care. The law sets no single statewide income level.",
    "UT": "Nonprofit hospitals must give free or reduced care to people who cannot pay, to keep a property tax exemption. No income level is set.",
    "VA": "Hospitals must screen uninsured patients for Medicaid and hospital aid, and offer payment plans to those who qualify for aid.",
    "VT": "Uninsured patients get free care up to 250% FPL and 40% off to 400% FPL. Insured patients at 250% to 400% FPL get at least 40% off what they owe, and help is available up to 600% FPL when bills pass 20% of household income.",
    "WA": "Large hospitals must give free care up to 300% FPL and discounts to 400% FPL. Other hospitals have lower limits.",
    "WY": "County memorial hospitals must give free care to county residents who have no means to pay.",
}

# Debt collection and credit reporting rules beyond federal law
COLLECTION_PROTECTIONS = {
    "AZ": "Interest on medical debt is capped at 3% a year, or the one-year Treasury rate if lower.",
    "CA": "Hospitals must wait 180 days before suing. Providers and collectors cannot report medical debt to credit bureaus.",
    "CO": "Credit bureaus cannot list medical debt. Interest on medical debt is capped at 3%.",
    "CT": "Providers and collectors cannot report medical debt to credit bureaus. Hospitals cannot foreclose on your main home.",
    "DE": "Medical debt cannot be reported to credit bureaus. Hospitals, their clinics and freestanding ERs, and their collectors cannot charge interest or late fees on it, and cannot sue until 120 days after the first bill, with 30 days' written notice first.",
    "DC": "Collection cannot start until 180 days after the first bill. Providers and collectors cannot report medical debt to credit bureaus.",
    "FL": "Hospitals and surgery centers face limits on suing and other extraordinary collection actions, and hospital debt has a 3-year limit for lawsuits.",
    "ID": "Providers must bill within 45 days. No interest or fees until 60 days after the final notice, and no lawsuit until 90 days after it.",
    "IL": "Credit bureaus cannot list medical debt. Credit card debt is not covered.",
    "ME": "Credit bureaus cannot list medical debt. Liens on main homes are banned for medical debt.",
    "MA": "From January 2027, licensed providers and facilities cannot report medical debt to credit bureaus.",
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
    "DE": "None by hospitals, their clinics and freestanding ERs, or their collectors. Up to 15% for others",
    "DC": "Up to 25% of pay above 40 times the minimum wage. None below 500% FPL",
    "FL": "None for a head of family, unless they agreed in writing. Others up to 25%",
    "GA": FEDERAL_GARNISHMENT,
    "HI": "5% to 20%, depending on pay",
    "ID": FEDERAL_GARNISHMENT,
    "IL": "Up to 15% of gross pay",
    "IN": FEDERAL_GARNISHMENT,
    "IA": "Up to 25%, with yearly caps based on earnings",
    "KS": "Up to 25%",
    "KY": "Up to 25%",
    "LA": "Up to 25%",
    "ME": "Not allowed for medical debt",
    "MD": "Up to 25%. None if you qualify for hospital aid",
    "MA": "Up to 15% of gross pay",
    "MI": FEDERAL_GARNISHMENT,
    "MN": "10% to 25%, depending on income",
    "MS": "Up to 25%, after 30 fully protected days",
    "MO": "Up to 25%, or 10% for a head of family",
    "MT": "Up to 25%",
    "NE": "Up to 25%, or 15% for a head of family",
    "NV": "18% to 25%, depending on pay",
    "NH": "Only pay earned before the order was served can be taken, and the first $362.50 a week of it is protected",
    "NJ": "None if your income is below 600% FPL",
    "NM": "Up to 25%. No collection at or below 200% FPL",
    "NY": "None for hospital and health professional bills",
    "NC": "None in general. Some public ambulance bills are an exception",
    "ND": "Up to 25%, less for each dependent",
    "OH": "Up to 25%",
    "OK": "Up to 25%",
    "OR": "Up to 25%",
    "PA": "Not allowed for medical debt",
    "RI": "Not allowed for medical debt",
    "SC": "Not allowed for medical debt",
    "SD": "Up to 20%, less for each dependent",
    "TN": FEDERAL_GARNISHMENT,
    "TX": "Not allowed for medical debt",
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
    "FDCPA protects against abusive debt collection practices. If you dispute a debt in writing within 30 days of receiving the validation notice, the collector must pause until it sends verification.",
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
            "surprise": BALANCE_BILLING_LAWS.get(code, f"Federal law. We found no state law that limits provider bills (checked {LAWS_CHECKED_TEXT})."),
            "charity": CHARITY_CARE_LAWS.get(code, f"Federal rules for nonprofit hospitals. We found no state law that requires aid (checked {LAWS_CHECKED_TEXT})."),
            "sol": years_label(code),
            "garnish": WAGE_GARNISHMENT[code],
        }
        for code, name in STATE_NAMES.items()
    }
