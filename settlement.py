"""Lump-sum settlement offers, and what hospitals and debt collectors agreed to, as people told us.

A hospital's or collector's record is shown only once OUTCOME_MIN_SAMPLE results back it up, and only as shares of the
balance (never a person's amounts). The letter asks for the agreement in writing before any payment."""

from __future__ import annotations

from datetime import date
from statistics import median

import billing_directory
import config
import contributors
import dispute_timeline
from db import get_db

OUTCOMES = ("accepted", "countered", "refused")


def _money(value: float) -> str:
    return f"${value:,.2f}"


def balance_for(bill_id: int) -> float | None:
    with get_db() as db:
        row = db.execute("SELECT total_patient_owes, total_charged FROM bills WHERE id = ?", (bill_id,)).fetchone()
    if not row:
        return None
    owed = row["total_patient_owes"] if row["total_patient_owes"] is not None else row["total_charged"]
    return round(float(owed), 2) if owed else None


def letter_for_bill(bill_id: int, offer: float, today: date | None = None) -> dict | None:
    """The offer to the hospital's billing office. Name and addresses stay as blanks the mail flow fills in."""
    with get_db() as db:
        bill = db.execute("SELECT provider_name, account_number, bill_date FROM bills WHERE id = ?", (bill_id,)).fetchone()
    if not bill:
        return None
    from dispute_workflow import _readable_date
    balance = balance_for(bill_id)
    provider = (bill["provider_name"] or "").strip() or "Patient Financial Services"
    about = [f"Account number: {bill['account_number']}" if bill["account_number"] else None,
             f"Statement date: {_readable_date(bill['bill_date']) or bill['bill_date']}" if bill["bill_date"] else None,
             f"Balance shown: {_money(balance)}" if balance else None]
    today = today or dispute_timeline.today()
    letter = "\n".join([
        "[Your Name]", "[Your Address]", "", f"{today:%B %d, %Y}", "", provider, "Patient Financial Services", "[Hospital Address]", "",
        "Re: Offer to settle my account in one payment",
        "Patient: [Your Name]",
        *[line for line in about if line],
        "", "Dear Billing Office:", "",
        f"I would like to resolve this account. I can pay {_money(offer)} in one payment as full and final settlement of the balance.",
        "",
        "If you accept, please send me a written agreement before I pay, stating that:",
        f"1. {_money(offer)} paid in one payment settles the account in full, and the remaining balance will be written off.",
        "2. The account will not be sent or sold to a collection agency, and any collection activity will stop.",
        "3. If the account has been reported to a credit bureau, you will ask for it to be removed.",
        "",
        "I will pay within 10 business days of receiving your written agreement. If you can't accept this amount, please tell me in writing what you can accept.",
        "",
        "Please also tell me whether I could qualify for your financial assistance program.",
        "",
        "Sincerely,", "", "[Your Name]",
    ])
    return {"letter": letter, "provider": provider if provider != "Patient Financial Services" else None, "balance": balance,
            "offer": round(offer, 2), "hospital_record": hospital_record(billing_directory.facility_for_bill(bill_id))}


def _valid(outcome: str, balance, settled) -> tuple[float, float | None]:
    if outcome not in OUTCOMES:
        raise ValueError("outcome")
    if not isinstance(balance, (int, float)) or isinstance(balance, bool) or not 0 < balance <= config.SETTLEMENT_MAX_BALANCE:
        raise ValueError("balance")
    if outcome == "accepted":
        if not isinstance(settled, (int, float)) or isinstance(settled, bool) or not 0 < settled <= balance:
            raise ValueError("settled")
        return float(balance), float(settled)
    return float(balance), None


def record(key: str | None, outcome: str, balance, settled=None, bill_id: int | None = None, reporter: str | None = None,
           mail_order_id: int | None = None) -> None:
    """One result per bill, and one per person for each collector: telling us again replaces it, so one phone can't fill
    a record. Collector results are keyed by the collector's name."""
    balance, settled = _valid(outcome, balance, settled)
    if not key:
        return
    with get_db() as db:
        if bill_id is not None:
            db.execute("DELETE FROM settlement_results WHERE bill_id = ?", (bill_id,))
        elif reporter:  # each bill keeps its own result, even two at the same hospital
            db.execute("DELETE FROM settlement_results WHERE subject_key = ? AND reporter = ?", (key, reporter))
        db.execute("INSERT INTO settlement_results (subject_key, bill_id, reporter, outcome, balance, settled, trusted, mail_order_id) "
                   "VALUES (?, ?, ?, ?, ?, ?, ?, ?)", (key, bill_id, reporter, outcome, balance, settled, int(contributors.has_paid(reporter)), mail_order_id))


def record_for_bill(bill_id: int, outcome: str, balance, settled=None, reporter: str | None = None) -> None:
    record(billing_directory.facility_for_bill(bill_id) or f"bill:{bill_id}", outcome, balance, settled, bill_id, reporter)


def for_bill(bill_id: int) -> dict | None:
    with get_db() as db:
        row = db.execute("SELECT outcome, balance, settled FROM settlement_results WHERE bill_id = ?", (bill_id,)).fetchone()
    return dict(row) if row else None


def _record(key: str | None) -> dict | None:
    """{"offers": 14, "accepted": 9, "median_percent": 55}: the middle settled share of the balance, among accepted offers."""
    if not key or key.startswith(("bill:", "order:")):
        return None
    with get_db() as db:
        rows = db.execute("SELECT outcome, balance, settled FROM settlement_results WHERE subject_key = ? AND trusted = 1", (key,)).fetchall()
    if len(rows) < config.OUTCOME_MIN_SAMPLE:
        return None
    shares = [r["settled"] / r["balance"] for r in rows if r["outcome"] == "accepted" and r["settled"]]
    # The share settled is shown only when enough accepted offers back it up, so it never describes one person's deal.
    typical = round(median(shares) * 100) if len(shares) >= config.OUTCOME_MIN_SAMPLE else None
    return {"offers": len(rows), "accepted": len(shares), "median_percent": typical}


def hospital_record(facility_id: str | None) -> dict | None:
    return _record(facility_id)


def collector_record(name: str) -> dict | None:
    return _record(billing_directory.collector_key(name))
