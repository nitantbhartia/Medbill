"""Reads five made-up denial letters with the live reader and checks every answer an appeal depends on."""

from __future__ import annotations

import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import appeal_reader
import appeal_rules
import config
import device_appeals


def answers(found: dict) -> dict:
    """What the appeal would use from a letter that was read."""
    return {
        "claim_number": found["claim_number"],
        "letter_date": found["letter_date"],
        "printed_deadline": device_appeals.printed_deadline(found),
        "plan_type": found["plan_type_hint"],
        "category": appeal_rules.classify(found["denial_codes"], found["denial_reason_text"] or "", found["plan_paid"], found["amount_denied"])[0],
    }


def check(expected: dict) -> list[str]:
    """What was read wrong on one letter."""
    name = expected["file"]
    try:
        found = appeal_reader.read([((Path(config.DENIAL_BENCHMARK_DIR) / name).read_bytes(), "image/png")])
    except Exception as exc:
        return [f"denial letters: {name} could not be read ({type(exc).__name__})"]
    wrong = [f"denial letters: {name} {field} was read as {value}, not {expected[field]}"
             for field, value in answers(found).items() if value != expected[field]]
    # The doctor request and the appeal quote this sentence, so it has to be the letter's own.
    if expected["reason_says"].lower() not in (found["denial_reason_text"] or "").lower():
        wrong.append(f"denial letters: {name} lost the insurer's reason ({expected['reason_says']})")
    return wrong


def gate() -> list[str]:
    """Failure messages (empty = pass). Reading needs the Gemini key, so without one it says it was skipped."""
    if not config.GEMINI_API_KEY:
        print("denial letters: skipped, no Gemini key")
        return []
    letters = [json.loads(line) for line in (Path(config.DENIAL_BENCHMARK_DIR) / "expected.jsonl").read_text().splitlines()]
    with ThreadPoolExecutor(len(letters)) as pool:
        failures = [message for messages in pool.map(check, letters) for message in messages]
    print(f"denial letters: {len(letters)} read, {len(failures)} wrong")
    return failures
