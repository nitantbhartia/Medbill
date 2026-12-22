"""The two numbers the app is run by: of the people who opened it for the first time, how many finished scanning a bill, and how
many of those paid. Counts phones, not names, from mobile_events."""

from __future__ import annotations

import json
from datetime import date

from db import get_db

# Each step and the events that prove someone got at least that far. A later step proves the earlier ones.
STEPS = (
    ("opened", "Opened the app"),
    ("ready", "Reached the scan buttons"),
    ("source", "Opened the camera, photos or files"),
    ("sent", "Sent a bill to be read"),
    ("scanned", "Got a result"),
    ("priced", "Saw a price"),
    ("paid", "Paid"),
)
REACHED = {
    "onboarding_completed": "ready", "scan_source_opened": "source", "scan_started": "sent", "scan_succeeded": "scanned",
    "waiting_scan_read": "scanned", "teaser_viewed": "scanned", "clean_result_viewed": "scanned", "paywall_viewed": "priced", "purchase_completed": "paid",
}
LAST_SETUP_STEP = "O14"  # the scan tips, which carry the scan buttons
STOPS = {
    "camera_denied": "Camera access is off", "camera_closed": "Closed the camera", "camera_failed": "The camera failed",
    "photo_unreadable": "Photos couldn't be opened", "pdf_unreadable": "The PDF couldn't be opened", "pdf_too_big": "The PDF was too big",
    "too_many_pages": "Too many pages",
}
PURCHASE_STOPS = {"cancelled": "Closed Apple's payment sheet", "waiting": "Waiting for a parent's approval", "failed": "The purchase failed"}


def _props(row) -> dict:
    try:
        found = json.loads(row["props_json"] or "{}")
    except ValueError:
        return {}
    return found if isinstance(found, dict) else {}


def _counted(reasons: dict[str, set], names: dict[str, str]) -> list[dict]:
    return [{"reason": names.get(key, key), "people": len(people)} for key, people in sorted(reasons.items(), key=lambda item: (-len(item[1]), item[0]))]


def since(start: date) -> dict:
    """People whose first event was on or after `start`, how far each got, and what stopped the ones who left."""
    order = [key for key, _ in STEPS]
    with get_db() as db:
        rows = db.execute(
            "SELECT device_id, name, props_json FROM mobile_events WHERE device_id IN "
            "(SELECT device_id FROM mobile_events GROUP BY device_id HAVING MIN(created_at) >= ?) ORDER BY id", (start.isoformat(),)).fetchall()
    furthest: dict[str, int] = {}
    stops, failures, purchase_stops = {}, {}, {}
    for row in rows:
        person, name = row["device_id"], row["name"]
        step = REACHED.get(name, "opened")
        if name == "onboarding_step_viewed" and _props(row).get("step") == LAST_SETUP_STEP:
            step = "ready"
        furthest[person] = max(furthest.get(person, 0), order.index(step))
        if name in ("scan_source_left", "scan_failed", "purchase_stopped"):
            into, key = {"scan_source_left": (stops, "reason"), "scan_failed": (failures, "error"), "purchase_stopped": (purchase_stops, "reason")}[name]
            into.setdefault(str(_props(row).get(key) or "unknown")[:40], set()).add(person)
    counts = [sum(reached >= index for reached in furthest.values()) for index in range(len(order))]
    # Only what stopped people who never got past it: someone who closed the camera and then scanned wasn't lost.
    def lost(reasons: dict[str, set], step: str) -> dict[str, set]:
        left = {reason: {p for p in people if furthest[p] < order.index(step)} for reason, people in reasons.items()}
        return {reason: people for reason, people in left.items() if people}
    opened, scanned, paid = counts[0], counts[order.index("scanned")], counts[order.index("paid")]
    return {
        "steps": [{"key": key, "label": label, "people": count, "of_opened": _share(count, opened),
                   "of_previous": _share(count, counts[index - 1]) if index else None}
                  for index, ((key, label), count) in enumerate(zip(STEPS, counts))],
        "scan_rate": _share(scanned, opened), "paid_rate": _share(paid, scanned), "opened": opened, "scanned": scanned, "paid": paid,
        "stops": _counted(lost(stops, "sent"), STOPS), "failures": _counted(lost(failures, "scanned"), {}),
        "purchase_stops": _counted(lost(purchase_stops, "paid"), PURCHASE_STOPS),
    }


def _share(part: int, whole: int) -> int | None:
    return round(part * 100 / whole) if whole else None
