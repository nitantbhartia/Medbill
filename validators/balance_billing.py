"""A bill that asks for more than the insurer's statement (EOB) says the patient owes.

An in-network provider agreed to accept the plan's allowed amount, so the patient's share on the statement is what
they owe. Anything above it is usually a billing error, a payment not yet posted, or balance billing."""

from __future__ import annotations

import config
from validators.nsa import out_of_network


def check_bill_above_eob(bill_data: dict) -> dict | None:
    try:
        eob_owed = float(bill_data["eob_patient_owes"])
        bill_owed = float(bill_data["total_patient_owes"])
    except (KeyError, TypeError, ValueError):
        return None
    gap = round(bill_owed - eob_owed, 2)
    if gap <= config.EOB_MATCH_TOLERANCE_DOLLARS:
        return None
    off_network = out_of_network(bill_data.get("line_items") or [])
    message = (
        f"Your insurer's statement says you owe ${eob_owed:,.2f} for this care, but this bill asks for "
        f"${bill_owed:,.2f}, ${gap:,.2f} more. "
        + ("The bill shows signs the provider is out of network, so it may be allowed to bill above your share unless "
           "the No Surprises Act applies. Ask the billing office to explain the difference in writing."
           if off_network else
           "A provider in your plan's network agreed to accept your plan's allowed amount, so ask the billing office to "
           "correct the balance to match the statement or explain the difference in writing.")
        + " If this bill covers other visits too, compare only the matching dates."
    )
    return {
        "type": "bill_above_eob",
        "severity": "medium" if off_network else "high",
        "potential_savings": gap,
        "message": message,
        "facts": {"eob_owed": eob_owed, "bill_owed": bill_owed, "eob_date": bill_data.get("eob_date"),
                     "out_of_network": off_network},
    }
