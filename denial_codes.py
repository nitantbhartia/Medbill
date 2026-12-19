"""Denial code pages and the denial code lookup tool: one place that turns a code like "CO-50" into what it means,
who acts on it and what to do. The reason category, who acts and the evidence checklist come from appeal_rules, the
same rules the app uses for a scanned denial.
"""

from __future__ import annotations

import re
from urllib.parse import quote

import appeal_rules as rules
from denial_code_data import CODES

GROUPS = {
    "CO": ("Contractual Obligation", "The amount is put on the provider under its contract with your plan. An in-network provider generally may not bill you for it."),
    "PR": ("Patient Responsibility", "The amount is put on you: a deductible, coinsurance, copay, or a charge your plan says isn't covered."),
    "OA": ("Other Adjustment", "Used when neither CO nor PR fits, such as a duplicate claim or what another plan already paid."),
    "PI": ("Payer Initiated Reduction", "A cut the plan made on its own, outside the provider's contract. Ask the plan who is expected to cover it."),
}

RESULTS = {
    "appeal": ("Something you appeal", "This is a decision by your plan. You can ask the plan to look again with an internal appeal."),
    "provider_fix": ("Usually the provider's fix", "This is usually a claim problem the provider's office fixes by sending a corrected claim. You can still appeal if they say the claim is right."),
    "not_a_denial": ("Usually not a denial", "This line shows how the bill was split between you, the plan and the provider. Check the math rather than appeal."),
}

# Evidence for codes the provider fixes: appeal_rules.strong_case lists what makes an appeal strong, which isn't this.
PROVIDER_FIX_DOCUMENTS = [
    {"title": "Your statement (EOB) with the code", "detail": "Shows the group code and the amount on that line"},
    {"title": "The provider's bill", "detail": "To check that it doesn't include an amount marked CO"},
    {"title": "The remark code, if one is printed", "detail": "It says what was missing or wrong on the claim"},
]
SHARE_DOCUMENTS = [
    {"title": "Your statement (EOB)", "detail": "The PR lines are your share"},
    {"title": "Your plan's summary of benefits", "detail": "Your deductible, copays and coinsurance rate"},
    {"title": "The provider's bill", "detail": "Should match the PR total, not the full charge"},
]

APPEAL_START = "/appeals/start"
CODE_INPUT = re.compile(r"(CO|PR|OA|PI|CR)?([A-Z]?\d{1,3})")


def slug_for(number: str) -> str:
    return f"{CODES[number]['group']}-{number}".lower()


def parse(text: str | None) -> tuple[str | None, str | None]:
    """'co-50', 'PR 204' or '197' as (group or None, reason number), or (None, None) if it isn't a code."""
    match = CODE_INPUT.fullmatch(re.sub(r"[\s:\-]+", "", str(text or "").upper())[:12])
    if not match:
        return None, None
    return match[1], match[2]


def appeal_url(code: str | None) -> str:
    return f"{APPEAL_START}?code={quote(code)}" if code else APPEAL_START


def _documents(category: str, result: str) -> list[dict]:
    if result == "provider_fix":
        return PROVIDER_FIX_DOCUMENTS
    if result == "not_a_denial":
        return SHARE_DOCUMENTS
    return [{"title": item["title"], "detail": item["detail"]} for item in rules.strong_case(category)]


def page(number: str) -> dict | None:
    """Everything a code page shows, or None for a code we don't have a page for."""
    entry = CODES.get(number)
    if not entry:
        return None
    group = entry["group"]
    code = f"{group}-{number}"
    category = rules.category_for_code(code) or "other"
    result = rules.result_for(category, "post_service")
    title, who, explanation = rules.CATEGORIES.get(category, rules.CATEGORIES["other"])
    result_title, result_detail = RESULTS[result]
    if group == "CO" and category == "patient_share":
        title = explanation = None  # CO-45 is the provider's write-off, so "your share" would be wrong here
    return {
        "number": number,
        "code": code,
        "slug": slug_for(number),
        "group": group,
        "group_name": GROUPS[group][0],
        "group_detail": GROUPS[group][1],
        "name": entry["name"],
        "meaning": entry["meaning"],
        "plain": entry["plain"],
        "steps": entry["steps"],
        "category": category,
        "category_title": title,
        "category_explanation": explanation,
        "who_acts": who,
        "result": result,
        "result_title": result_title,
        "result_detail": result_detail,
        "documents": _documents(category, result),
        "appeal_url": appeal_url(code),
    }


def faqs(info: dict) -> list[dict]:
    """Questions for the page and its FAQ structured data."""
    return [
        {"q": f"What does {info['code']} mean?", "a": f"{info['meaning']} {info['plain']}"},
        {"q": f"Is {info['code']} something I appeal, or does the provider fix it?", "a": f"{info['result_title']}. {info['result_detail']}"},
        {"q": f"What does the {info['group']} in {info['code']} mean?", "a": f"{info['group']} stands for {info['group_name']}. {info['group_detail']}"},
    ]


def all_pages() -> list[dict]:
    return [page(number) for number in sorted(CODES, key=lambda n: (not n.isdigit(), int(n) if n.isdigit() else 0, n))]


def lookup(text: str | None) -> dict | None:
    """The page for a typed code, or a short answer from the app's categories for a code without a page, or None."""
    group, number = parse(text)
    if not number:
        return None
    if number in CODES:
        return page(number)
    category = rules.category_for_code(number)
    if not category:
        return None
    title, who, explanation = rules.CATEGORIES[category]
    result = rules.result_for(category, "post_service")
    code = f"{group}-{number}" if group else number
    return {"code": code, "number": number, "slug": None, "name": title, "plain": explanation, "category": category,
            "result": result, "result_title": RESULTS[result][0], "result_detail": RESULTS[result][1], "steps": [],
            "appeal_url": appeal_url(code)}
