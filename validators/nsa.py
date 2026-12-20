"""No Surprises Act: care a patient couldn't choose to get in network.

Covered (45 CFR 149.110, 149.410, 149.420): emergency care, out-of-network air ambulance, and out-of-network
ancillary care (anesthesia, radiology, pathology and lab, assistant surgeons) at an in-network hospital or surgery
center. The patient owes only their in-network share. Ground ambulance is not covered."""

from __future__ import annotations

import re

import config

OUT_OF_NETWORK_CODES = {"242", "243", "38"}  # claim adjustment reasons the insurer uses for out-of-network care
CODE = re.compile(r"(?:[A-Z]{2}\s*-?\s*)?([A-Z]?\d{1,3})\b")
EMERGENCY_CODES = ("9928", "99291", "99292")
AIR_AMBULANCE_CODES = {"A0430", "A0431", "A0435", "A0436"}
ASSISTANT_SURGEON_MODIFIERS = {"80", "81", "82", "AS"}


def _line_out_of_network(item: dict) -> bool:
    text = str(item.get("description") or "").lower()
    if any(word in text for word in config.OUT_OF_NETWORK_WORDS):
        return True
    for code in item.get("adjustment_codes") or []:
        match = CODE.fullmatch(str(code).strip().upper())
        if match and match.group(1) in OUT_OF_NETWORK_CODES:
            return True
    return False


def out_of_network(items: list[dict]) -> bool:
    """The bill or the merged insurance statement says some of this care was out of network."""
    return any(_line_out_of_network(item) for item in items)


def _ancillary(item: dict) -> str | None:
    code = (item.get("cpt_code") or "").strip().upper()
    modifiers = {str(m).strip().upper() for m in item.get("modifiers") or []}
    if modifiers & ASSISTANT_SURGEON_MODIFIERS:
        return "assistant surgeon"
    if not code.isdigit() or len(code) != 5:
        return None
    number = int(code)
    if 100 <= number <= 1999:
        return "anesthesia"
    if 70010 <= number <= 79999:
        return "radiology"
    if 80047 <= number <= 89398:
        return "lab or pathology"
    return None


def surprise_bill_kinds(items: list[dict]) -> tuple[list[str], list[dict]]:
    """Which protections may apply, and the lines that point to them."""
    emergency = any((item.get("cpt_code") or "").strip().startswith(EMERGENCY_CODES) for item in items)
    off_network = out_of_network(items)
    kinds, lines = [], []
    if emergency and off_network:
        kinds.append("emergency")
        lines += [item for item in items if (item.get("cpt_code") or "").strip().startswith(EMERGENCY_CODES)]
    air = [item for item in items if (item.get("cpt_code") or "").strip().upper() in AIR_AMBULANCE_CODES]
    if air and (off_network or emergency):
        kinds.append("air_ambulance")
        lines += air
    ancillary = [item for item in items if _ancillary(item) and _line_out_of_network(item)]
    if ancillary and "emergency" not in kinds:
        kinds.append("ancillary")
        lines += ancillary
    return kinds, lines


MESSAGES = {
    "emergency": "This bill shows emergency care from an out-of-network provider. If you have insurance, the No Surprises "
                 "Act limits what you owe for emergency care to your in-network share, wherever you were treated.",
    "air_ambulance": "This bill shows an out-of-network air ambulance. If you have insurance, the No Surprises Act limits "
                     "what you owe to your in-network share.",
    "ancillary": "This bill shows out-of-network {services}. If the hospital or surgery center was in your network, the No "
                 "Surprises Act limits what you owe for these services to your in-network share, even if you signed a form.",
}


def check_no_surprises_act(bill_data: dict) -> dict | None:
    """A high share alone proves nothing (a deductible does the same), so the bill or the insurance statement has to
    say the care was out of network."""
    items = bill_data.get("line_items") or []
    kinds, lines = surprise_bill_kinds(items)
    if not kinds:
        return None
    services = sorted({_ancillary(item) for item in lines if _ancillary(item)})
    text = " ".join(MESSAGES[kind].format(services=" and ".join(services) or "services") for kind in kinds)
    return {
        "type": "no_surprises_act",
        "applicable": True,
        "severity": "medium",
        "potential_savings": 0,
        "message": text + " Ask the billing office and your insurer to confirm the claim was handled that way.",
        "facts": {"kinds": kinds, "services": services,
                     "codes": sorted({str(item.get("cpt_code")) for item in lines if item.get("cpt_code")})},
    }
