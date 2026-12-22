"""One bill per scan, however often the phone sends it.

The app makes an id for each scan and sends it again when it lost the answer (the phone was locked, the connection dropped).
The first request with an id reads the bill. Any other gets that same bill, waiting for it if it is still being read, so
nothing is read, saved or counted twice. The id is unique per device: nobody can reach a bill with another phone's id."""

from __future__ import annotations

import re
import secrets
import time

import anyio
from fastapi import HTTPException

import config
from access_control import has_bill_access
from db import get_db

SCAN_ID = re.compile(r"[0-9A-Fa-f-]{16,64}")
STILL_READING = "We're still reading your bill. We'll have it in a moment."

# This process, and the reads it is running. A row left "reading" by a process that stopped is taken over.
_process = secrets.token_hex(8)
_reading: set[tuple[str, str]] = set()


def valid(scan_id: str) -> str:
    """The id to use, or "" for an app version that sends none."""
    scan_id = scan_id.strip().lower()
    if scan_id and not SCAN_ID.fullmatch(scan_id):
        raise HTTPException(400, "scan_id is not valid")
    return scan_id


def _take(device_id: str, scan_id: str) -> bool:
    """True when this request is the one that reads the bill. The primary key lets only one through."""
    key = (device_id, scan_id)
    with get_db() as db:
        db.execute("DELETE FROM mobile_scans WHERE started_at < datetime('now', ?)", (f"-{config.SCAN_ID_KEEP_DAYS} days",))
        mine = db.execute("INSERT OR IGNORE INTO mobile_scans (device_id, scan_id, process) VALUES (?, ?, ?)",
                          (*key, _process)).rowcount == 1
        if not mine and key not in _reading:
            # Left behind: by this process (nothing here is reading it), or by one that has had long enough to finish.
            mine = db.execute("UPDATE mobile_scans SET process = ?, started_at = CURRENT_TIMESTAMP WHERE device_id = ? AND scan_id = ? "
                              "AND bill_id IS NULL AND error_status IS NULL AND (process = ? OR started_at < datetime('now', ?))",
                              (_process, *key, _process, f"-{config.SCAN_ABANDONED_MINUTES} minutes")).rowcount == 1
        if mine:
            _reading.add(key)
    return mine


async def claim(device_id: str, scan_id: str) -> int | None:
    """None: go ahead and read the bill, then call `finish`, `fail` or `release`. A number: the bill this scan already became."""
    deadline = time.monotonic() + config.SCAN_JOIN_SECONDS
    joined = False
    while True:
        with get_db() as db:
            row = db.execute("SELECT * FROM mobile_scans WHERE device_id = ? AND scan_id = ?", (device_id, scan_id)).fetchone()
        if row is None and joined:  # the read we waited for didn't work out: the app tries again later
            raise HTTPException(503, "We couldn't finish reading your bill. Please try again in a minute.")
        if row is not None and row["bill_id"] is not None:
            if not has_bill_access(device_id, row["bill_id"]):
                raise HTTPException(410, "This bill was deleted.")
            return row["bill_id"]
        if row is not None and row["error_status"] is not None:  # the same photos would get the same answer
            raise HTTPException(row["error_status"], row["error_detail"], headers={"X-Error-Code": row["error_code"] or ""})
        if _take(device_id, scan_id):
            return None
        if time.monotonic() >= deadline:
            raise HTTPException(503, STILL_READING)
        joined = True
        await anyio.sleep(config.SCAN_JOIN_POLL_SECONDS)


def finish(device_id: str, scan_id: str, bill_id: int) -> None:
    with get_db() as db:
        db.execute("UPDATE mobile_scans SET bill_id = ? WHERE device_id = ? AND scan_id = ?", (bill_id, device_id, scan_id))
    _reading.discard((device_id, scan_id))


def fail(device_id: str, scan_id: str, status: int, detail: str, code: str) -> None:
    """The photos themselves can't be read. Remembered, so sending them again doesn't pay for another read."""
    with get_db() as db:
        db.execute("UPDATE mobile_scans SET error_status = ?, error_detail = ?, error_code = ? WHERE device_id = ? AND scan_id = ?",
                   (status, detail, code, device_id, scan_id))
    _reading.discard((device_id, scan_id))


def release(device_id: str, scan_id: str) -> None:
    """The read didn't happen or broke on our side: the same scan may be tried again. A finished scan is left alone."""
    with get_db() as db:
        db.execute("DELETE FROM mobile_scans WHERE device_id = ? AND scan_id = ? AND bill_id IS NULL AND error_status IS NULL "
                   "AND process = ?", (device_id, scan_id, _process))
    _reading.discard((device_id, scan_id))
