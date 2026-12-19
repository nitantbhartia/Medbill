"""Features switched on and off while the server runs, from /ops/flags, with no redeploy.

Each flag is off, on for testers (devices whose tester code is listed), or on for everyone. Until someone sets a flag
on the ops page it follows its environment variable, so a fresh deploy behaves as before.
"""

from __future__ import annotations

import hashlib
import json
import re
import time

import config
from db import get_db

MODES = ("off", "testers", "on")
FLAGS = {
    "appeals": {
        "title": "Appeals tab",
        "detail": "Off stops new appeals and new purchases. People with an appeal keep their case, deadlines and any letter they paid for.",
        "default": lambda: config.APP_APPEALS_ENABLED,
    },
    "appeal_fax": {
        "title": "Fax appeal letters",
        "detail": "We fax the appeal to the insurer for a fee, refunded if it doesn't go through. Also needs the Sinch keys and Stripe.",
        "default": lambda: False,
    },
    "appeal_mail": {
        "title": "Mail appeal letters",
        "detail": "We print and mail the appeal for a fee. Also needs the appeals flag and mailing set up (Lob and Stripe).",
        "default": lambda: True,
    },
}
CACHE_SECONDS = 5
_cache: dict[str, tuple[float, dict]] = {}


def tester_code(device_id: str) -> str:
    """A short code the app shows in Settings, so a device can be added as a tester without revealing its id."""
    return hashlib.sha256(f"tester:{device_id}".encode()).hexdigest()[:8].upper()


def state(name: str) -> dict:
    """The flag's mode and testers, and whether someone set it here or it still follows its environment variable."""
    if name not in FLAGS:
        raise KeyError(name)
    cached = _cache.get(name)
    if cached and time.monotonic() - cached[0] < CACHE_SECONDS:
        return cached[1]
    with get_db() as db:
        row = db.execute("SELECT mode, testers_json, updated_at FROM feature_flags WHERE name = ?", (name,)).fetchone()
    if row:
        found = {"mode": row["mode"], "testers": json.loads(row["testers_json"] or "[]"), "set_here": True, "updated_at": row["updated_at"]}
    else:
        found = {"mode": "on" if FLAGS[name]["default"]() else "off", "testers": [], "set_here": False, "updated_at": None}
    _cache[name] = (time.monotonic(), found)
    return found


def is_on(name: str, device_id: str | None = None) -> bool:
    flag = state(name)
    if flag["mode"] == "on":
        return True
    return flag["mode"] == "testers" and device_id is not None and tester_code(device_id) in flag["testers"]


def _save(name: str, mode: str, testers: list[str]) -> None:
    with get_db() as db:
        db.execute("INSERT INTO feature_flags (name, mode, testers_json, updated_at) VALUES (?, ?, ?, CURRENT_TIMESTAMP) "
                   "ON CONFLICT(name) DO UPDATE SET mode = excluded.mode, testers_json = excluded.testers_json, updated_at = CURRENT_TIMESTAMP",
                   (name, mode, json.dumps(testers)))
    _cache.pop(name, None)


def set_mode(name: str, mode: str) -> None:
    if name not in FLAGS or mode not in MODES:
        raise ValueError("Unknown flag or mode")
    _save(name, mode, state(name)["testers"])


def add_tester(name: str, code: str) -> None:
    code = re.sub(r"[^0-9A-F]", "", (code or "").upper())
    if name not in FLAGS or len(code) != 8:
        raise ValueError("A tester code is 8 letters and numbers, from the app's Settings.")
    flag = state(name)
    if code not in flag["testers"]:
        _save(name, flag["mode"], [*flag["testers"], code][-50:])


def remove_tester(name: str, code: str) -> None:
    if name not in FLAGS:
        raise ValueError("Unknown flag")
    flag = state(name)
    _save(name, flag["mode"], [item for item in flag["testers"] if item != code])
