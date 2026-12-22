"""What happened after the insurer answered: a partial yes, a request for information, a second appeal, and outside review.

The rules are in appeal_outcome_rules.py. This file keeps the facts the person gives (never guessed: a date they don't have
stays empty) and turns them into the one stage the app and the website show. Every change keeps what was there before, so a
wrong entry can be undone.
"""

from __future__ import annotations

import json
from datetime import date, timedelta

import appeal_outcome_rules as outcome_rules
import appeal_rules as rules
import config
from db import get_db

# What each event may change. Undo puts these back.
REVIEW_FIELDS = ("review_accepted_on", "review_refused_on", "review_refused_reason", "review_decision", "review_decided_on",
                 "review_amount", "review_act_by")
INFO_FIELDS = ("info_items_json", "info_due", "info_sent_on")
PART_FIELDS = ("approved_part", "remaining_part", "amount_remaining", "remaining_closed_on", "another_appeal", "next_level_printed")
UNDO_LABELS = {
    "sent": "I sent it", "decision": "Their answer", "second_appeal": "I sent a second appeal", "next_level": "Independent review requested",
    "review": "Independent review news", "info_sent": "I sent what they asked for", "remaining_closed": "I'm not contesting the rest",
}
STAGES = ("preparing", "waiting", "info_needed", "info_sent", "partial", "partial_closed", "denied_again", "paid",
          "review_requested", "review_accepted", "review_refused", "review_won", "review_partly", "review_lost")


def _date(value) -> date | None:
    try:
        return date.fromisoformat(str(value)[:10]) if value else None
    except ValueError:
        return None


def _iso(day: date | None) -> str | None:
    return day.isoformat() if day else None


def _pretty(day: date | None) -> str:
    return day.strftime("%b %-d, %Y") if day else ""


def _money(value: float | None) -> str:
    return f"${value:,.0f}" if value == round(value or 0) else f"${value:,.2f}"


def _today() -> date:
    import device_appeals
    return device_appeals._today()


# ---------------------------------------------------------------- reading a case


def rounds(case: dict) -> list[dict]:
    """Appeals to the plan before this one, oldest first."""
    return json.loads(case.get("rounds_json") or "[]")


def level(case: dict) -> int:
    return len(rounds(case)) + 1


def info_items(case: dict) -> list[dict]:
    return json.loads(case.get("info_items_json") or "[]")


def scope(case: dict) -> dict | None:
    """The part still in dispute when the plan approved some of it: {approved, remaining, amount}. None when it's the whole claim."""
    source = case if case.get("decision") == "partial" else next((item for item in reversed(rounds(case)) if item.get("decision") == "partial"), None)
    if not source:
        return None
    return {"approved": source.get("approved_part"), "remaining": source.get("remaining_part"), "amount": source.get("amount_remaining"),
            "paid": source.get("amount_paid"), "on": source.get("decision_on")}


def at_stake(case: dict) -> float | None:
    """The money this round is about: the whole denial, or what was left after an earlier partial yes."""
    earlier = next((item for item in reversed(rounds(case)) if item.get("decision") == "partial"), None)
    return (earlier.get("amount_remaining") if earlier else None) or (None if earlier else case.get("amount_denied"))


def review(case: dict) -> dict | None:
    """The outside review: when it was asked for and where it stands. A scanned final no goes straight to it, so there
    "sent" means asked, and an older app records the reviewer's answer as the decision."""
    final = bool(case.get("is_final_decision"))
    asked = case.get("next_level_on") or (case.get("sent_on") if final else None)
    if not asked:
        return None
    status, on, amount = "requested", asked, None
    if case.get("review_decision"):
        status, on, amount = case["review_decision"], case.get("review_decided_on"), case.get("review_amount")
    elif final and case.get("decision") in ("paid", "partial", "no"):
        status = {"paid": "won", "partial": "partly", "no": "lost"}[case["decision"]]
        on, amount = case.get("decision_on"), case.get("amount_paid")
    elif case.get("review_refused_on"):
        status, on = "refused", case["review_refused_on"]
    elif case.get("review_accepted_on"):
        status, on = "accepted", case["review_accepted_on"]
    return {"status": status, "on": on, "asked_on": asked, "accepted_on": case.get("review_accepted_on"), "amount": amount}


def stage(case: dict) -> str:
    """The one place this appeal is at."""
    if found := review(case):
        return f"review_{found['status']}"
    decision = case.get("decision")
    if decision == "more_info":
        return "info_sent" if case.get("info_sent_on") else "info_needed"
    if decision == "partial":
        return "partial_closed" if case.get("remaining_closed_on") else "partial"
    if decision == "no":
        return "denied_again"
    if decision == "paid":
        return "paid"
    return "waiting" if case.get("sent_on") else "preparing"


def route(case: dict) -> str:
    if case.get("is_final_decision"):
        return "automatic" if case.get("plan_type") in outcome_rules.AUTOMATIC_PLANS else "external"
    return outcome_rules.route(case.get("plan_type"), case.get("another_appeal"), level(case))


def kind(case: dict) -> str:
    return outcome_rules.plan_kind(case.get("plan_type"), case.get("plan_funding"))


def next_deadline(case: dict) -> tuple[date | None, str]:
    """The last day for the next step after a no or a partial yes."""
    if case.get("is_final_decision") and case.get("decision") is None:
        import device_appeals
        return device_appeals.deadline(case)
    return outcome_rules.next_deadline(case.get("plan_type"), route(case), _date(case.get("decision_on")), _date(case.get("next_level_printed")),
                                       case.get("insurer_state"), case.get("plan_funding"))


def decision_days(case: dict) -> int:
    return outcome_rules.second_appeal_days(case["timing"]) if level(case) > 1 else rules.decision_days(case["timing"], case.get("plan_type"))


def decision_due(case: dict) -> date | None:
    """When the plan must answer the appeal it has now."""
    sent = _date(case.get("sent_on"))
    if not sent:
        return None
    extra = outcome_rules.extra_days(case.get("plan_type"), case["timing"]) if case.get("decision") == "more_info" else 0
    # The time runs from the day the plan gets the appeal, so a mailed one is not late until the post has had its days too.
    posted = config.MAIL_TRANSIT_DAYS if case.get("sent_channel") == "mail" else 0
    return sent + timedelta(days=decision_days(case) + extra + posted)


def review_due(case: dict) -> date | None:
    found = review(case)
    if not found or found["status"] not in ("requested", "accepted"):
        return None
    start = _date(found["accepted_on"]) or _date(found["asked_on"])
    return outcome_rules.review_due(case.get("plan_type"), case["timing"], start)


# ---------------------------------------------------------------- what the person sees


def next_level_title(case: dict) -> tuple[str, str]:
    title, detail = rules.NEXT_LEVEL.get(case.get("plan_type"), rules.NEXT_LEVEL["unknown"])
    if route(case) == "internal":
        return "A second appeal to your plan", "Someone who wasn't part of the first decision looks at it. You can still ask for an independent review after this."
    if case.get("decision") == "partial":
        detail = detail.replace("If your plan still says no, it", "Your plan")
    return title, detail


def steps(case: dict) -> list[dict]:
    """The timeline after the appeal went out. The current one is the first that is "now" or "late"."""
    now, today, found = stage(case), _today(), []

    def add(key, title, detail="", on=None, state="done"):
        found.append({"key": key, "title": title, "detail": detail, "on": on, "state": state})

    decided = case.get("decision_on")
    plan_answered = case.get("decision") and not case.get("is_final_decision")
    if now in ("info_needed", "info_sent"):
        due = _date(case.get("info_due"))
        if now == "info_needed":
            late = bool(due and due < today)
            add("info", "Send what they asked for", f"By {_pretty(due)}" if due else "Add the date from their letter", _iso(due), "late" if late else "now")
            add("decision", "They decide", "", None, "later")
        else:
            add("info", "You sent what they asked for", "", case.get("info_sent_on"))
            by = decision_due(case)
            late = bool(by and by < today)
            add("decision", "Their decision is late" if late else "Decision due", f"By {_pretty(by)}" if by else "", _iso(by), "late" if late else "now")
        return found
    if plan_answered:
        import device_appeals
        paid = case.get("amount_paid")
        add("decision", device_appeals.DECISIONS.get(case["decision"], "They decided"), f"Paid {_money(paid)}" if paid else "", decided)
    title, detail = next_level_title(case)
    by, _ = next_deadline(case)
    way = route(case)
    if now in ("partial", "denied_again"):
        if way == "automatic":
            add("next_level", "Your plan sends it to Medicare's reviewer" if now == "denied_again" else "Your plan sends the rest to Medicare's reviewer",
                "Watch for their letter", None, "now")
        else:
            late = bool(by and by < today)
            add("next_level", title if now == "denied_again" else f"Contest the rest: {title[0].lower()}{title[1:]}",
                f"Ask by {_pretty(by)}" if by else "Check your letter for the date", _iso(by), "late" if late else "now")
    elif now.startswith("review_"):
        news = review(case)
        add("next_level", "Your plan sent your case on" if way == "automatic" else "Independent review requested", "", news["asked_on"])
        if news["accepted_on"] and news["status"] != "refused":
            add("review", "The reviewer took your case", "", news["accepted_on"])
        if news["status"] in ("requested", "accepted"):
            due = review_due(case)
            late = bool(due and due < today)
            add("review", "Independent review is late" if late else "Independent review decision",
                f"Usually by {_pretty(due)}" if due else "They'll write to you", _iso(due), "late" if late else "now")
        elif news["status"] == "refused":
            open_until = by if by and by >= today else None
            add("review", "Turned down for independent review", f"You can fix it and ask again by {_pretty(open_until)}" if open_until else "See who can help",
                _iso(open_until), "now")
        else:
            amount = f"{_money(news['amount'])}" if news["amount"] else ""
            add("review", outcome_rules.OUTCOME[news["status"]], amount, news["on"])
            act = _act_by(case)
            if news["status"] == "won":
                add("new_bill", "Watch for the new bill", "Usually 30 to 60 days", None, "now")
            else:
                add("options", "Your options now", f"Next step by {_pretty(act)}" if act and act >= today else "", _iso(act) if act and act >= today else None, "now")
    if now in ("paid", "partial_closed"):
        add("new_bill", "Watch for the new bill", "Usually 30 to 60 days", None, "now")
    return found


def _act_by(case: dict) -> date | None:
    """The date for the step after a no from the reviewer: the one on their letter, or Medicare's own 60 days."""
    if printed := _date(case.get("review_act_by")):
        return printed
    found = review(case)
    if found and found["status"] in ("lost", "partly") and kind(case) in ("medicare", "medicare_advantage") and _date(found["on"]):
        return _date(found["on"]) + timedelta(days=outcome_rules.MEDICARE_HEARING_DAYS)
    return None


# An app from before these stages knows a fixed list of current steps. Each new one reads as the closest old one.
OLD_STEP = {"info": "decision", "review": "next_level", "options": "next_level"}


def current_step(key: str) -> str:
    return OLD_STEP.get(key, key)


def _state_review(state: str | None) -> dict | None:
    """What the state's own page says about outside review, for plans it oversees."""
    import state_external_review
    from state_rights import STATE_NAMES
    name = STATE_NAMES.get((state or "").upper())
    info = state_external_review.page(state_external_review.slugify(name)) if name else None
    if not info:
        return None
    facts = {item["label"]: item for item in info["facts"]}
    shown = [{"label": label, "value": facts[label]["value"]} for label in ("Deadline to ask", "Standard decision", "Fee")
             if label in facts and facts[label]["confirmed"]]
    return {"state": info["code"], "name": info["name"], "who": info["who"], "facts": shown, "note": info["note"], "phone": info["phone"],
            "url": info["request_url"], "page": f"/external-review/{info['slug']}/"}


def view(case: dict) -> dict:
    """The fields the case page adds for what happened after the answer."""
    import insurer_stats
    today = _today()
    now, way, plan = stage(case), route(case), kind(case)
    by, why = next_deadline(case)
    state_help = insurer_stats.state_help(case.get("insurer_state"))
    decision, found = case.get("decision"), review(case)
    part = scope(case)
    due = _date(case.get("info_due"))
    outside = None
    if found or decision in ("no", "partial") or case.get("is_final_decision"):
        status = found["status"] if found else None
        facts = outcome_rules.review_facts(plan)
        act = _act_by(case)
        outside = {
            **facts, "status": status, "asked_on": found["asked_on"] if found else None, "accepted_on": found["accepted_on"] if found else None,
            "decided_on": found["on"] if status in ("won", "partly", "lost") else None, "amount": found["amount"] if found else None,
            "refused_on": case.get("review_refused_on") if status == "refused" else None,
            "refused_reason": case.get("review_refused_reason") if status == "refused" else None,
            "accept_by": _iso(outcome_rules.acceptance_due(plan, _date(found["asked_on"]))) if status == "requested" else None,
            "due": _iso(review_due(case)), "eligibility": outcome_rules.eligibility_note(plan, case.get("category") or "") if status in (None, "requested") else None,
            "meaning": {"requested": facts["how"] if way == "automatic" else "You asked. Next they check that your case qualifies, then a reviewer decides.",
                        "accepted": facts["accepted"], "refused": outcome_rules.refusal_meaning(plan, case.get("review_refused_reason")),
                        "won": outcome_rules.won_next(plan, case["timing"]), "partly": outcome_rules.won_next(plan, case["timing"], partly=True),
                        "lost": "You may still have choices. None of them is certain."}.get(status),
            "options": outcome_rules.options_after_no(plan, _date(found["on"]), state_help, _date(case.get("review_act_by"))) if status in ("lost", "partly")
            else outcome_rules.refusal_help(plan, state_help) if status == "refused" else [],
            "act_by": _iso(act), "can_ask_again": status == "refused" and way != "automatic" and not (by and by < today),
            "state": _state_review(case.get("insurer_state")) if plan in ("insured", "individual", "employer") else None,
        }
    undo = last_undoable(case["id"])
    return {
        "stage": now, "level": level(case), "plan_kind": plan, "plan_funding": case.get("plan_funding"),
        "fundings": [{"key": key, "label": label} for key, label in outcome_rules.FUNDING.items()] if case.get("plan_type") == "employer" else [],
        "asks_another_appeal": outcome_rules.may_have_second_appeal(case.get("plan_type"), level(case)) and not case.get("is_final_decision"),
        "another_appeal": case.get("another_appeal"), "amount_at_stake": at_stake(case),
        "route": way, "next_level_printed": case.get("next_level_printed"),
        "partial": {"approved": part["approved"], "remaining": part["remaining"], "amount_remaining": part["amount"], "amount_paid": part["paid"],
                    "can_contest": outcome_rules.partial_meaning(case.get("plan_type")), "share_note": outcome_rules.SHARE_NOTE,
                    "closed_on": case.get("remaining_closed_on")} if part else None,
        "info_request": {"items": info_items(case), "due": _iso(due), "days_left": (due - today).days if due else None,
                         "sent_on": case.get("info_sent_on"), "clock_note": outcome_rules.clock_note(case.get("plan_type"), case["timing"])}
        if decision == "more_info" else None,
        "info_choices": [{"key": key, "label": item[0]} for key, item in outcome_rules.INFO_ITEMS.items()],
        "outside_review": outside,
        "refusal_reasons": [{"key": key, "label": label} for key, label in outcome_rules.REFUSALS.items()],
        "earlier_appeals": [{"sent_on": item.get("sent_on"), "decision": item.get("decision"), "decision_on": item.get("decision_on"),
                             "amount_paid": item.get("amount_paid")} for item in rounds(case)],
        "undo": undo, "next_deadline_why": why if decision in ("no", "partial") else None,
        "next_days_left": (by - today).days if by and decision in ("no", "partial") else None,
    }


# ---------------------------------------------------------------- recording what happened


class Wrong(ValueError):
    """The person has to change something: the message is for them."""


class NotNow(ValueError):
    """This doesn't fit where the appeal is."""


def _text(payload: dict, key: str, limit: int = 300) -> str | None:
    return " ".join(str(payload.get(key) or "").split())[:limit] or None


def _amount(payload: dict, key: str) -> float | None:
    value = payload.get(key)
    if value in (None, ""):
        return None
    try:
        value = round(float(str(value).replace("$", "").replace(",", "")), 2)
    except ValueError:
        raise Wrong("Enter the amount as a number.") from None
    if not 0 <= value < 10_000_000:
        raise Wrong("Enter the amount as a number.")
    return value


def _act_date(payload: dict, key: str, after: date | None) -> date | None:
    """A date printed on their letter to act by. Later than the letter, and not a typo years away."""
    value = payload.get(key)
    if value in (None, ""):
        return None
    day = _date(value)
    if not day:
        raise Wrong("Choose a date.")
    if after and day < after:
        raise Wrong("The date to act by is before the date of their letter. Check both.")
    if day > _today() + timedelta(days=2 * 366):
        raise Wrong("That date is years away. Check it on the letter.")
    return day


def _items(payload: dict, kept: list[dict]) -> list[dict]:
    """The things they asked for: known keys, then anything in the person's own words. Ticks already made stay."""
    chosen = payload.get("info_items") or []
    custom = payload.get("info_other") or []
    if isinstance(chosen, str):
        chosen = [chosen]
    if isinstance(custom, str):
        custom = [custom]
    if not isinstance(chosen, list) or not isinstance(custom, list) or any(key not in outcome_rules.INFO_ITEMS for key in chosen):
        raise Wrong("Choose what they asked for.")
    done = {item["label"] for item in kept if item.get("done")}
    found = [{"key": key, "label": outcome_rules.INFO_ITEMS[key][0], "role": outcome_rules.INFO_ITEMS[key][2]} for key in dict.fromkeys(chosen)]
    words = [text for text in dict.fromkeys(" ".join(str(item or "").split())[:160] for item in custom) if text][:outcome_rules.MAX_CUSTOM_ITEMS]
    found += [{"key": f"other-{index}", "label": text, "role": "requested"} for index, text in enumerate(words, 1)]
    return [{**item, "done": item["label"] in done} for item in found]


def decision(case: dict, payload: dict, on: date) -> dict:
    """The plan's answer. Recording it again corrects it: what no longer fits is cleared."""
    import device_appeals
    answer = payload.get("decision")
    if answer not in device_appeals.DECISIONS:
        raise Wrong("Choose what they decided.")
    sent = _date(case.get("sent_on"))
    if not sent:
        raise NotNow("Mark your appeal as sent first.")
    if on < sent:
        raise Wrong("That's before you sent your appeal. Use the date on their new letter.")
    paid = payload.get("amount_paid")
    paid = round(float(paid), 2) if isinstance(paid, (int, float)) and not isinstance(paid, bool) and paid >= 0 else (
        _amount(payload, "amount_paid") if isinstance(paid, str) else None)
    fields = {"decision": answer, "decision_on": on.isoformat(), "amount_paid": paid if answer in ("paid", "partial") else None}
    same = answer == case.get("decision")
    if answer == "partial":
        for key in ("approved_part", "remaining_part"):
            if key in payload or not same:
                fields[key] = _text(payload, key)
        if "amount_remaining" in payload or not same:
            fields["amount_remaining"] = _amount(payload, "amount_remaining")
    else:
        fields.update(approved_part=None, remaining_part=None, amount_remaining=None)
    if answer in ("partial", "no"):
        if "act_by" in payload or not same:
            fields["next_level_printed"] = _iso(_act_date(payload, "act_by", on))
        if "another_appeal" in payload or not same:
            another = payload.get("another_appeal")
            fields["another_appeal"] = another if another in ("yes", "no", "unsure") else None
    else:
        fields.update(next_level_printed=None, another_appeal=None)
    if answer == "more_info":
        if not same or any(key in payload for key in ("info_items", "info_other")):
            fields["info_items_json"] = json.dumps(_items(payload, info_items(case) if same else []))
        if not same or "info_due" in payload:
            fields["info_due"] = _iso(_act_date(payload, "info_due", on))
        if not same:
            fields["info_sent_on"] = None
    else:
        fields.update(dict.fromkeys(INFO_FIELDS))
    if not same:
        fields["remaining_closed_on"] = None
    if answer not in ("partial", "no"):
        # Not a no any more: an outside review of it no longer exists.
        fields.update({"next_level_on": None, **dict.fromkeys(REVIEW_FIELDS)})
    return fields


def info_details(case: dict, payload: dict) -> dict:
    """What they asked for and the date on their letter, added or corrected later."""
    if case.get("decision") != "more_info":
        raise NotNow("This is for when they ask for more information.")
    fields = {}
    if "info_items" in payload or "info_other" in payload:
        fields["info_items_json"] = json.dumps(_items(payload, info_items(case)))
    if "info_due" in payload:
        fields["info_due"] = _iso(_act_date(payload, "info_due", _date(case.get("decision_on"))))
    return fields


def info_item(case: dict, payload: dict) -> dict:
    if case.get("decision") != "more_info":
        raise NotNow("This is for when they ask for more information.")
    items = info_items(case)
    item = next((item for item in items if item["key"] == payload.get("item")), None)
    if not item:
        raise Wrong("That isn't on the list any more.")
    item["done"] = payload.get("done") is not False
    return {"info_items_json": json.dumps(items)}


def info_sent(case: dict, on: date) -> dict:
    if case.get("decision") != "more_info":
        raise NotNow("This is for when they ask for more information.")
    _not_before(on, case.get("decision_on"), "That's before their letter. Check the date.")
    return {"info_sent_on": on.isoformat()}


def next_level(case: dict, on: date) -> dict:
    """The person asked for the outside review, or their Medicare plan told them it sent the case. Asking again after being
    turned down starts it over."""
    if case.get("decision") not in ("no", "partial") and not case.get("is_final_decision"):
        raise NotNow("This is for after they say no again.")
    _not_before(on, case.get("decision_on") or (case.get("letter_date") if case.get("is_final_decision") else None),
                "That's before their decision. Check the date.")
    return {"next_level_on": on.isoformat(), "remaining_closed_on": None, **dict.fromkeys(REVIEW_FIELDS)}


def remaining_closed(case: dict, on: date) -> dict:
    if stage(case) != "partial":
        raise NotNow("This is for after they pay part of it.")
    return {"remaining_closed_on": on.isoformat()}


def second_appeal(case: dict, payload: dict, on: date) -> dict:
    """A second appeal to the same plan went out: the clock starts again, and the first answer moves into the history."""
    import device_appeals
    if stage(case) not in ("partial", "denied_again", "partial_closed") or not outcome_rules.may_have_second_appeal(case.get("plan_type"), level(case)):
        raise NotNow("Your plan doesn't take another appeal at this point.")
    if payload.get("channel") not in device_appeals.CHANNELS or payload.get("channel") == "mail":
        raise Wrong("Choose how you sent it.")
    _not_before(on, case.get("decision_on"), "That's before their decision. Check the date.")
    kept = {key: case.get(key) for key in ("sent_on", "sent_channel", "decision", "decision_on", "amount_paid", "approved_part", "remaining_part",
                                           "amount_remaining", "next_level_printed", "another_appeal")}
    return {"rounds_json": json.dumps([*rounds(case), kept]), "sent_on": on.isoformat(), "sent_channel": payload["channel"], "decision": None,
            "decision_on": None, "amount_paid": None, "next_level_on": None, **dict.fromkeys(PART_FIELDS), **dict.fromkeys(INFO_FIELDS)}


def review_news(case: dict, payload: dict, on: date) -> dict:
    """The outside reviewer took it, turned it down, or decided. The latest news replaces a wrong entry."""
    status = payload.get("status")
    if status not in outcome_rules.REVIEW_STATUSES:
        raise Wrong("Choose what happened.")
    found = review(case)
    if not found:
        raise NotNow("Mark the independent review as requested first.")
    _not_before(on, found["asked_on"], "That's before you asked for the review. Check the date.")
    if status == "accepted":
        return {"review_accepted_on": on.isoformat(), **{key: None for key in REVIEW_FIELDS if key != "review_accepted_on"}}
    if status == "refused":
        reason = payload.get("reason")
        return {**{key: None for key in REVIEW_FIELDS if key != "review_accepted_on"}, "review_refused_on": on.isoformat(),
                "review_refused_reason": reason if reason in outcome_rules.REFUSALS else "unsure"}
    _not_before(on, case.get("review_accepted_on"), "That's before the reviewer took your case. Check the date.")
    return {"review_decision": status, "review_decided_on": on.isoformat(), "review_refused_on": None, "review_refused_reason": None,
            "review_amount": _amount(payload, "amount") if status in ("won", "partly") else None,
            "review_act_by": _iso(_act_date(payload, "act_by", on)) if status in ("lost", "partly") else None}


def _not_before(on: date, other, message: str) -> None:
    earliest = _date(other)
    if earliest and on < earliest:
        raise Wrong(message)


# ---------------------------------------------------------------- undo


def record(case: dict, event: str, on: date, fields: dict) -> bool:
    """Save the change and what was there before it, together. False when someone else changed the appeal in between."""
    before = {key: case.get(key) for key in fields}
    detail = {key: value for key, value in fields.items() if key not in ("sent_on", "decision_on", "rounds_json", "info_items_json") and value is not None}
    marks = ", ".join(f"{key} = ?" for key in fields)
    same = " AND ".join(f"{key} IS ?" for key in fields)
    with get_db() as db:
        changed = db.execute(f"UPDATE device_appeals SET {marks}, updated_at = CURRENT_TIMESTAMP WHERE id = ? AND {same}",
                             (*fields.values(), case["id"], *before.values())).rowcount
        if changed:
            db.execute("INSERT INTO appeal_events (appeal_id, kind, occurred_on, detail_json, before_json) VALUES (?, ?, ?, ?, ?)",
                       (case["id"], event, on.isoformat(), json.dumps(detail), json.dumps(before)))
    return bool(changed)


def last_undoable(appeal_id: int) -> dict | None:
    with get_db() as db:
        row = db.execute(f"SELECT id, kind FROM appeal_events WHERE appeal_id = ? AND before_json IS NOT NULL AND kind IN "
                         f"({','.join('?' * len(UNDO_LABELS))}) ORDER BY id DESC LIMIT 1", (appeal_id, *UNDO_LABELS)).fetchone()
    return {"event_id": row["id"], "label": UNDO_LABELS[row["kind"]]} if row else None


def undo(appeal_id: int, event_id) -> bool:
    """Take back the latest entry. The app names the entry it showed, so two people can't undo two things with one tap each."""
    last = last_undoable(appeal_id)
    if not last or last["event_id"] != event_id:
        return False
    with get_db() as db:
        db.execute("BEGIN IMMEDIATE")
        row = db.execute("SELECT before_json FROM appeal_events WHERE id = ? AND appeal_id = ?", (event_id, appeal_id)).fetchone()
        if not row:
            return False
        before = json.loads(row["before_json"])
        db.execute("DELETE FROM appeal_events WHERE id = ?", (event_id,))
        # Later small changes (ticking a document) go with it: they were about the entry being taken back.
        db.execute("DELETE FROM appeal_events WHERE appeal_id = ? AND id > ? AND kind IN ('info_item', 'info_details')", (appeal_id, event_id))
        db.execute(f"UPDATE device_appeals SET {', '.join(f'{key} = ?' for key in before)}, updated_at = CURRENT_TIMESTAMP WHERE id = ?",
                   (*before.values(), appeal_id))
    return True
