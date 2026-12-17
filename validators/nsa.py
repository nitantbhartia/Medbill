import config


def check_no_surprises_act(bill_data: dict) -> dict | None:
    """The No Surprises Act covers out-of-network emergency care. A high share alone proves nothing (a deductible
    does the same), so the bill itself has to say the care was out of network."""
    items = bill_data.get("line_items", [])
    emergency = any((item.get("cpt_code") or "").startswith("9928") for item in items)
    text = " ".join(str(item.get("description") or "") for item in items).lower()
    if not emergency or not any(word in text for word in config.OUT_OF_NETWORK_WORDS):
        return None
    return {
        "type": "no_surprises_act",
        "applicable": True,
        "severity": "medium",
        "potential_savings": 0,
        "message": (
            "This bill shows emergency care from an out-of-network provider. If you have insurance, the No Surprises Act "
            "limits what you owe for emergency care to your in-network share. Ask the billing office and your insurer "
            "to confirm the claim was handled that way."
        ),
    }
