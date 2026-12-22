"""State external review: who runs the independent review after a plan's final no, and its deadline, timing and fee.

data/published/state_external_review.json holds what official pages (state agencies, state law, CMS, HealthCare.gov)
say for each state, with the URL each fact came from; see state_external_review_README.md there. A fact we couldn't
confirm is null, and the page shows the federal minimum and says to check with the state. Contacts not in that file
come from state_help.csv (insurer_stats.state_help). Nothing here says how a review will turn out.
"""

from __future__ import annotations

import csv
import json
from functools import lru_cache
from pathlib import Path

import insurer_denial_pages
import insurer_stats
from state_rights import STATE_NAMES

DATA = Path(__file__).parent / "data" / "published" / "state_external_review.json"
CHECKED_ON = "2026-12-18"
CMS_STATUS_URL = "https://www.cms.gov/cciio/resources/files/external_appeals"
HEALTHCARE_GOV_URL = "https://www.healthcare.gov/appeal-insurance-company-decision/external-review/"
FEDERAL_RULE_URL = "https://www.ecfr.gov/current/title-45/section-147.136"
FEDERAL_REVIEW_PHONE = "888-866-6205"  # HHS-administered external review, per HealthCare.gov
LABOR_DEPARTMENT_PHONE = "1-866-444-3272"  # EBSA, for job-based plans
LABOR_DEPARTMENT_URL = "https://www.dol.gov/agencies/ebsa"

# The federal minimums, shown when a state's own figure isn't confirmed. Source: HealthCare.gov and 45 CFR 147.136.
FEDERAL_DEFAULT = {
    "deadline": "At least 4 months after the final internal denial",
    "expedited": "72 hours or less",
    "standard": "45 days",
    "fee": "Under federal rules, any fee can't be more than $25 (there is none under the HHS-administered process)",
}
FACTS = (("deadline", "Deadline to ask"), ("expedited", "Expedited (urgent) decision"),
         ("standard", "Standard decision"), ("fee", "Fee"))
KEY_FACTS = ("who", "deadline", "expedited", "fee")


def slugify(name: str) -> str:
    return name.lower().replace(" ", "-")


@lru_cache(maxsize=1)
def _rows() -> dict[str, dict]:
    return {row["state"]: row for row in json.loads(DATA.read_text())}


@lru_cache(maxsize=1)
def _help_rows() -> dict[str, dict]:
    with insurer_stats.STATE_HELP.open(newline="") as handle:
        return {row["state"]: row for row in csv.DictReader(handle)}


def is_confirmed(row: dict) -> bool:
    """True when who runs it, the deadline, the expedited time and the fee all come from an official page."""
    return all(row.get(key) is not None for key in KEY_FACTS)


def _summary(code: str) -> dict:
    row = _rows()[code]
    help_row = insurer_stats.state_help(code) or {}
    name = STATE_NAMES[code]
    return {
        "code": code,
        "name": name,
        "slug": slugify(name),
        "federal": _help_rows()[code]["external_review_process"] == "federal",
        "department": f"the {help_row['regulator']}" if help_row.get("regulator") else f"the {name} insurance department",
        "deadline": row["deadline"],
        "longer": row["longer"],
        "expedited": row["expedited"],
        "fee": row["fee"],
        "confirmed": is_confirmed(row),
    }


def all_states() -> list[dict]:
    return sorted((_summary(code) for code in _rows()), key=lambda item: item["name"])


def _code_for(slug: str) -> str | None:
    return next((code for code, name in STATE_NAMES.items() if slugify(name) == slug and code in _rows()), None)


def _facts(row: dict, name: str, contact: str) -> list[dict]:
    facts = []
    for key, label in FACTS:
        if row[key] is None:
            facts.append({"label": label, "value": FEDERAL_DEFAULT[key], "confirmed": False, "source": HEALTHCARE_GOV_URL,
                          "check": f"This is the federal rule. We couldn't confirm {name}'s own figure, so check with {contact}."})
        else:
            facts.append({"label": label, "value": row[key], "confirmed": True, "source": row["sources"][key], "check": None})
    return facts


def _insurers(code: str) -> list[dict]:
    return [{"insurer": page["insurer"], "slug": page["slug"]} for page in insurer_denial_pages.all_pages()
            if any(item["state"] == code for item in page["states"])]


def page(slug: str) -> dict | None:
    code = _code_for(slug)
    if not code:
        return None
    row = _rows()[code]
    summary = _summary(code)
    help_row = insurer_stats.state_help(code) or {}
    contact = row["contact"] or summary["department"]
    phone = row["phone"] or help_row.get("phone")
    request_url = row["request_url"] or help_row.get("external_review_url") or help_row.get("complaint_url")
    sources = list(dict.fromkeys([*row["sources"].values(), CMS_STATUS_URL, HEALTHCARE_GOV_URL, FEDERAL_RULE_URL,
                                  *filter(None, _help_rows()[code]["source_urls"].split(";"))]))
    return {
        **summary,
        "who": row["who"],
        "who_source": row["sources"].get("who"),
        "contact": contact,
        "phone": phone,
        "request_url": request_url,
        "note": row["note"],
        "facts": _facts(row, summary["name"], contact),
        "insurers": _insurers(code),
        "sources": sources,
        "checked_on": CHECKED_ON,
    }


def faqs(info: dict) -> list[dict]:
    value = {fact["label"]: fact["value"] for fact in info["facts"]}
    deadline, expedited, fee = value["Deadline to ask"], value["Expedited (urgent) decision"], value["Fee"]
    return [
        {"q": f"How long do I have to ask for an external review in {info['name']}?",
         "a": (f"{deadline}. " if info["deadline"] else f"We couldn't confirm {info['name']}'s own deadline; the federal minimum is 4 months, so check with {info['contact']}. ")
              + "Go by the date on your plan's final denial letter, and ask as early as you can."},
        {"q": f"How fast is an expedited external review in {info['name']}?",
         "a": f"{expedited}. Expedited review is for cases where waiting could seriously harm your health; your doctor usually has to say so."},
        {"q": f"Does external review cost anything in {info['name']}?", "a": f"{fee}."},
        {"q": "Does state external review cover my job-based plan?",
         "a": "Only if your employer buys the plan from an insurer (a fully insured plan). Self-funded employer plans use federal "
              "external review rules instead, through a review organization the plan contracts with. Ask HR or check your plan documents."},
    ]
