import config
import scan_dates
from validators.modifiers import commonly_repeated, explains_repeat, modifiers_of


def find_duplicates(item: dict, all_items: list[dict]) -> dict | None:
    """
    Find duplicate charges: same CPT code + same non-null date + same quantity + same amount.
    Requires both items to have a date_of_service — null dates cannot be confirmed as same-day
    duplicates and would produce false positives when OCR misses date fields.
    Only report the first occurrence to avoid double-reporting.
    """
    if not item.get("cpt_code"):
        return None
    if not item.get("date_of_service"):
        return None  # can't confirm duplicates without a date
    if not item.get("charged_amount"):
        return None  # a line with no price, or $0, costs nobody anything twice

    matches = [
        other
        for other in all_items
        if other is not item
        and other.get("cpt_code") == item["cpt_code"]
        and other.get("date_of_service") == item["date_of_service"]  # both non-null (item checked above)
        and other.get("quantity") == item.get("quantity")
        and other.get("charged_amount") == item["charged_amount"]
    ]

    if config.DUPLICATE_MODIFIERS:
        matches = [other for other in matches if modifiers_of(item) == modifiers_of(other) and not explains_repeat(item, other)]
    ambulance = item["cpt_code"] in config.AMBULANCE_CODES
    if ambulance:  # the modifiers say where each ride began and ended: different ones are a trip there and a trip back
        matches = [other for other in matches if modifiers_of(item) == modifiers_of(other)]
    if not matches:
        return None

    # Only report from the first occurrence (by position in list) to avoid dupes
    first_index = next(i for i, x in enumerate(all_items) if x is item)
    for match in matches:
        match_index = next(i for i, x in enumerate(all_items) if x is match)
        if match_index < first_index:
            return None  # already reported from the earlier item

    description = item.get("description") or item.get("cpt_code") or "this service"
    date_str = scan_dates.say(item.get("date_of_service")) or "the same date"
    times = "twice" if len(matches) == 1 else f"{len(matches) + 1} times"

    # A commonly repeated test with no modifiers on any line may be a legitimate repeat: worth asking, not strong.
    if config.DUPLICATE_MODIFIERS and commonly_repeated(item["cpt_code"]) and not any(modifiers_of(x) for x in [item, *matches]):
        return {
            "type": "duplicate_charge", "severity": "low", "line_item": item, "duplicate_of": matches,
            "potential_savings": 0,
            "message": (f"{description} is billed {times} on {date_str}. If this test was repeated, "
                        "the bill should show modifier 91. Ask them to confirm."),
        }

    if ambulance and not modifiers_of(item):  # Medicare has each one-way trip billed on its own, even at the same price
        return {
            "type": "duplicate_charge", "severity": "low", "line_item": item, "duplicate_of": matches,
            "potential_savings": 0,
            "message": (f"{description} is billed {times} on {date_str}. A trip back is billed as a ride of its own. "
                        f"If you didn't take {len(matches) + 1} rides that day, ask them to check it."),
        }

    return {
        "type": "duplicate_charge",
        "severity": "high",
        "line_item": item,
        "duplicate_of": matches,
        "potential_savings": item["charged_amount"],
        "message": (
            f"{description} looks like it was billed {times} on {date_str}. "
            f"Taking one off would lower the charges by ${item['charged_amount']:,.2f}."
        ),
    }
