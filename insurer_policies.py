"""Where each insurer publishes the coverage rules it uses to decide claims (medical or clinical policy bulletins).

A denial must name the rule it relied on, and quoting the insurer's own rule back to it is one of the strongest things an
appeal can do. These are links to public pages, checked by hand; the person finds the rule for their service and attaches it.
"""

from __future__ import annotations

import re

MEDICARE = ("Medicare", "https://www.cms.gov/medicare-coverage-database/search.aspx")

# Match word in the insurer's name -> (name to show, page). Filled from pages checked in December 2026.
ANTHEM = ("Anthem (Elevance Health)", "https://www.anthem.com/provider/policies/clinical-guidelines/")
BCBSIL = ("Blue Cross and Blue Shield of Illinois", "https://www.bcbsil.com/provider/standards/standard-requirements/medical-policy")
BCBSTX = ("Blue Cross and Blue Shield of Texas", "https://www.bcbstx.com/provider/standards/standards-requirements/med-policies")
BCBSM = ("Blue Cross Blue Shield of Michigan", "https://www.bcbsm.com/providers/mpradmin/")
BSCA = ("Blue Shield of California", "https://www.blueshieldca.com/en/provider/authorizations/policy-medical")
FLORIDA_BLUE = ("Florida Blue", "https://mcgs.bcbsfl.com/")
IBX = ("Independence Blue Cross", "https://medpolicy.ibx.com/")
POINT32 = ("Harvard Pilgrim / Tufts (Point32Health)", "https://www.point32health.org/provider/policies/medical-necessity-guidelines")
UHC = ("UnitedHealthcare", "https://www.uhcprovider.com/en/policies-protocols/commercial-policies/commercial-medical-drug-policies.html")

# Longer names first, so "blue cross and blue shield of texas" wins over a shorter word. Multi-word keys match as phrases,
# one-word keys as whole words ("medica" must never match "medicare"). Horizon and Medica are left out: their pages block
# automated checks, so we couldn't confirm the links.
POLICY_PAGES: dict[str, tuple[str, str]] = {
    "blue cross and blue shield of illinois": BCBSIL,
    "blue cross and blue shield of texas": BCBSTX,
    "blue cross blue shield of michigan": BCBSM,
    "blue shield of california": BSCA,
    "independence blue cross": IBX,
    "blue care network": BCBSM,
    "harvard pilgrim": POINT32,
    "priority health": ("Priority Health", "https://www.priorityhealth.com/provider/manual/medical-policies"),
    "florida blue": FLORIDA_BLUE,
    "unitedhealthcare": UHC,
    "united healthcare": UHC,
    "uhc": UHC,
    "aetna": ("Aetna", "https://www.aetna.com/health-care-professionals/clinical-policy-bulletins/medical-clinical-policy-bulletins.html"),
    "cigna": ("Cigna", "https://static.cigna.com/assets/chcp/resourceLibrary/coveragePolicies/index.html"),
    "anthem": ANTHEM,
    "elevance": ANTHEM,
    "empire": ANTHEM,
    "wellpoint": ANTHEM,
    "humana": ("Humana", "https://mcp.humana.com/tad/tad_new/home.aspx"),
    "bcbsfl": FLORIDA_BLUE,
    "bcbsil": BCBSIL,
    "bcbstx": BCBSTX,
    "bcbsm": BCBSM,
    "blueshieldca": BSCA,
    "carefirst": ("CareFirst BlueCross BlueShield", "https://provider.carefirst.com/providers/medical/medical-policy.page"),
    "emblemhealth": ("EmblemHealth", "https://www.emblemhealth.com/providers/clinical-corner/medical-policies"),
    "excellus": ("Excellus BlueCross BlueShield", "https://provider.excellusbcbs.com/policies/medical"),
    "highmark": ("Highmark", "https://providers.highmark.com/policies-and-programs/medical-policies"),
    "ibx": IBX,
    "molina": ("Molina Healthcare", "https://www.molinahealthcare.com/providers/resources/policies/clinical"),
    "oscar": ("Oscar Health", "https://www.hioscar.com/for-providers/clinical-guidelines"),
    "point32": POINT32,
    "tufts": POINT32,
    "premera": ("Premera Blue Cross", "https://www.premera.com/wa/provider/reference/medical-policies-search/"),
    "regence": ("Regence", "https://www.regence.com/provider/library/policies-guidelines/medical-policy"),
    "wellcare": ("Wellcare", "https://www.wellcare.com/iowa/providers/medicare/policies"),
}

# Plans that publish per state or region: only linked when we know the right one.
KAISER = {"CA": "https://healthy.kaiserpermanente.org/northern-california/pages/utilization-management",
          "WA": "https://wa-provider.kaiserpermanente.org/clinical-review/criteria"}
AMBETTER = "https://www.ambetterhealth.com/en/{state}/provider-resources/clinical-payment-policies/"

TIP = ("Search the page for your service or its code. Save or screenshot the policy, then add it to this appeal as "
       "\"Insurer's coverage policy\". Your letter will ask them to say which of its criteria they think you don't meet.")


def _found(name: str, url: str) -> dict:
    return {"insurer": name, "url": url, "tip": TIP}


def page_for(insurer_name: str | None, plan_type: str | None = None, state: str | None = None) -> dict | None:
    """The insurer's policy page, or Medicare's coverage database for Original Medicare. None when we don't know it."""
    if plan_type == "medicare":
        return _found(*MEDICARE)
    name = " ".join(re.findall(r"[a-z0-9]+", (insurer_name or "").lower()))
    words = set(name.split())
    state = (state or "").upper()
    for key, (title, url) in POLICY_PAGES.items():
        if (" " in key and f" {key} " in f" {name} ") or key in words:
            if key == "wellcare" and state != "IA":  # the only state page of this kind they publish
                return {**_found(title, url), "tip": f"This is Wellcare's page for Iowa. Look for your own state's page there. {TIP}"}
            return _found(title, url)
    if "kaiser" in words and state in KAISER:
        return _found("Kaiser Permanente", KAISER[state])
    if ("ambetter" in words or "centene" in words) and re.fullmatch(r"[A-Z]{2}", state):
        return _found("Ambetter", AMBETTER.format(state=state.lower()))
    if plan_type == "medicare_advantage":
        return _found(*MEDICARE)  # a Medicare Advantage plan must cover at least what Medicare's own rules cover
    return None
