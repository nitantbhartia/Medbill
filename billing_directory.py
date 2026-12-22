"""Where each hospital's billing office really takes written disputes, learned from use.

Public directories list a hospital's street address, which is often not where billing disputes go. Every use of BillKarma
adds evidence about the real one:
  - "bill":      the address printed on a scanned statement (counted once per device),
  - "delivered": a mailed letter USPS delivered there,
  - "returned":  a mailed letter that came back (it cancels earlier evidence for that address),
  - "call":      the billing office said it on the phone to our address call and confirmed it when read back.
Only the hospital's address is kept, never anything about the patient. Evidence from a bill goes when the bill is deleted,
except an office's phone confirmation, which is a fact about the office and stays, unlinked from the bill.
"""

from __future__ import annotations

import json
import logging
import re
from datetime import datetime, timedelta, timezone

import config
from analyzer import find_hospital_match
from db import get_db

log = logging.getLogger(__name__)
SOURCES = ("bill", "delivered", "returned", "call")
STREET_WORDS = {"STREET": "ST", "AVENUE": "AVE", "BOULEVARD": "BLVD", "ROAD": "RD", "DRIVE": "DR", "SUITE": "STE", "LANE": "LN",
                "PARKWAY": "PKWY", "HIGHWAY": "HWY", "PLACE": "PL", "COURT": "CT", "NORTH": "N", "SOUTH": "S", "EAST": "E", "WEST": "W",
                "POST": "PO", "OFFICE": "", "POB": "PO BOX"}


def address_key(address: dict) -> str:
    """The same place however it's written: "P.O. Box 4410" and "PO BOX 4410" match, and so do "Street" and "St"."""
    text = f"{address.get('line1', '')} {address.get('line2', '')}".upper()
    text = re.sub(r"\bP\s*\.?\s*O\s*\.?\s*BOX\b", "PO BOX", text)
    words = re.sub(r"[^A-Z0-9 ]", " ", text).split()
    words = [STREET_WORDS.get(word, word) for word in words]
    return f"{' '.join(w for w in words if w)}|{str(address.get('zip') or '')[:5]}"


def _clean(address: dict | None) -> dict | None:
    if not isinstance(address, dict):
        return None
    clean = {field: " ".join(str(address.get(field) or "").split()) for field in ("line1", "line2", "city", "state", "zip")}
    clean["state"] = clean["state"].upper()
    if not clean["line1"] or not clean["city"] or not re.fullmatch(r"[A-Z]{2}", clean["state"]) or not re.fullmatch(r"\d{5}(-\d{4})?", clean["zip"]):
        return None
    return clean


def facility_for_bill(bill_id: int) -> str | None:
    with get_db() as db:
        bill = db.execute("SELECT provider_name, zip_code FROM bills WHERE id = ?", (bill_id,)).fetchone()
    if not bill or not bill["provider_name"]:
        return None
    match = find_hospital_match(bill["provider_name"], bill["zip_code"])
    return match["facility_id"] if match else None


def record(facility_id: str | None, address: dict | None, source: str, evidence: str, bill_id: int | None = None,
           reporter: str | None = None) -> bool:
    """One piece of evidence. `evidence` names where it came from ("bill:12", "order:7", "call:3"), so it counts once;
    `reporter` is the phone it came from, so one person's bills or letters count once however many there are."""
    clean = _clean(address)
    if not facility_id or not clean or source not in SOURCES:
        return False
    with get_db() as db:
        db.execute("INSERT OR IGNORE INTO billing_address_reports (facility_id, address_key, address_json, source, evidence, bill_id, reporter) "
                   "VALUES (?, ?, ?, ?, ?, ?, ?)", (facility_id, address_key(clean), json.dumps(clean), source, evidence, bill_id, reporter))
    return True


def _bill_owner(bill_id: int) -> str | None:
    with get_db() as db:
        row = db.execute("SELECT session_id FROM bill_access_sessions WHERE bill_id = ? ORDER BY rowid LIMIT 1", (bill_id,)).fetchone()
    return row["session_id"] if row else None


def _never_fails(learn):
    """Learning is a side effect: it must never break the scan or the webhook it rides on."""
    def wrapped(*args):
        try:
            return learn(*args)
        except Exception as exc:
            log.warning("billing directory: %s failed: %s", learn.__name__, exc)
            return False
    wrapped.__name__ = learn.__name__
    return wrapped


@_never_fails
def record_from_bill(bill_id: int) -> bool:
    """The billing address printed on a scanned statement, when it reads as a clean street or P.O. Box address."""
    from mobile_mail_routes import _split_address
    with get_db() as db:
        row = db.execute("SELECT billing_address FROM bills WHERE id = ?", (bill_id,)).fetchone()
    address = _split_address(row["billing_address"]) if row else None
    return record(facility_for_bill(bill_id), address, "bill", f"bill:{bill_id}", bill_id, _bill_owner(bill_id)) if address else False


COMPANY_WORDS = {"LLC", "INC", "CO", "CORP", "CORPORATION", "COMPANY", "THE", "LTD", "LP", "PLLC", "PC"}


def collector_key(name: str) -> str | None:
    """A debt collector's name, however it's written: "Acme Recovery, LLC" and "ACME RECOVERY" match."""
    words = [w for w in re.sub(r"[^A-Z0-9 ]", " ", (name or "").upper()).split() if w not in COMPANY_WORDS]
    return f"collector:{' '.join(words)}" if len(" ".join(words)) >= 3 else None


@_never_fails
def record_mail_result(order: dict, step: str) -> bool:
    """A letter USPS delivered, or one that came back: hospital letters by hospital, collector letters by collector name.
    Insurer appeals and credit bureau letters aren't learned (the bureaus' addresses are fixed)."""
    if step in ("delivered", "returned") and order.get("kind") == "collector" and order.get("recipient_json"):
        recipient = json.loads(order["recipient_json"])
        return record(collector_key(recipient.get("name")), recipient, step, f"order:{order['id']}", reporter=order.get("device_id"))
    if step not in ("delivered", "returned") or not order.get("bill_id") or order.get("appeal_id") \
            or order.get("kind") not in config.MAIL_KINDS or not order.get("recipient_json"):
        return False
    return record(facility_for_bill(order["bill_id"]), json.loads(order["recipient_json"]), step, f"order:{order['id']}", order["bill_id"],
                  order.get("device_id"))


def best_address(facility_id: str | None, today: datetime | None = None) -> dict | None:
    """The address with the strongest evidence, or None when nothing is strong enough to suggest.
    A phone confirmation within a year beats a delivery, which beats the same address printed on bills from
    DIRECTORY_MIN_BILLS different paying customers. A letter that came back after the last good sign rules that address out."""
    if not facility_id:
        return None
    today = today or datetime.now(timezone.utc)
    with get_db() as db:
        rows = [dict(r) for r in db.execute("SELECT address_key, address_json, source, created_at, COALESCE(reporter, evidence) AS who "
                                             "FROM billing_address_reports WHERE facility_id = ? ORDER BY created_at", (facility_id,)).fetchall()]
    places: dict[str, dict] = {}
    # A scan is free and anyone can print an address on a page, so only paying customers' bills and letters count. Otherwise
    # one person could send other patients' letters to a mailbox of their own.
    from contributors import has_paid
    paid: dict[str, bool] = {}
    for row in rows:
        place = places.setdefault(row["address_key"], {"address": json.loads(row["address_json"]), "bill": set(), "delivered": set(), "call": None,
                                                       "returned_at": "", "last_good": ""})
        if row["source"] == "returned":
            place["returned_at"] = max(place["returned_at"], row["created_at"])
            continue
        place["last_good"] = max(place["last_good"], row["created_at"])
        if row["source"] == "call":
            place["call"] = max(place["call"] or "", row["created_at"])
        elif paid.setdefault(row["who"], has_paid(row["who"])):
            place[row["source"]].add(row["who"])  # people, not bills or letters: one phone can't vouch for an address alone
    year_ago = (today - timedelta(days=365)).strftime("%Y-%m-%d %H:%M:%S")
    best = None
    for place in places.values():
        if place["returned_at"] and place["returned_at"] >= place["last_good"]:
            continue
        if place["call"] and place["call"] >= year_ago:
            rank, label = (3, place["call"]), f"Confirmed by the billing office on the phone on {_day(place['call'])}"
        elif len(place["delivered"]) >= config.DIRECTORY_MIN_DELIVERIES or (place["delivered"] and place["bill"] - place["delivered"]):
            # Letters from different people, or one delivery and somebody else's bill that prints the same address.
            rank = (2, len(place["delivered"]))
            label = "Our letters to this address were delivered" if len(place["delivered"]) > 1 else "A letter we mailed here was delivered"
        elif len(place["bill"]) >= config.DIRECTORY_MIN_BILLS:
            rank, label = (1, len(place["bill"])), f"Printed on bills from {len(place['bill'])} BillKarma users"
        else:
            continue
        if best is None or rank > best[0]:
            best = (rank, {"address": place["address"], "label": label, "source": ("call", "delivered", "bill")[3 - rank[0]]})
    return best[1] if best else None


def forget_reporter(device_id: str) -> None:
    """Delete-my-data: what this phone's bills and letters taught goes. A billing office's own phone answer stays, unlinked."""
    with get_db() as db:
        db.execute("DELETE FROM billing_address_reports WHERE reporter = ? AND source != 'call'", (device_id,))
        db.execute("UPDATE billing_address_reports SET reporter = NULL WHERE reporter = ?", (device_id,))


def collector_address(name: str) -> dict | None:
    """Where our letters to this collector were delivered. Only delivery counts here: nobody scans a collector's bill."""
    found = best_address(collector_key(name))
    return found if found and found["source"] == "delivered" else None


def has_recent_call_confirmation(facility_id: str | None) -> bool:
    found = best_address(facility_id)
    return bool(found and found["source"] == "call")


def _day(stamp: str) -> str:
    return datetime.strptime(stamp[:10], "%Y-%m-%d").strftime("%B %-d, %Y")


def one_line(address: dict) -> str:
    unit = f", {address['line2']}" if address.get("line2") else ""
    return f"{address['line1']}{unit}, {address['city']}, {address['state']} {address['zip']}"


def backfill() -> dict:
    """Daily. Learns from what happened before this existed, and from anything a webhook missed: every bill that printed a
    billing address (one full pass, the first time), and every hospital letter whose delivery we still have the address for."""
    learned = {"bills": 0, "letters": 0}
    with get_db() as db:
        first_time = not db.execute("SELECT 1 FROM billing_address_reports WHERE source = 'bill' LIMIT 1").fetchone()
        bill_ids = [r["id"] for r in db.execute("SELECT id FROM bills WHERE billing_address IS NOT NULL").fetchall()] if first_time else []
        orders = [dict(r) for r in db.execute(
            "SELECT * FROM mail_orders WHERE status IN ('delivered', 'returned') AND (bill_id IS NOT NULL OR kind = 'collector') "
            "AND recipient_json IS NOT NULL "
            "AND NOT EXISTS (SELECT 1 FROM billing_address_reports WHERE evidence = 'order:' || mail_orders.id)").fetchall()]
    with get_db() as db:  # evidence saved before reporters were kept: whose bill, letter or call it was
        db.execute("UPDATE billing_address_reports SET reporter = (SELECT session_id FROM bill_access_sessions s "
                   "WHERE s.bill_id = billing_address_reports.bill_id ORDER BY s.rowid LIMIT 1) WHERE reporter IS NULL AND source = 'bill'")
        db.execute("UPDATE billing_address_reports SET reporter = (SELECT device_id FROM mail_orders o "
                   "WHERE 'order:' || o.id = billing_address_reports.evidence) WHERE reporter IS NULL AND evidence LIKE 'order:%'")
    for bill_id in bill_ids:
        learned["bills"] += bool(record_from_bill(bill_id))
    for order in orders:
        learned["letters"] += bool(record_mail_result(order, order["status"]))
    return learned
