"""Every letter we mailed for a person: where it is, whether it can still be stopped, what came back, and what to do next.

Bill disputes and appeals keep their own pages (`opens` says which). The other letters are followed here. What a hospital decided on
an application or an offer lives in assistance_decisions and settlement_results; the order only remembers when the answer came,
which answer those dates belong to, and answers that have no table of their own."""

from __future__ import annotations

import json
from datetime import date

from fastapi import HTTPException

import assistance_outcomes
import billing_directory
import config
import device_appeals
import dispute_timeline
import letter_answers
import mail_letter
import mail_orders
import settlement
from db import get_db

TITLES = {"collector": "Letter to a debt collector", "collector_settlement": "Settlement offer to a collector",
          "credit_bureau": "Credit report dispute", "assistance": "Financial assistance application", "itemized": "Itemized bill request",
          "settlement": "Settlement offer", "dispute": "Dispute letter", "follow_up": "Follow-up letter",
          "own_price": "Request for posted prices", "appeal": "Insurance appeal"}
STATES = {"awaiting_payment": "unpaid", "expired": "unpaid", "paid": "preparing", "submitting": "preparing", "printing": "printing", "faxing": "in_transit", "in_transit": "in_transit",
          "delivered": "delivered", "returned": "returned"}
PROBLEMS = {"undeliverable_address": "address", "unexpected_payment": "late_payment"}
OFFER_LINE = "Re: Offer to settle"
STEPS = ("printing", "in_transit", "delivered", "returned")


def _marks(values) -> str:
    return ",".join("?" * len(values))


def topic_of(order: dict) -> str:
    return "collector_settlement" if order["kind"] == "collector" and order["topic"] == "settlement" else order["kind"]


def topic_for(payload: dict) -> str | None:
    """An offer to a collector goes through the same route as a dispute. App versions before this one don't say which it is."""
    return "settlement" if payload.get("kind") == "collector" and (
        payload.get("topic") == "settlement" or OFFER_LINE in str(payload.get("letter_text") or "")) else None


def _opens(order: dict) -> str:
    if order["appeal_id"]:
        return "appeal"
    return "letter" if order["kind"] in config.NO_BILL_MAIL_KINDS | config.NON_DISPUTE_MAIL_KINDS else "bill"


def for_device(device_id: str) -> list[dict]:
    """Paid letters, newest first: this person's own, their bills' and the appeals they can open."""
    mine = device_appeals.same_person(device_id)
    appeals = [case["id"] for case in device_appeals.for_device(device_id)]
    kinds = tuple(config.NO_BILL_MAIL_KINDS)
    with get_db() as db:
        orders = [dict(row) for row in db.execute(
            f"SELECT * FROM mail_orders WHERE paid_at IS NOT NULL AND status NOT IN ('awaiting_payment', 'expired') AND ("
            f"(kind IN ({_marks(kinds)}) AND device_id IN ({_marks(mine)})) "
            f"OR bill_id IN (SELECT bill_id FROM bill_access_sessions WHERE session_id = ?) "
            f"OR appeal_id IN ({_marks(appeals)})) ORDER BY paid_at DESC, id DESC LIMIT ?",
            (*kinds, *mine, device_id, *appeals, config.LETTERS_LISTED)).fetchall()]
    return [view(order) for order in orders]


def _recipient(order: dict) -> str | None:
    """Who it went to. The address is wiped after a while; a bill or an appeal still knows the name."""
    if order["recipient_json"]:
        return json.loads(order["recipient_json"]).get("name")
    with get_db() as db:
        if order["appeal_id"]:
            row = db.execute("SELECT insurer_name FROM device_appeals WHERE id = ?", (order["appeal_id"],)).fetchone()
        else:
            row = db.execute("SELECT provider_name FROM bills WHERE id = ?", (order["bill_id"],)).fetchone()
    return row[0] if row else None


def _day(moment: str | None) -> str | None:
    return dispute_timeline.us_day(moment).isoformat() if moment else None


def _moment(order: dict, step: str) -> str | None:
    """When a step happened. Letters from before this was kept: the bill's timeline knows, else the order's last change."""
    if order[f"{step}_at"]:
        return order[f"{step}_at"]
    with get_db() as db:
        row = db.execute("SELECT occurred_at FROM dispute_events WHERE mail_order_id = ? AND kind = ? ORDER BY id LIMIT 1", (order["id"], step)).fetchone()
    return row["occurred_at"] if row else order["updated_at"] if order["status"] == step else None


def _sent_again_on(order: dict) -> str | None:
    """The day a newer letter took this one's place."""
    with get_db() as db:
        row = db.execute("SELECT paid_at FROM mail_orders WHERE paid_at IS NOT NULL AND status NOT IN ('refund_pending', 'refunded', 'expired') "
                         "AND id > ? AND (replaces = ? OR (bill_id = ? AND kind = ?)) ORDER BY id LIMIT 1",
                         (order["id"], order["public_id"], order["bill_id"], order["kind"])).fetchone()
    return _day(row["paid_at"]) if row else None


def _state(order: dict, cancel_pending: bool) -> str:
    if order["status"] in mail_orders.MONEY_BACK:
        return "canceled" if order["last_error_code"] == "canceled" or order["cancel_requested_at"] else "not_mailed"
    return "canceling" if cancel_pending else STATES[order["status"]]


def _money(order: dict) -> str | None:
    """What happened to the payment of a letter that wasn't mailed."""
    if order["status"] not in mail_orders.MONEY_BACK:
        return None
    if order["chargeback_at"]:
        return "bank"
    if not order["amount_cents"]:
        return "mailing_back"
    return "refunding" if order["status"] == "refund_pending" else "refunded"


def _saved_result(order: dict) -> dict | None:
    """The answer in the table that owns it: {"answer", "at", "balance", "settled"}."""
    topic = topic_of(order)
    with get_db() as db:
        if topic == "collector_settlement":
            row = db.execute("SELECT outcome AS answer, recorded_at AS at, balance, settled FROM settlement_results WHERE mail_order_id = ?", (order["id"],)).fetchone()
            return dict(row) if row else None
        if topic == "assistance":
            row = db.execute("SELECT decision AS answer, recorded_at AS at, NULL AS balance, NULL AS settled FROM assistance_decisions WHERE bill_id = ?", (order["bill_id"],)).fetchone()
        elif topic == "settlement":
            row = db.execute("SELECT outcome AS answer, recorded_at AS at, balance, settled FROM settlement_results WHERE bill_id = ?", (order["bill_id"],)).fetchone()
        else:
            return None
        if not row or row["at"] < order["paid_at"]:
            return None
        # One result per bill: it belongs to the newest letter of its kind that had gone out by then.
        newer = db.execute("SELECT 1 FROM mail_orders WHERE bill_id = ? AND kind = ? AND id > ? AND paid_at <= ? AND status NOT IN ('refund_pending', 'refunded')",
                           (order["bill_id"], order["kind"], order["id"], row["at"])).fetchone()
    return None if newer else dict(row)


def _answer(order: dict) -> dict | None:
    saved = _saved_result(order)
    if saved and saved["answer"] != order["answer"]:  # told on another screen, or changed there since
        return {"key": saved["answer"], "on": _day(saved["at"]), "printed": None, "balance": saved["balance"], "settled": saved["settled"]}
    if not order["answer"]:
        return None
    return {"key": order["answer"], "on": order["answered_on"], "printed": order["answer_due_on"],
            "balance": saved["balance"] if saved else None, "settled": saved["settled"] if saved else None}


def _as_day(iso: str | None) -> date | None:
    return date.fromisoformat(iso) if iso else None


def _conversation(order: dict, delivered: str | None, sent_again: str | None) -> dict:
    """What we wait for, what they said and what comes next."""
    found = {"answers": [], "reply": None, "answer": None, "next_step": None}
    if order["status"] not in ("printing", "in_transit", "delivered"):
        return found
    topic, today = topic_of(order), dispute_timeline.today()
    mailed = dispute_timeline.us_day(order["paid_at"])
    window = letter_answers.reply_window(topic, _as_day(delivered), mailed)
    overdue = today > window["due"]
    said = _answer(order)
    # USPS sometimes never scans a letter, so an answer can also be recorded once it has had time to arrive.
    if delivered or (today - mailed).days >= config.MAIL_TRANSIT_DAYS:
        found["answers"] = letter_answers.options(topic, overdue and (not said or said["key"] == letter_answers.NO_REPLY))
    if said:
        label = next((option["label"] for option in letter_answers.options(topic, True) if option["key"] == said["key"]), said["key"])
        found["answer"] = {"key": said["key"], "label": label, "on": said["on"], "balance": said["balance"], "settled": said["settled"], "date_on_letter": said["printed"]}
        found["next_step"] = letter_answers.next_step(topic, said["key"], _as_day(said["on"]) or today, _as_day(said["printed"]))
    if (not said or said["key"] == letter_answers.NO_REPLY) and not sent_again:
        found["reply"] = {"due": window["due"].isoformat(), "latest": window["latest"].isoformat() if window["latest"] else None,
                          "is_estimate": window["is_estimate"], "note": window["note"], "overdue": overdue}
    return found


def view(order: dict) -> dict:
    """One letter as the app shows it. It keeps every field of the order's older public view."""
    public = dispute_timeline.public_order(order)
    opens, topic = _opens(order), topic_of(order)
    delivered = _day(_moment(order, "delivered"))
    returned = _day(_moment(order, "returned"))
    sent_again = _sent_again_on(order) if opens == "letter" else None
    state = _state(order, public["cancel_pending"])
    shown = {**public, "title": TITLES.get(topic, "Letter"), "topic": topic, "to": _recipient(order), "state": state, "opens": opens,
             "bill_id": order["bill_id"], "appeal_id": order["appeal_id"], "ordered_on": _day(order["paid_at"]),
             "steps": [{"kind": step, "on": _day(_moment(order, step))} for step in STEPS if _moment(order, step)],
             "delivered_on": delivered, "returned_on": returned, "money": _money(order), "sent_again_on": sent_again,
             "problem": PROBLEMS.get(order["last_error_code"], "printer") if state == "not_mailed" else None,
             "can_send_again": opens == "letter" and state in ("returned", "canceled", "not_mailed") and not sent_again and bool(order["letter_text"])
             and mail_orders.is_enabled(),
             "answers": [], "reply": None, "answer": None, "next_step": None}
    if opens == "letter":
        shown.update(_conversation(order, delivered, sent_again))
    return shown


def followed_here(order: dict) -> None:
    if _opens(order) != "letter":
        raise HTTPException(409, "Open the bill or appeal this letter belongs to.")


def text_to_send_again(order: dict) -> dict:
    """The letter with its addresses blank again and today's date. The address that failed comes along, to be checked."""
    followed_here(order)
    if not order["letter_text"] or not order["sender_json"] or not order["recipient_json"]:
        raise HTTPException(409, "We no longer have this letter's text. Write a new one.")
    sender, recipient = json.loads(order["sender_json"]), json.loads(order["recipient_json"])
    text = mail_letter.with_blanks(order["letter_text"], sender, recipient, f"{dispute_timeline.today():%B %-d, %Y}")
    return {"letter_text": text, "sender": sender, "recipient": recipient, "kind": order["kind"], "topic": topic_of(order),
            "bill_id": order["bill_id"], "disputed": order["disputed"]}


def record_answer(order: dict, payload: dict, device_id: str) -> None:
    """What they said, when it came, and the date on their letter if it gives one."""
    followed_here(order)
    shown = view(order)
    answer, topic = str(payload.get("answer") or ""), topic_of(order)
    if not shown["answers"]:
        raise HTTPException(409, "You can add their answer once this letter has arrived.")
    if answer not in {option["key"] for option in shown["answers"]}:
        raise HTTPException(400, "Choose one of the answers.")
    received = dispute_timeline.valid_reply_date(payload.get("received_on"))
    if received.isoformat() < shown["ordered_on"]:
        raise HTTPException(400, "Their answer can't be older than your letter.")
    printed = _printed_date(payload.get("due_on"), received)
    if answer != letter_answers.NO_REPLY:
        _save_result(order, topic, answer, payload, device_id)
    with get_db() as db:
        db.execute("UPDATE mail_orders SET answer = ?, answered_on = ?, answer_due_on = ? WHERE id = ?",
                   (answer, received.isoformat(), printed.isoformat() if printed else None, order["id"]))


def _printed_date(value, received: date) -> date | None:
    if value is None:
        return None
    try:
        day = date.fromisoformat(str(value))
    except ValueError as exc:
        raise HTTPException(400, "due_on must be a date like 2026-10-28") from exc
    if day < received:
        raise HTTPException(400, "The date on their letter can't be before the day you got it.")
    return day


def _save_result(order: dict, topic: str, answer: str, payload: dict, device_id: str) -> None:
    """Decisions and settlements go where the app already keeps them, so they are never recorded twice."""
    try:
        if topic == "assistance":
            assistance_outcomes.record(order["bill_id"], answer, None, device_id)
        elif topic == "settlement":
            balance = payload.get("balance") or settlement.balance_for(order["bill_id"])
            settlement.record_for_bill(order["bill_id"], answer, balance, payload.get("settled"), device_id)
        elif topic == "collector_settlement":
            key = billing_directory.collector_key(_recipient(order) or "") or f"order:{order['id']}"
            settlement.record(key, answer, payload.get("balance"), payload.get("settled"), reporter=device_id, mail_order_id=order["id"])
    except ValueError as exc:
        raise HTTPException(400, f"Check the {exc}.") from exc


def offer_to(device_id: str, key: str | None) -> int | None:
    """The newest offer this person mailed to a collector, so a result told on the offer screen shows on the letter too."""
    mine = device_appeals.same_person(device_id)
    with get_db() as db:
        orders = db.execute(f"SELECT id, recipient_json FROM mail_orders WHERE kind = 'collector' AND topic = 'settlement' AND device_id IN ({_marks(mine)}) "
                            "AND status IN ('printing', 'in_transit', 'delivered') AND recipient_json IS NOT NULL ORDER BY id DESC", mine).fetchall()
    return next((row["id"] for row in orders if key and billing_directory.collector_key(json.loads(row["recipient_json"]).get("name")) == key), None)
