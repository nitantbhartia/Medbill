"""Checks a bill from its text instead of a photo: charges pasted from a hospital's website, or sent by an AI assistant.

No AI reads the text, so it costs nothing and nothing leaves our server. Lines we can't read are left out, and the person
checks what we read before seeing results."""

from __future__ import annotations

import re
from datetime import date

import analyzer
import ask_number
import config
import scan_dates
import own_price
import scan_pipeline
from charge_summary import group_findings_by_charge
from mobile_view import free_charge
from procedure_names import NAMES
from validators import ambulance
from validators.modifiers import modifiers_of
from validators.official_prices import lookup as official_price
from validators.pricing import get_medicare_rate, get_opps_rate

# Lengths are capped so a wall of digits and commas can't keep the pattern, and the whole site, busy.
# A comma inside an amount only separates thousands, so rows copied from a spreadsheet ("99285,1,450.00") keep their columns apart.
_DIGITS = r"(?:(?<!\d,)\d{1,3}(?:,\d{3}){1,4}|\d{1,12})"
_AMOUNT = re.compile(rf"(?<![\w.])(?P<neg>[-(\u2212]\s?)?(?:\$\s?(?P<neg2>[-\u2212])?\s?{_DIGITS}(?:\.\d{{1,2}})?|{_DIGITS}\.\d{{2}})(?![\d.])")
_LINE_MAX_CHARS = 500
_DATE = re.compile(r"\b(?:\d{4}-\d{1,2}-\d{1,2}|\d{1,2}[/-]\d{1,2}[/-](?:\d{4}|\d{2}))\b")
_CODE = re.compile(r"\b(\d{5}|[A-Z]\d{4}|\d{4}[A-Z])(?:[- ]((?:\d{2}|LT|RT|TC|NU|RR|UE|K[CEFU]|X[EPSU])(?:[, -](?:\d{2}|LT|RT|TC|NU|RR|UE|K[CEFU]|X[EPSU]))*))?(?![\w.])", re.I)
_QUANTITY = re.compile(r"\b(?:qty|quantity|units?)\b\s*[:=]?\s*(\d{1,3})\b|(?<!\S)[x\u00d7]\s?(\d{1,3})\b|\b(\d{1,3})\s?(?:units?|x)\b", re.I)
_OWED = re.compile(r"\b(?:amount (?:you owe|due)|balance due|you owe|your (?:balance|share|responsibility)|patient (?:responsibility|balance|owes)|pay this amount|total due)\b", re.I)
_TOTAL = re.compile(r"\b(?:total (?:charges?|billed|amount)|total|charges total)\b", re.I)
_NOT_A_CHARGE = re.compile(r"\b(?:payments?|paid|adjust(?:ments?|ed)?|discounts?|sub-?total|previous balance|write-?off|insurance (?:covered|savings))\b", re.I)
_HEADER = re.compile(r"^(?:\W*(?:date|of|service|services|description|code|codes|cpt|hcpcs|rev|revenue|qty|quantity|units?|amount|charges?|billed|price|total|procedure|item)\b)+\W*$", re.I)


class NothingToCheck(ValueError):
    """The text holds no charge with an amount."""


def _number(text: str) -> float:
    return float(re.sub(r"[^\d.]", "", text))


def _amounts(line: str) -> list[float]:
    """The amounts on a line. A minus sign or brackets make one negative."""
    return [-_number(m[0]) if m["neg"] or m["neg2"] else _number(m[0]) for m in _AMOUNT.finditer(line)]


def _known(code: str) -> bool:
    today = date.today().isoformat()  # a code can be new this year, or gone since the bill was sent
    return code in NAMES or code in ambulance.NAMES or bool(official_price(code)) or any(get_medicare_rate(code, date_of_service=day) or get_opps_rate(code, day) for day in (None, today))


def _code_in(text: str) -> tuple[re.Match | None, str | None]:
    """The billing code on a line. An account or ZIP number can look like one, so a code we know wins."""
    found = list(_CODE.finditer(text))
    best = next((m for m in found if _known(m[1].upper())), found[0] if found else None)
    return best, best[1].upper() if best else None


def _charge(line: str, day: str | None) -> dict | None:
    """One charge from one line, or None when it isn't one."""
    date_found = _DATE.search(line)
    amounts = _amounts(line)
    rest = _DATE.sub(" ", _AMOUNT.sub(" ", line))
    match, code = _code_in(rest)
    if not amounts and code and _known(code):  # typed by hand: "99285 4500"
        typed = re.search(r"(?<!\S)(\d[\d,]*)\s*$", rest[match.end():])
        amounts = [_number(typed[1])] if typed else []
        rest = rest[:match.end() + typed.start()] if typed else rest
    if not amounts or amounts[0] < 0 or max(amounts) == 0:  # starts with a minus: a payment or a credit
        return None
    quantity = _QUANTITY.search(rest)
    words = _QUANTITY.sub(" ", rest.replace(match[0], " ", 1) if match else rest)
    words = " ".join(re.sub(r"\b(?:CPT|HCPCS)\b:?|[|;*]", " ", words).split()).strip(" -:,.")
    words = re.sub(r"^0\d{3}\s+(?=\D)", "", words)  # the hospital's department (revenue) code
    first = _AMOUNT.search(line)
    column = re.search(r"\s(\d{1,2})[\s|]*$", line[:first.start()]) if first and code and not quantity else None  # an unlabelled quantity column
    modifiers = re.split(r"[, -]", match[2].upper()) if match and match[2] else []
    if not code and not re.search(r"[A-Za-z]{3}", words):
        return None
    return {
        "date_of_service": date_found[0] if date_found else day,
        "cpt_code": code,
        "description": words[:200] or NAMES.get(code or "") or ambulance.NAMES.get(code or "") or f"Code {code}",
        "quantity": max(1, int(next(g for g in quantity.groups() if g))) if quantity else 1,
        "column": int(column[1]) if column else None,
        "charged_amount": max(amounts),  # the charge is never smaller than the discount, the payment or what's left to pay
        "modifiers": modifiers,
        "confidence": "high",
    }


def read(text: str) -> dict:
    """The bill in the shape a scan produces. Raises NothingToCheck when there are no charges."""
    lines, waiting, day, printed, label = [], [], None, {}, None
    for raw in text[:config.PASTE_MAX_CHARS].splitlines():
        line = " ".join(raw[:_LINE_MAX_CHARS].replace("\u00a0", " ").split())
        if not line or _HEADER.match(line):
            continue
        amounts, (_, code) = _amounts(line), _code_in(_DATE.sub(" ", _AMOUNT.sub(" ", line)))
        kind = None if code else "owed" if _OWED.search(line) else "skip" if _NOT_A_CHARGE.search(line) else "total" if _TOTAL.match(line) else None
        if kind or (label and amounts and not re.search(r"[A-Za-z]", line)):  # a total's amount can be on the next line
            if amounts:
                printed[kind or label] = max(amounts)
            label, waiting = None if amounts else kind, []
            continue
        label = None
        charge = _charge(line, day)
        if charge is None and amounts and waiting:  # each cell of a table came through on its own line
            charge = _charge(" ".join([*waiting, line]), day)
        elif charge and not code and waiting and _code_in(" ".join(waiting))[1]:
            charge = _charge(" ".join([*waiting, line]), day)
        if charge:
            lines.append(charge)
            waiting = []
        elif not amounts:
            if _DATE.search(line):
                day, line = _DATE.search(line)[0], re.sub(r"^(?:date of service|service date|dos|date)\b\W*", "", _DATE.sub("", line), flags=re.I).strip()
            waiting = [*waiting, line][-4:] if line else waiting
        if len(lines) > config.PASTE_MAX_LINES:
            raise NothingToCheck(f"That's more than {config.PASTE_MAX_LINES} charges. Check it in two parts.")
    # "ER visit level 5" and "vitamin B 12" also end in a number, so it's a quantity only when every coded line has one.
    columns = [(line, line.pop("column")) for line in lines]
    coded = [number for line, number in columns if line["cpt_code"]]
    is_column = len(coded) > 1 and all(coded)
    for line, number in columns:
        if number == 1 or (number and is_column):
            line["quantity"] = number
            line["description"] = re.sub(rf"\s{number}$", "", line["description"])
    if not lines:
        raise NothingToCheck("We couldn't find any charges in that. Each one needs a billing code or a description, and an amount.")
    return _bill(lines, printed.get("total"), printed.get("owed"))


def _bill(lines: list[dict], total: float | None = None, owed: float | None = None, provider: str = "", insurer: str = "") -> dict:
    return {
        "provider_name": provider.strip()[:config.MAX_NAME_LEN] or None,
        "provider_address": None,
        "bill_date": None,
        "insurer_name": insurer.strip()[:config.MAX_NAME_LEN] or None,
        "total_charged": total,
        "total_patient_owes": owed,
        "line_items": lines,
    }


def save(text: str, zip_code: str, provider: str, referral_code: str | None) -> int:
    """Check pasted charges and keep them like a scanned bill. Returns the bill's id."""
    extracted = read(text)
    extracted["provider_name"] = provider.strip()[:config.MAX_NAME_LEN] or None
    return scan_pipeline.check_and_save(extracted, zip_code, None, referral_code, input_kind="paste")[0]


def check(lines: list[dict], zip_code: str = "", amount_owed: float | None = None, insurer: str = "", hospital: dict | None = None) -> dict:
    """Check charges without keeping anything. The same free answer the website gives: how many, how much, and one in full."""
    items = []
    for line in lines[:config.PASTE_MAX_LINES]:
        amount = float(line.get("amount") or 0)
        code = str(line.get("billing_code") or "").strip().upper() or None
        if not 0 < amount < 100_000_000 or not (code or line.get("description")):
            continue
        items.append({
            "date_of_service": line.get("date") or None, "cpt_code": code, "charged_amount": amount,
            "description": str(line.get("description") or NAMES.get(code or "") or ambulance.NAMES.get(code or "") or f"Code {code}")[:200],
            "quantity": max(1, int(line.get("units") or 1)), "modifiers": sorted(modifiers_of(line)), "confidence": "high",
        })
    if not items:
        raise NothingToCheck("Send at least one charge with an amount and a billing code or description.")
    amount_owed = amount_owed if amount_owed and 0 < amount_owed < 100_000_000 else None
    extracted = scan_dates.normalise(_bill(items, owed=amount_owed, insurer=insurer))
    analysis = analyzer.analyze_bill(extracted, zip_code)
    findings = [{**f, "id": n, "finding_type": f["type"], "parsed_details": f} for n, f in enumerate(analysis["findings"])]
    total = round(sum(item["charged_amount"] for item in items), 2)
    summary = group_findings_by_charge(findings, amount_owed or total)
    ask = None
    if hospital:
        lines = [{**item, "id": n} for n, item in enumerate(extracted["line_items"])]
        results = {"bill": {**extracted, "total_charged": total}, "line_items": lines, "findings": findings}
        ask = ask_number.work_out(results, own_price.compare_lines(results, hospital))
    return {"checked": len(items), "bill_total": total, "summary": summary, "ask": ask,
            "free": free_charge({"bill": extracted, "findings": findings})}
