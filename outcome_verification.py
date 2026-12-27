"""Verify a reported saving with the new statement the hospital sent."""

from __future__ import annotations

import hashlib
import json

import config
import mobile_purchases
import scan_pipeline
from analyzer import _HOSPITAL_GENERIC, _norm_hospital_name, find_hospital_match
from db import get_db

GENERIC_WORDS = _HOSPITAL_GENERIC | {"medical", "center", "hospital", "health", "regional", "community", "memorial"}


def _same_hospital(first: str | None, second: str | None) -> bool:
    def words(name):
        every = {w for w in _norm_hospital_name(name or "").split() if w not in _HOSPITAL_GENERIC and len(w) > 2}
        return (every - GENERIC_WORDS) or every
    a, b = words(first), words(second)
    return bool(a and b) and len(a & b) >= min(config.VERIFY_NAME_MATCH_MIN_SHARED_WORDS, len(a), len(b))


CASH_PRICE_ASK = "ASK_HOSPITAL_CASH_PRICE"  # not a finding: the person asked for the hospital's own posted price


def bill_rule_ids(bill_id: int) -> list[str]:
    """What an answer from the hospital is about. When the person asked only for the cash price, it says nothing about the flagged charges."""
    with get_db() as db:
        rows = db.execute("SELECT DISTINCT rule_id FROM findings WHERE bill_id = ? AND rule_id IS NOT NULL", (bill_id,)).fetchall()
        asks = {row["about"] for row in db.execute(
            "SELECT json_extract(detail_json, '$.about') AS about FROM dispute_events WHERE bill_id = ? AND kind = 'sent'", (bill_id,))}
    if asks == {"cash_price"}:
        return [CASH_PRICE_ASK]
    return [row["rule_id"] for row in rows] + ([CASH_PRICE_ASK] if "cash_price" in asks else [])


def facility_for(bill: dict) -> str | None:
    match = find_hospital_match(bill.get("provider_name") or "", bill.get("zip_code"))
    return match["facility_id"] if match else None


def asked_to_pay(bill: dict) -> float | None:
    """The balance on the bill, or its total when it shows only that, as bills for people without insurance often do."""
    owed = bill.get("total_patient_owes")
    return owed if owed is not None else bill.get("total_charged")


def record_reported(bill_id: int, bill: dict, outcome: str, final_owed: float, reason_category: str | None = None) -> float:
    """A self-reported outcome. Unverified until the user sends the new statement.
    A rejection keeps the rules that were flagged and the reason the hospital gave."""
    rejected = json.dumps(bill_rule_ids(bill_id)) if outcome in config.REJECTED_OUTCOMES else None
    original = asked_to_pay(bill) or 0
    saved = max(0, original - final_owed)
    with get_db() as db:
        db.execute(
            "INSERT INTO dispute_outcomes (bill_id, hospital_name, called_billing, outcome, original_patient_owes, "
            "final_patient_owes, actual_savings, shared_publicly, facility_id, rule_ids, rejected_rule_ids, reason_category) "
            "VALUES (?, ?, 1, ?, ?, ?, ?, 0, ?, ?, ?, ?)",
            (bill_id, bill.get("provider_name"), outcome, original, final_owed, saved, facility_for(bill),
             json.dumps(bill_rule_ids(bill_id)), rejected, reason_category if rejected else None))
    return saved


def verify_with_statement(bill_id: int, device_id: str, images: list[tuple[bytes, str]], paid: float = 0) -> dict:
    """Read the new statement. It verifies the outcome when its patient balance is lower than the original
    and it is from the same hospital. `paid` is what the person paid in the meantime: that is not a saving. Verifying earns
    free Plus."""
    with get_db() as db:
        bill = dict(db.execute("SELECT * FROM bills WHERE id = ?", (bill_id,)).fetchone())
    statement = scan_pipeline.extract_pages(images)
    new_owed = statement.get("total_patient_owes")
    original = asked_to_pay(bill)
    if new_owed is None or original is None:
        return {"verified": False, "reason": "unreadable"}
    if not _same_hospital(bill.get("provider_name"), statement.get("provider_name")):
        return {"verified": False, "reason": "different_hospital"}
    if new_owed >= original:
        return {"verified": False, "reason": "not_lower"}
    saved = round(original - new_owed - max(paid, 0), 2)
    if saved <= 0:
        return {"verified": False, "reason": "paid_not_lowered"}
    digest = hashlib.sha256(images[0][0]).hexdigest()
    with get_db() as db:
        earns_reward = _earns_reward(db, bill_id, digest)
        updated = db.execute(
            "UPDATE dispute_outcomes SET verified = 1, final_patient_owes = ?, actual_savings = ?, evidence_upload_id = ?, "
            "facility_id = COALESCE(facility_id, ?), rule_ids = ? WHERE id = (SELECT MAX(id) FROM dispute_outcomes WHERE bill_id = ?)",
            (new_owed, saved, digest, facility_for(bill), json.dumps(bill_rule_ids(bill_id)), bill_id)).rowcount
        if not updated:
            db.execute(
                "INSERT INTO dispute_outcomes (bill_id, hospital_name, called_billing, outcome, original_patient_owes, final_patient_owes, "
                "actual_savings, shared_publicly, verified, evidence_upload_id, facility_id, rule_ids) "
                "VALUES (?, ?, 1, 'reduced', ?, ?, ?, 0, 1, ?, ?, ?)",
                (bill_id, bill.get("provider_name"), original, new_owed, saved, digest, facility_for(bill),
                 json.dumps(bill_rule_ids(bill_id))))
    days = config.VERIFY_REWARD_PLUS_DAYS if earns_reward else 0
    if days:
        mobile_purchases.grant_reward_plus(device_id, days)
    return {"verified": True, "actual_savings": saved, "reward_days": days}


def _earns_reward(db, bill_id: int, digest: str) -> bool:
    """Free Plus once per bill, only for a bill paid for with money (not with Plus) a while before, and never for a
    statement image already used. Claims the reward atomically, so two uploads can't both earn it."""
    paid = db.execute(
        "SELECT 1 FROM report_unlocks WHERE bill_id = ? AND status = 'paid' AND stripe_session_id NOT LIKE 'plus:%' "
        "AND paid_at <= datetime('now', ?)", (bill_id, f"-{config.VERIFY_REWARD_MIN_DAYS} days")).fetchone()
    if not paid:
        return False
    if db.execute("SELECT 1 FROM dispute_outcomes WHERE evidence_upload_id = ?", (digest,)).fetchone():
        return False
    return db.execute("INSERT OR IGNORE INTO verify_rewards (bill_id, statement_hash) VALUES (?, ?)", (bill_id, digest)).rowcount == 1
