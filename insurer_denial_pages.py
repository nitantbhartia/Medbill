"""Insurer denial pages: the CMS Transparency in Coverage numbers the app shows (insurer_stats), grouped by brand.

Only brands with at least one state row that has a real rate get a page (enough claims, nothing suppressed). Numbers
are what each insurer reported to CMS for its HealthCare.gov plans; nothing here predicts how an appeal will go.
"""

from __future__ import annotations

import re
from functools import lru_cache

import config
import insurer_appeal_contacts
import insurer_policies
import insurer_stats

MIN_APPEALS_FOR_RATE = 20  # the same floor insurer_stats.for_insurer uses before it shows an overturn rate


def slugify(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def _state_row(row: dict) -> dict | None:
    number = insurer_stats._number
    claims, denied = number(row.get("in_network_claims")), number(row.get("in_network_denied"))
    if not claims or claims < insurer_stats.MIN_CLAIMS or denied is None or not row.get("in_network_denial_rate"):
        return None  # a blank rate with counts present is one the data file withheld as a likely reporting error
    filed, overturned = number(row.get("internal_appeals_filed")), number(row.get("internal_appeals_overturned"))
    return {
        "state": row["state"],
        "issuer_name": row.get("issuer_name"),
        "claims": int(claims),
        "denied": int(denied),
        "denial_rate": denied / claims,
        "appeals_filed": int(filed) if filed is not None else None,
        "appeals_overturned": int(overturned) if overturned is not None else None,
        "overturn_rate": overturned / filed if filed and overturned is not None and filed >= MIN_APPEALS_FOR_RATE else None,
        "policy": insurer_policies.page_for(row.get("marketplace_brand") or row.get("issuer_name"), "individual", row["state"]),
        "state_help": insurer_stats.state_help(row["state"]),
    }


@lru_cache(maxsize=4)
def brands(year: int) -> dict[str, dict]:
    """Each brand's state rows and totals for one claims year, keyed by slug."""
    pages: dict[str, dict] = {}
    for row in insurer_stats.rows_for_year(year):
        brand = (row.get("marketplace_brand") or row.get("issuer_name") or "").strip()
        state_row = _state_row(row) if brand else None
        if not state_row:
            continue
        page = pages.setdefault(slugify(brand), {"insurer": brand, "slug": slugify(brand), "year": year, "states": []})
        page["states"].append(state_row)
    for page in pages.values():
        page["states"].sort(key=lambda item: item["state"])
        claims = sum(item["claims"] for item in page["states"])
        denied = sum(item["denied"] for item in page["states"])
        page["claims"], page["denied"], page["denial_rate"] = claims, denied, denied / claims
    return dict(sorted(pages.items()))


def _pages() -> dict[str, dict]:
    _, year = insurer_stats._rows()
    return brands(year) if year else {}


def all_pages() -> list[dict]:
    return list(_pages().values())


def page(slug: str) -> dict | None:
    found = _pages().get(slug)
    if not found:
        return None
    overall = insurer_stats.national()
    policies: dict[str, dict] = {}
    for row in found["states"]:
        if row["policy"]:
            policies.setdefault(row["policy"]["url"], {**row["policy"], "states": []})["states"].append(row["state"])
    helpers = {row["state"]: row["state_help"] for row in found["states"] if row["state_help"] and row["state_help"]["regulator"]}
    return {**found, "national": overall, "comparison": _comparison(found["denial_rate"], overall),
            "policies": list(policies.values()), "state_help": list(helpers.values()),
            "appeal_contacts": insurer_appeal_contacts.for_slug(slug), "filing_days": config.APPEAL_FILING_DAYS,
            "source": insurer_stats.SOURCE, "source_url": insurer_stats.SOURCE_URL}


def _comparison(rate: float, overall: dict | None) -> str | None:
    """The same wording and bands as insurer_stats.for_insurer."""
    if not overall:
        return None
    national = overall["denial_rate"]
    return "higher than" if rate > national * 1.15 else "lower than" if rate < national * 0.85 else "about the same as"


def faqs(info: dict) -> list[dict]:
    year = info["year"]
    states = ", ".join(sorted({item["state"] for item in info["states"]}))
    answer = (f"In {year}, {info['insurer']} reported denying {info['denied']:,} of {info['claims']:,} in-network claims "
              f"({info['denial_rate']:.1%}) on its HealthCare.gov plans in {states}, according to {insurer_stats.SOURCE}.")
    return [
        {"q": f"How often does {info['insurer']} deny claims?", "a": answer},
        {"q": f"How do I appeal a {info['insurer']} denial?", "a": _appeal_answer(info)},
    ]


def _appeal_answer(info: dict) -> str:
    days = config.APPEAL_FILING_DAYS
    answer = (f"Ask for an internal appeal in writing before the deadline on your denial letter: at least {days['individual']} days "
              f"for marketplace and job-based plans, {days['medicare_advantage']} days for Medicare Advantage. Include the denial, "
              "a letter from your doctor and your records. ")
    contact = insurer_appeal_contacts.single_mail(info.get("appeal_contacts"))
    if contact:
        answer += (f"{info['insurer']}'s website lists this appeals address for {_plan_label(contact)}: {contact['mail']} "
                   f"(checked {contact['checked_label']}). ")
    answer += ("Use the address or fax on your denial letter if it's different, because plans often use different addresses for "
               "different products. If the plan says no again, you can ask for an independent external review.")
    return answer


def _plan_label(contact: dict) -> str:
    states = contact.get("states") or []
    return f"{contact['plan']} in {', '.join(states)}" if states else contact["plan"]
