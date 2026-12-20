"""The small judgments a hold call needs from Gemini: which menu digit, is this a live person or a recording, and on an
address call, what address they said and whether they said yes. Each falls back to simple rules when Gemini can't be
reached, and never guesses: when unsure, keep holding, ask again, or hand the call to the patient."""

import json
import logging
import re

import config
import scanner
from google.genai import types

log = logging.getLogger(__name__)
RECORDING_WORDS = ("your call is important", "please hold", "all of our representatives", "next available", "estimated wait",
                   "stay on the line", "thank you for calling", "press ", "for billing", "para espa", "this call may be recorded")
MENU_WORDS = ("press", "say ", "for ", "option")


def _ask(prompt: str, max_tokens: int = 10) -> str:
    client = scanner._get_client()
    response = client.models.generate_content(model=config.GEMINI_MODEL, contents=[prompt],
                                              config=types.GenerateContentConfig(temperature=0, max_output_tokens=max_tokens))
    return (response.text or "").strip()


def classify_menu(text: str) -> str:
    """One digit for patient billing or account questions, or WAIT when this is not a menu or has no billing option."""
    if not any(word in text.lower() for word in MENU_WORDS):
        return "WAIT"
    try:
        answer = _ask("This is a hospital phone menu prompt. Pick the digit for patient billing or account questions. "
                      f"Reply with one digit or WAIT.\n\nPrompt: {text}")
    except Exception as exc:
        log.warning("Menu classification failed: %s", exc)
        return "WAIT"
    return answer if re.fullmatch(r"[0-9*#]", answer) else "WAIT"


def classify_person(text: str) -> bool:
    """True only for a live person starting a conversation ("this is Maria, how can I help"), never for a recording."""
    lowered = text.lower()
    if len(text.split()) < 3 or any(word in lowered for word in RECORDING_WORDS):
        return False
    try:
        answer = _ask("Is this a live person starting a conversation (for example 'this is Maria, how can I help'), "
                      f"or a recording (for example 'your call is important to us')? Reply PERSON or RECORDING.\n\nText: {text}")
    except Exception as exc:
        log.warning("Person classification failed: %s", exc)
        return False
    return answer.upper().startswith("PERSON")


NEEDS_PATIENT_WORDS = ("date of birth", "verify", "hipaa", "the patient", "can't give", "cannot give", "can't release", "speak with the",
                       "authorization", "who am i speaking", "account number", "social security")
YES = re.compile(r"\b(yes|yeah|yep|correct|right|that's it|that is it|exactly|uh-huh|mm-hmm|sure)\b", re.I)
NO = re.compile(r"\b(no|nope|not quite|wrong|incorrect|actually)\b", re.I)
ONE_LINE = re.compile(r"(?P<line1>(?:p\.?\s*o\.?\s*box|\d+)[^,]*?),\s*(?:(?P<line2>(?:suite|ste|unit|floor|dept|room)[^,]*),\s*)?"
                      r"(?P<city>[a-z .'-]+),\s*(?P<state>[a-z]{2})\.?\s*,?\s*(?P<zip>\d{5}(?:-\d{4})?)", re.I)


def extract_address(text: str):
    """The mailing address a billing office said, as fields; "PATIENT" when they need to speak with the patient first;
    None when no full address was said."""
    lowered = text.lower()
    try:
        answer = _ask("A hospital billing office was asked for its mailing address for written billing disputes. Their spoken "
                      "answer is below. If they gave a full US mailing address, reply with JSON only: "
                      '{"line1": "", "line2": "", "city": "", "state": "two letters", "zip": "five digits"}. '
                      "Write a P.O. Box as \"P.O. Box\" and numbers as digits. If they need to verify or speak with the patient "
                      f"first, reply PATIENT. Otherwise reply NONE.\n\nAnswer: {text}", max_tokens=120)
    except Exception as exc:
        log.warning("Address extraction failed: %s", exc)
        answer = ""
    answer = answer.strip().strip("`").removeprefix("json").strip()
    if answer.upper().startswith("PATIENT"):
        return "PATIENT"
    if answer.startswith("{"):
        try:
            found = json.loads(answer)
            return found if isinstance(found, dict) else None
        except ValueError:
            pass
    if any(word in lowered for word in NEEDS_PATIENT_WORDS):
        return "PATIENT"
    match = ONE_LINE.search(text)
    if not match:
        return None
    line1 = re.sub(r"(?i)^p\.?\s*o\.?\s*box", "P.O. Box", match["line1"].strip())
    return {"line1": line1, "line2": (match["line2"] or "").strip(), "city": match["city"].strip().title(),
            "state": match["state"].upper(), "zip": match["zip"]}


def is_yes(text: str) -> bool | None:
    """True for a plain yes, False for a no, None when unclear (treated as no by the caller)."""
    yes, no = bool(YES.search(text or "")), bool(NO.search(text or ""))
    return None if yes == no else yes
