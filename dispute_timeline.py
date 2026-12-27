"""What has happened with a dispute, when a reply is due, and the one next step. Works for letters people send themselves."""

from __future__ import annotations

import json
from datetime import date, datetime, timedelta, timezone

from fastapi import HTTPException

import config
import mail_orders
from db import get_db

LOWERED, NO_CHANGE = {"reduced", "forgiven"}, {"no_change", "denied"}
REPLY_STATES = {"lowered": ("lowered", "confirm"), "verified": ("resolved", None), "no_change": ("said_no", "options"),
                "needs_info": ("needs_info", "call"), "payment_plan": ("plan_offered", "payment_plan"), "other": ("replied", "options")}
ORDER_STATES = {"paid": "printing", "submitting": "printing", "printing": "printing", "in_transit": "in_transit", "returned": "returned"}


def us_day(timestamp: str) -> date:
    """The US calendar day of a stored UTC time."""
    return (datetime.strptime(timestamp[:19], "%Y-%m-%d %H:%M:%S") - timedelta(hours=config.US_DAY_OFFSET_HOURS)).date()


def today() -> date:
    return us_day(mail_orders.stamp())


def valid_reply_date(value) -> date:
    """The day the hospital replied. Missing means today."""
    if value is None:
        return today()
    try:
        day = date.fromisoformat(str(value))
    except ValueError as exc:
        raise HTTPException(400, "received_on must be a date like 2026-10-28") from exc
    if day > datetime.now(timezone.utc).date():
        raise HTTPException(400, "received_on can't be in the future")
    return day


def record_sent(bill_id: int, channel: str, disputed: float | None, about: str | None = None) -> None:
    """`about` is "cash_price" when the person asked for the hospital's own price, so its results are counted apart from disputes."""
    mail_orders.add_event(bill_id, "sent", "user", detail={"channel": channel, "amount": disputed, **({"about": about} if about else {})})


def record_reply(bill_id: int, kind: str, received_on: date) -> None:
    noon_utc = datetime.combine(received_on, datetime.min.time(), timezone.utc) + timedelta(hours=20)
    mail_orders.add_event(bill_id, "reply", "user", detail={"reply": kind}, occurred_at=mail_orders.stamp(noon_utc))


def record_outcome(bill_id: int, outcome: str, received_on: date) -> None:
    """The outcome itself is saved with the other outcomes; this puts it on the timeline."""
    if outcome == "pending":
        return
    kind = "lowered" if outcome in LOWERED else "no_change" if outcome in NO_CHANGE else "other"
    record_reply(bill_id, kind, received_on)


def record_verified(bill_id: int) -> None:
    mail_orders.add_event(bill_id, "reply", "server", detail={"reply": "verified"})


def _load(bill_id: int) -> tuple[dict, list[dict], dict[int, dict]]:
    """The bill, its events in the order they were recorded, and its mail orders."""
    with get_db() as db:
        bill = db.execute("SELECT id, sent_at, sent_channel, total_patient_owes FROM bills WHERE id = ?", (bill_id,)).fetchone()
        if not bill:
            raise HTTPException(404, "Bill not found")
        events = [dict(r) for r in db.execute("SELECT * FROM dispute_events WHERE bill_id = ? ORDER BY id", (bill_id,)).fetchall()]
        orders = {r["id"]: dict(r) for r in db.execute("SELECT * FROM mail_orders WHERE bill_id = ?", (bill_id,)).fetchall()
                  if r["kind"] not in config.NON_DISPUTE_MAIL_KINDS}
        outcome = db.execute("SELECT * FROM dispute_outcomes WHERE bill_id = ? ORDER BY id DESC LIMIT 1", (bill_id,)).fetchone()
    # An itemized-bill request or assistance application isn't part of the dispute.
    events = [e for e in events if e.get("mail_order_id") is None or e["mail_order_id"] in orders]
    for event in events:
        event.update(json.loads(event.pop("detail_json") or "{}"))
    if bill["sent_at"] and not any(e["kind"] in ("sent", "approved") for e in events):
        # Sent before the timeline existed.
        events.insert(0, {"kind": "sent", "occurred_at": bill["sent_at"], "channel": bill["sent_channel"] or "mail", "mail_order_id": None})
    answered = next((i for i, e in enumerate(events) if e["kind"] == "reply"), None)
    if answered is not None and not any(e["kind"] == "sent" or _is_letter(e, orders) for e in events[:answered]):
        # They told us what the office said before telling us they asked. With no letter on record, it was a call.
        events.insert(answered, {"kind": "sent", "occurred_at": events[answered]["occurred_at"], "channel": "call", "mail_order_id": None})
    return {**dict(bill), "outcome": dict(outcome) if outcome else None}, events, orders


def _was_refunded(event: dict, orders: dict) -> bool:
    """About a letter that never went in the mail."""
    return event["mail_order_id"] is not None and orders[event["mail_order_id"]]["status"] in ("refund_pending", "refunded")


def _is_letter(event: dict, orders: dict) -> bool:
    if event["kind"] == "sent":
        return event.get("channel") != "call"
    return event["kind"] == "approved" and not _was_refunded(event, orders)


def _due(start: dict, order: dict | None, events: list[dict]) -> dict:
    """When to expect a reply to the latest letter (or call), and what the date is counted from."""
    sent_on = us_day(start["occurred_at"])
    if order:
        delivered = next((e for e in events if e["kind"] == "delivered" and e["mail_order_id"] == order["id"]), None)
        if delivered:
            return {"due": us_day(delivered["occurred_at"]) + timedelta(days=config.REPLY_DAYS), "basis": "delivery"}
    channel = "mail" if order else start.get("channel")
    if channel == "call":
        return {"due": sent_on + timedelta(days=config.CALL_CHECK_BACK_DAYS), "basis": "call"}
    if channel == "mail":
        return {"due": sent_on + timedelta(days=config.REPLY_DAYS + config.MAIL_TRANSIT_DAYS), "basis": "mail"}
    return {"due": sent_on + timedelta(days=config.REPLY_DAYS), "basis": "message"}


def state_of(bill_id: int) -> dict:
    bill, events, orders = _load(bill_id)
    letters = [e for e in events if _is_letter(e, orders)]
    start = letters[-1] if letters else next((e for e in reversed(events) if e["kind"] == "sent"), None)
    found = {"bill": bill, "events": events, "orders": orders, "letters": letters, "order": None,
             "state": "none", "next_action": None, "due": None, "basis": None}
    if not start:
        return found
    order = found["order"] = orders.get(start["mail_order_id"])
    found.update(_due(start, order, events))
    replies = [e for e in events[events.index(start) + 1:] if e["kind"] == "reply"]
    if replies:
        found["state"], found["next_action"] = REPLY_STATES[replies[-1]["reply"]]
    elif order and order["status"] == "returned":
        found["state"], found["next_action"] = "returned", "fix_address"
    elif today() > found["due"]:
        found["state"], found["next_action"] = "overdue", "complaint" if len(letters) > 1 else "follow_up"
    else:
        found["state"] = ORDER_STATES.get(order["status"], "waiting") if order else "waiting"
        found["next_action"] = "record_reply"
    return found


def is_being_mailed(bill_id: int) -> bool:
    """A letter we mail is still on its way to an answer. Not once they replied or its reply date passed, even if USPS never scanned it."""
    _, events, orders = _load(bill_id)
    for order in orders.values():
        if order["status"] not in mail_orders.IN_PROGRESS:
            continue
        sent = next((i for i, e in enumerate(events) if e["kind"] == "approved" and e["mail_order_id"] == order["id"]), None)
        if sent is None or order["status"] in ("paid", "submitting"):
            return True
        if today() <= _due(events[sent], order, events)["due"] and not any(e["kind"] == "reply" for e in events[sent + 1:]):
            return True
    return False


def summary(bill_id: int) -> dict | None:
    """One line for My bills."""
    found = state_of(bill_id)
    if found["state"] == "none":
        return None
    delivered = next((e for e in reversed(found["events"]) if e["kind"] == "delivered"), None)
    return {"state": found["state"], "reply_due": found["due"].isoformat(), "reply_due_basis": found["basis"],
            "delivered_on": us_day(delivered["occurred_at"]).isoformat() if delivered else None}


STEP_FIELDS = ("channel", "reply", "amount")


def _step(event: dict) -> dict:
    kind = "called" if event["kind"] == "sent" and event.get("channel") == "call" else event["kind"]
    return {"kind": kind, "status": "done", "on": us_day(event["occurred_at"]).isoformat(), **{f: event.get(f) for f in STEP_FIELDS}}


def _steps(found: dict) -> list[dict]:
    """Everything that happened, in order, then what comes next."""
    steps, calls = [], set()
    for event in found["events"]:
        if event["kind"] != "refunded" and _was_refunded(event, found["orders"]):
            continue  # "Not mailed" says it all; "Printed" would be wrong
        if found["state"] == "printing" and event["kind"] == "printing" and event["mail_order_id"] == found["order"]["id"]:
            continue  # shown below as happening now, whether or not Lob has the letter yet
        step = _step(event)
        if step["kind"] == "called":  # saving call notes twice in a day is one call
            if step["on"] in calls:
                continue
            calls.add(step["on"])
        steps.append(step)
    state, due = found["state"], found["due"]
    ahead = {
        "printing": [("in_transit", "todo"), ("delivered", "todo"), ("reply", "todo"), ("resolved", "todo")],
        "in_transit": [("delivered", "now"), ("reply", "todo"), ("resolved", "todo")],
        "waiting": [("waiting", "now"), ("reply", "todo"), ("resolved", "todo")],
        "overdue": [("reply_late", "late"), (found["next_action"], "now"), ("resolved", "todo")],
        "returned": [("fix_address", "now"), ("reply", "todo"), ("resolved", "todo")],
        "lowered": [("confirm", "now"), ("resolved", "todo")],
        "resolved": [("resolved", "done")],
    }.get(state, [("next_step", "now"), ("resolved", "todo")])
    if state == "printing":
        ahead.insert(0, ("printing", "now"))
    for kind, status in ahead:
        on = due.isoformat() if kind == "reply_late" else steps[-1]["on"] if kind == "resolved" and status == "done" else None
        steps.append({"kind": kind, "status": status, "on": on, **dict.fromkeys(STEP_FIELDS)})
    return steps


def build(bill_id: int) -> dict:
    found = state_of(bill_id)
    if found["state"] == "none":
        # The amount from a refunded letter, so sending it yourself keeps it.
        amount = next((e["amount"] for e in reversed(found["events"]) if e.get("amount")), None)
        return {"state": "none", "steps": [], "next_action": None, "reply_due": None, "reply_due_basis": None,
                "disputed": amount, "savings": None, "mail": _mail_info(found)}
    outcome = found["bill"]["outcome"]
    savings = None
    if found["state"] in ("lowered", "resolved") and outcome:
        savings = {"original": outcome["original_patient_owes"], "now": outcome["final_patient_owes"],
                   "saved": outcome["actual_savings"], "verified": bool(outcome["verified"])}
    disputed = next((e.get("amount") for e in reversed(found["letters"]) if e.get("amount")), None)
    import reply_times
    return {"state": found["state"], "steps": _steps(found), "next_action": found["next_action"],
            "reply_due": found["due"].isoformat(), "reply_due_basis": found["basis"],
            "disputed": disputed, "savings": savings, "mail": _mail_info(found),
            "typical_reply": reply_times.for_bill(bill_id)}


def _mail_info(found: dict) -> dict | None:
    """The latest letter we were paid to mail, including one we refunded."""
    paid = [o for o in found["orders"].values() if o["paid_at"]]
    return public_order(max(paid, key=lambda o: o["id"])) if paid else None


def public_order(order: dict) -> dict:
    cancel_pending = order["status"] in ("paid", "submitting", "printing") and bool(order["cancel_requested_at"])
    can_cancel = not cancel_pending and (order["status"] == "paid" or (order["status"] == "printing" and order["cancel_until"] > mail_orders.stamp()))
    no_scan = order["status"] in ("printing", "in_transit") and order["paid_at"] < mail_orders.hours_ago(config.MAIL_NO_SCAN_DAYS * 24)
    return {"order_id": order["public_id"], "kind": order["kind"], "status": order["status"], "amount_cents": order["amount_cents"],
            "channel": order.get("channel") or "mail",
            "tracking_number": order["tracking_number"], "expected_delivery": order["expected_delivery"],
            "cancel_until": order["cancel_until"] if can_cancel else None, "can_cancel": can_cancel,
            "cancel_pending": cancel_pending, "no_recent_scan": no_scan}
