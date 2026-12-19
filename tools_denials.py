"""Two free denial tools: the denial code lookup and the appeal deadline calculator.

The deadline comes from appeal_rules.appeal_deadline, the same function the app uses for a scanned denial.
"""

from __future__ import annotations

from datetime import date
from typing import Any

import appeal_rules as rules
import config
import denial_codes
from tools_deadlines import _fmt, _fmt_relative, parse_date

NOTE = "Informational only, not legal advice. The deadline printed on your own letter is the one that counts."
LOOKUP_SLUG = "denial-code-lookup"
DEADLINE_SLUG = "appeal-deadline-calculator"
PLAN_CHOICES = ["employer", "individual", "medicare_advantage", "medicare", "medicaid", "unknown"]
APP_URL = f"https://apps.apple.com/app/id{config.APP_STORE_ID}" if config.APP_STORE_ID else None


def _secondary() -> tuple[str, str]:
    return ("Get the BillKarma iPhone app", APP_URL) if APP_URL else ("Look up a denial code", f"/tools/{LOOKUP_SLUG}/")


def _cta(headline: str, body: str, primary_label: str = "Appeal this denial") -> dict[str, str]:
    label, url = _secondary()
    return {"headline": headline, "body": body, "primary_label": primary_label, "primary_url": denial_codes.APPEAL_START,
            "secondary_label": label, "secondary_url": url, "footnote": NOTE}


def run_denial_code_lookup(payload: dict[str, Any]) -> tuple[str, str, dict[str, Any]]:
    typed = str(payload.get("code") or "").strip()
    if not typed:
        raise ValueError("Enter the code from your statement, like CO-50.")
    info = denial_codes.lookup(typed)
    if not info:
        return "not_found", f"We don't have {typed[:12]} in our list.", {
            "next_steps": ["Check the legend on your statement (EOB). Some insurers print their own codes.",
                           "Call the number on your insurance card and ask for the full reason, and the plan rule it used, in writing."],
            "all_codes": [f"{config.APP_URL.rstrip('/')}/denial-codes/"],
            "note": NOTE,
        }
    group, _ = denial_codes.parse(typed)
    shown = f"{group}-{info['number']}" if group else info["code"]
    details = {
        "code": shown,
        "what_it_means": info["plain"],
        "who_acts": f"{info['result_title']}. {info['result_detail']}",
        "next_steps": info["steps"] or None,
        "full_page": [f"{config.APP_URL.rstrip('/')}/denial-codes/{info['slug']}/"] if info.get("slug") else None,
        "note": NOTE,
        "appeal_url": denial_codes.appeal_url(shown),
    }
    return info["result"], f"{shown}: {info['name']}.", details


def run_appeal_deadline(payload: dict[str, Any], today: date | None = None) -> tuple[str, str, dict[str, Any]]:
    today = today or date.today()
    plan = str(payload.get("plan_type") or "").strip()
    if plan not in rules.PLAN_TYPES:
        raise ValueError("Choose where your insurance comes from.")
    letter = parse_date(payload.get("letter_date"), "date on your denial letter")
    if letter > today:
        raise ValueError("The letter date is in the future. Check the date printed on the letter.")
    deadline, why = rules.appeal_deadline(plan, letter, None)
    steps = ["If your letter prints an earlier deadline, use that date.",
             "Send the appeal in a way you can prove, like certified mail or fax with a confirmation page, and keep a copy.",
             "If you need the care urgently, ask for an expedited (fast) appeal. Most plans must decide those within 72 hours."]
    if plan == "medicaid":
        steps.insert(0, "Medicaid appeal deadlines vary by state. Check the deadline printed on your letter.")
        state = "medicaid"
    elif deadline < today:
        steps.insert(0, "Ask the plan whether it accepts late appeals for good cause, and check whether your letter gives a later date.")
        state = "passed"
    else:
        state = "open"
    summary = (f"Your internal appeal is due by {_fmt(deadline)}." if state != "passed"
               else f"The usual deadline for this plan type was {_fmt(deadline)}.")
    details = {
        "letter_date": _fmt(letter),
        "plan_type": rules.PLAN_TYPES[plan],
        "appeal_by": _fmt_relative(deadline, today),
        "why_this_date": why,
        "next_steps": steps,
        "note": NOTE,
    }
    return state, summary, details


DENIAL_TOOLS: list[dict[str, Any]] = [
    {
        "slug": LOOKUP_SLUG,
        "title": "Denial Code Lookup",
        "category": "Insurance problems",
        "description": "Type the code from your insurance statement, like CO-50 or PR-204, and see what it means and what to do next.",
        "keywords": ["denial code lookup", "CO-50 denial code", "claim adjustment reason code lookup"],
        "inline_nudge": "The two letters in front matter: CO usually means the provider absorbs the amount, PR means it is your share.",
        "form_fields": [{"name": "code", "label": "Code from your statement", "type": "text", "placeholder": "e.g. CO-50"}],
        "lead_magnet": {"key": "appeal_kit", "title": "Insurance Denial Appeal Kit",
                        "description": "Deadline tracker, required documents checklist, and sample letters.", "button_label": "Send Me the Kit"},
        "ctas": {
            "appeal": _cta("This is a decision you can appeal.", "Ask your plan to look again before the deadline on your letter."),
            "provider_fix": _cta("This is usually the provider's fix.",
                                 "Ask the provider's office to send a corrected claim. If they say the claim was right, you can appeal."),
            "not_a_denial": _cta("This line is usually your share, not a denial.",
                                 "Check the math against your plan. If you think it was processed wrong, you can still appeal."),
            "not_found": _cta("We couldn't match that code.", "Your denial letter gives the reason in words. Start your appeal from the letter."),
        },
    },
    {
        "slug": DEADLINE_SLUG,
        "title": "Appeal Deadline Calculator",
        "category": "Insurance problems",
        "description": "Enter your plan type and the date on your denial letter to see the last day to file an internal appeal.",
        "keywords": ["insurance appeal deadline", "how long to appeal insurance denial", "180 day appeal deadline"],
        "inline_nudge": "Job-based and marketplace plans give at least 180 days. Medicare Advantage gives 65. The date on your own letter wins if it is earlier.",
        "form_fields": [
            {"name": "plan_type", "label": "Where your insurance comes from", "type": "select", "options": PLAN_CHOICES,
             "option_labels": rules.PLAN_TYPES},
            {"name": "letter_date", "label": "Date on the denial letter", "type": "date"},
        ],
        "lead_magnet": {"key": "appeal_kit", "title": "Insurance Denial Appeal Kit",
                        "description": "Deadline tracker, required documents checklist, and sample letters.", "button_label": "Send Me the Kit"},
        "ctas": {
            "open": _cta("You still have time to appeal.", "Start now so you are not racing the deadline."),
            "passed": _cta("The usual deadline has passed.", "Check your letter for its own date, and ask the plan about late appeals for good cause."),
            "medicaid": _cta("Check the date on your Medicaid letter.", "States set their own Medicaid deadlines. Start your appeal from the letter."),
        },
    },
]
