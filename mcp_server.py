"""BillKarma as an MCP server, so AI assistants (ChatGPT, Claude) can answer hospital-bill
questions with our data and point people to the free check.

Stateless Streamable HTTP: each POST to /mcp carries one JSON-RPC message and gets one JSON
reply. Every tool is read-only and nothing a tool receives is stored."""

from __future__ import annotations

import json
from urllib.parse import quote

import config
import free_care
import pasted_bill
import price_list
from itemized_request import build_request_letter, find_billing_contacts, validate_letter_request
from db import get_db
from tools_engine import _hospital_by_name, _lookup_cpt
from validators.official_prices import compare
from validators import ambulance


INSTRUCTIONS = (
    "BillKarma checks U.S. hospital bills against what Medicare pays for the same billing code. "
    "Use check_hospital_bill when someone has two or more charges from a bill: send every line with its code, amount and date. "
    "Use check_hospital_charge when someone asks whether a single hospital charge is too high, "
    "find_hospital_billing_office for a hospital's billing phone and address, "
    "get_hospital_free_care_limits when someone can't afford a hospital bill, "
    "write_itemized_bill_request when they only have a summary bill, and get_dispute_price when they "
    "ask what it costs to have BillKarma dispute a bill. Medicare rates are a benchmark, not what a "
    "hospital is required to charge. Not legal advice."
)


def _link(path: str) -> str:
    return f"{config.APP_URL.rstrip('/')}{path}{'&' if '?' in path else '?'}{config.MCP_LINK_TAG}"


def _check_ambulance_charge(found: dict, amount_charged: float | None) -> dict:
    code, rates = found["cpt_code"], found["ambulance_rates"]
    result = {
        "found": bool(rates),
        "billing_code": code,
        "description": found["description"],
        "medicare_pays": found["ambulance"],
        "keep_in_mind": ambulance.NOT_BOUND[code in ambulance.AIR],
        "check_whole_bill": _link("/scan"),
    }
    if rates and amount_charged and code in ambulance.MILES:
        result["amount_charged"] = amount_charged
        result["compare"] = "Divide the charge by the miles on the bill to compare it with Medicare's rate per mile."
    elif rates and amount_charged:
        result["amount_charged"] = amount_charged
        result["times_medicare"] = round(amount_charged / rates["rate"], 1)
    return result


def check_hospital_charge(billing_code: str, amount_charged: float | None = None, zip_code: str = "", units: int | None = None,
                          modifier: str = "", date: str = "") -> dict:
    found = _lookup_cpt(billing_code, zip_code)
    if found and found.get("ambulance"):
        return _check_ambulance_charge(found, amount_charged)
    if found and found.get("official_price"):
        line = {"cpt_code": found["cpt_code"], "charged_amount": amount_charged, "quantity": units, "stated_units": units,
                "modifiers": [modifier] if modifier else [], "date_of_service": date}
        return {"found": True, **(compare(line, zip_code) or found["official_price"]), "check_whole_bill": _link("/scan")}
    if not found or not found.get("medicare_rate"):
        return {
            "found": False,
            "message": f"No Medicare rate on file for {billing_code}. It may be a supply, a drug or a hospital-specific code.",
            "check_whole_bill": _link("/scan"),
        }
    physician = float(found["medicare_rate"])
    facility = float(found.get("opps_rate") or 0)
    medicare_total = physician + facility
    result = {
        "found": True,
        "billing_code": found["cpt_code"],
        "description": found.get("description"),
        "medicare_physician_rate": physician,
        "medicare_physician_rate_is": f"local to ZIP {zip_code.strip()[:5]}" if found.get("rate_is_local") else "national",
        "medicare_hospital_rate": facility or None,
        "medicare_hospital_rate_is": "national" if facility else None,
        "medicare_total": round(medicare_total, 2),
        "region": found.get("region"),
        "check_whole_bill": _link("/scan"),
    }
    if found["surgery_center"]:
        result["at_a_surgery_center"] = found["surgery_center"]
    benchmark = found.get("benchmark") or {}
    if benchmark.get("median_charged"):
        result["typical_hospital_charge"] = benchmark["median_charged"]
    if amount_charged:
        multiple = amount_charged / medicare_total
        result["amount_charged"] = amount_charged
        result["times_medicare"] = round(multiple, 1)
        result["summary"] = (
            f"${amount_charged:,.2f} is {multiple:.1f} times the ${medicare_total:,.2f} Medicare pays in total "
            f"for {found.get('description') or found['cpt_code']}."
            + (" That's high enough to question in writing." if multiple >= config.MEDICARE_MARKUP_THRESHOLD else "")
        )
    return result


def _prefilled_link(charges: list[dict]) -> str:
    """The paste page with these charges filled in. They ride after the #, which browsers never send to a server."""
    # quote() leaves "~" alone, and "~" separates the rows.
    rows = ["*".join(quote(str(value or ""), safe="").replace("~", "%7E") for value in (
        c.get("billing_code") or c.get("description"), c.get("amount"), c.get("date"), c.get("units"))).rstrip("*") for c in charges]
    return f"{_link('/paste-bill')}#{'~'.join(rows)}"


def check_hospital_bill(charges: list, zip_code: str = "", amount_owed: float | None = None, insurer: str = "", facility_id: str = "") -> dict:
    if not isinstance(charges, list) or not all(isinstance(c, dict) for c in charges):
        raise ValueError("charges must be a list of lines")
    with get_db() as db:
        row = db.execute("SELECT facility_id, name, city, state, phone FROM hospitals WHERE facility_id = ?", (str(facility_id or ""),)).fetchone()
    found = pasted_bill.check(charges, zip_code, amount_owed, insurer, dict(row) if row else None)
    summary, free = found["summary"], found["free"]
    flagged = 0 if summary["info_only"] else len(summary["charges"])
    result = {
        "charges_checked": found["checked"],
        "bill_total": found["bill_total"],
        "charges_worth_asking_about": flagged,
        "amount_in_question": summary["headline_amount"] if flagged else 0,
        "amount_is": "possible billing errors" if summary["headline_kind"] == "errors" else f"the part above {config.MEDICARE_MARKUP_THRESHOLD:g} times what Medicare pays",
        "not_a_promise": "These are charges worth asking the hospital about. The hospital may have a good reason, and may not lower the bill.",
    }
    if ask := found["ask"]:
        result["number_to_ask_for"] = {
            "ask_to_pay": ask["number"], "instead_of": ask["now"], "taken_off_for_repeated_charges": ask["repeat_off"],
            "taken_off_to_match_the_hospitals_own_cash_prices": ask["cash_off"], "hospital": ask["hospital"]["name"], "price_file": ask["source_url"],
            "keep_in_mind": "The hospital decides. Cash prices are for people who pay without insurance, and paying that way may not count toward a deductible."}
    if free and flagged:
        result["strongest_example"] = {key: value for key, value in {
            "billing_code": free["code"], "description": free["description"], "charged": free.get("charged"),
            "problem": free["reason_label"], "why": free.get("reason_message")}.items() if value}
    references = [compare({**c, "cpt_code": c.get("billing_code"), "charged_amount": c.get("amount"), "quantity": c.get("units"),
                           "date_of_service": c.get("date")}, zip_code) for c in charges[:config.PASTE_MAX_LINES]]
    if any(references):
        result["drug_and_equipment_prices"] = [r for r in references if r][:config.MCP_MAX_PRICE_ROWS]
    if not any(c.get("date") for c in charges):
        result["add_dates"] = "Without dates we can't tell whether the same charge was billed twice on one day."
    result["see_every_flagged_charge"] = _prefilled_link(charges[:config.PASTE_MAX_LINES])
    return result


def find_hospital_billing_office(query: str) -> dict:
    contacts = find_billing_contacts(query)
    hospitals = []
    for contact in contacts:
        metrics = _hospital_by_name(contact["name"]) or {}
        hospitals.append({
            "facility_id": contact["facility_id"],
            "name": contact["name"],
            "address": ", ".join(p for p in (contact.get("address"), contact.get("city"), f"{contact.get('state')} {contact.get('zip') or ''}".strip()) if p),
            "main_phone": contact.get("phone"),
            "nonprofit": bool(metrics.get("is_nonprofit")) if metrics.get("is_nonprofit") is not None else None,
            "billing_grade": metrics.get("billing_grade"),
            "list_prices_times_medicare": round(metrics["avg_markup"], 1) if metrics.get("avg_markup") else None,
            "profile": _link(f"/hospitals/{contact['state_slug']}/{contact['city_slug']}/{contact['slug']}/"),
            "request_itemized_bill": _link(f"/itemized-bill?facility={contact['facility_id']}"),
        })
    return {"hospitals": hospitals, "count": len(hospitals)}


def _from_price_list(facility_id: str, code: str) -> dict | None:
    """The hospital's own price file, for the many hospitals without a Medicare comparison: posted prices next to the typical US hospital's."""
    hospital = price_list.for_hospital(facility_id)
    rows = [r for group in hospital["groups"] for r in group["rows"] if code in ("", r["cpt_code"])] if hospital else []
    if not rows:
        return None
    if not code:
        rows.sort(key=lambda r: r["gross"] / (r["typical"] or r["gross"]), reverse=True)
    return {
        "found": True,
        "facility_id": facility_id,
        "prices": [{key: value for key, value in {
            "billing_code": r["cpt_code"], "description": r["name"], "list_price": r["gross"], "cash_price": r["cash"],
            "typical_us_list_price": r["typical"], "insurers_pay_from": r["insurer_low"], "insurers_pay_to": r["insurer_high"],
            "compare_hospitals": _link(f"/prices/{r['cpt_code']}/")}.items() if value is not None}
            for r in rows[:config.MCP_MAX_PRICE_ROWS]],
        "source_file": hospital["source_url"],
        "source_file_updated": hospital["updated_on"],
        "note": "List price is not what most insured patients pay. The cash price is the hospital's posted self-pay price.",
    }


def get_hospital_prices(facility_id: str, billing_code: str = "") -> dict:
    code = billing_code.strip().upper()
    query = """
        SELECT cpt_code,
               COALESCE(description, (SELECT o.description FROM hospital_opps_rates o
                                      WHERE o.cpt_code = hospital_prices.cpt_code ORDER BY o.effective_year DESC LIMIT 1)) AS description,
               gross_charge, cash_price, medicare_rate, markup_vs_medicare, source_url, source_updated_on
        FROM hospital_prices
        WHERE facility_id = ? AND gross_charge IS NOT NULL AND medicare_rate IS NOT NULL
          AND data_year = (SELECT MAX(data_year) FROM hospital_prices WHERE facility_id = ? AND gross_charge IS NOT NULL)
    """
    params = [facility_id.strip(), facility_id.strip()]
    if code:
        query += " AND cpt_code = ?"
        params.append(code)
    query += " ORDER BY markup_vs_medicare DESC LIMIT ?"
    with get_db() as db:
        rows = db.execute(query, (*params, config.MCP_MAX_PRICE_ROWS)).fetchall()
    if not rows and (listed := _from_price_list(facility_id.strip(), code)):
        return listed
    if not rows:
        return {"found": False, "message": "No list-price data loaded for this hospital" + (f" and code {code}." if code else " yet."),
                "check_whole_bill": _link("/scan")}
    return {
        "found": True,
        "facility_id": facility_id.strip(),
        "prices": [
            {"billing_code": r["cpt_code"], "description": r["description"], "list_price": r["gross_charge"],
             "cash_price": r["cash_price"], "medicare_hospital_rate": r["medicare_rate"],
             "list_times_medicare": round(r["markup_vs_medicare"], 1),
             "source_file": r["source_url"], "source_file_updated": r["source_updated_on"]}
            for r in rows
        ],
        "note": "List price is not what most insured patients pay. The cash price is the hospital's posted self-pay price.",
    }


def get_hospital_free_care_limits(facility_id: str, household_size: int = 1) -> dict:
    """What the hospital told the IRS. It takes no income: the person compares their own."""
    with get_db() as db:
        row = db.execute("SELECT name, state, state_slug, city_slug, slug, phone FROM hospitals WHERE facility_id = ?", (facility_id,)).fetchone()
    if not row:
        return {"found": False, "message": "No hospital with that facility_id. Use find_hospital_billing_office first."}
    page = _link(f"{free_care.PATH}{row['state_slug']}/{row['city_slug']}/{row['slug']}/")
    filing = free_care.filing(facility_id)
    if not filing:
        return {"found": False, "how_to_apply": page, "main_phone": row["phone"],
                "message": "No IRS filing matched. That doesn't mean there is no help: ask the hospital for its financial assistance policy."}
    size = min(max(household_size, 1), config.FREE_CARE_HOUSEHOLD_SIZES)
    limits = free_care.yearly_limits(filing, row["state"])[size - 1]
    return {
        "found": True, "hospital": row["name"], "tax_year": filing["tax_year"], "household_size": size, "guideline_year": config.FPL_YEAR,
        "free_care_up_to_percent_of_poverty_level": filing["free"], "free_care_income_limit": limits["free"],
        "discounted_care_up_to_percent_of_poverty_level": filing["discount"], "discounted_care_income_limit": limits["discount"],
        "also_looks_at": filing["looks_at"], "policy": filing["policy_url"], "application": filing["application_url"],
        "main_phone": row["phone"], "how_to_apply": page, "source": filing["filing_url"],
        "note": "Reported to the IRS for that tax year and may have changed. The hospital decides. Insured people may also get help. Ask for the current policy.",
    }


def write_itemized_bill_request(**fields) -> dict:
    problems = validate_letter_request(fields)
    if problems:
        return {"ready": False, "missing": problems}
    letter = build_request_letter(fields)
    return {
        "ready": True,
        "letter": letter["letter"],
        "hospital_must_respond_by": letter["response_due"],
        "after_it_arrives": _link("/scan"),
    }


def get_dispute_price(bill_total: float | None = None) -> dict:
    """What BillKarma charges. The price doesn't depend on the bill's size; bill_total is accepted for older callers."""
    return {
        "bill_check": 0,
        "report_price": config.REPORT_PRICE_CENTS / 100,
        "report_includes": [
            "Every flagged charge, with the Medicare rate it was compared with",
            "A dispute letter written for the bill, to send yourself",
            "A phone script for the billing office",
        ],
        "certified_mail_price": config.MAIL_LETTER_PRICE_CENTS / 100,
        "certified_mail_note": "Optional, in the BillKarma iPhone app: we print the letter and send it by USPS Certified Mail with tracking.",
        "refund_note": "The report is not refunded based on what the hospital decides. A mailing is refunded if it can't be sent.",
        "does_not_include": ["Phone negotiation", "Follow-ups on your behalf", "Legal advice"],
        "start_with_free_check": _link("/scan"),
    }


_READ_ONLY = {"readOnlyHint": True, "destructiveHint": False, "openWorldHint": False}

TOOLS = {
    "check_hospital_bill": {
        "handler": check_hospital_bill,
        "description": ("Check a whole hospital bill at once: prices far above Medicare, the same charge billed twice, tests that should be billed "
                        "together and visit levels that look high. Send only the charges. Never send a name, birth date, address, account number or member ID."),
        "inputSchema": {
            "type": "object",
            "properties": {
                "charges": {
                    "type": "array", "minItems": 1, "maxItems": config.PASTE_MAX_LINES,
                    "description": "Every charge line on the itemized bill",
                    "items": {
                        "type": "object",
                        "properties": {
                            "billing_code": {"type": "string", "description": "CPT or HCPCS code, e.g. 99285"},
                            "description": {"type": "string", "description": "What the bill calls it. Needed only when there's no code"},
                            "amount": {"type": "number", "description": "The amount charged for the line, in dollars"},
                            "date": {"type": "string", "description": "Date of service, YYYY-MM-DD. Needed to find repeated charges"},
                            "units": {"type": "integer", "description": "Quantity, if more than 1. For a drug, the billing units printed on the line, not the number of vials"},
                            "modifiers": {"type": "array", "items": {"type": "string"}, "description": "Two-character modifiers printed by the code. Equipment needs NU (new), UE (used) or RR (rented)"},
                        },
                        "required": ["amount"],
                    },
                },
                "zip_code": {"type": "string", "description": "ZIP code where care was given, for local doctor rates. For an ambulance, where the patient was picked up"},
                "amount_owed": {"type": "number", "description": "What the patient still owes, if the bill says"},
                "insurer": {"type": "string", "description": "Health insurer's name, if the person was insured"},
                "facility_id": {"type": "string", "description": "The hospital's id from find_hospital_billing_office. With it, the answer includes one number to ask to pay, from the hospital's own posted cash prices"},
            },
            "required": ["charges"],
        },
    },
    "check_hospital_charge": {
        "handler": check_hospital_charge,
        "description": ("Compare a hospital charge for one billing code (CPT or HCPCS) with what Medicare pays for it, physician and hospital parts combined. "
                        "Also covers injected drugs (J and Q codes), medical equipment such as braces, crutches and CPAP machines (E, K, L and A codes), "
                        "and ambulance rides and miles (A0425 to A0436) when given the ZIP code of the pickup."),
        "inputSchema": {
            "type": "object",
            "properties": {
                "billing_code": {"type": "string", "description": "CPT or HCPCS code from the itemized bill, e.g. 99285"},
                "amount_charged": {"type": "number", "description": "The amount the hospital charged for that line, in dollars"},
                "zip_code": {"type": "string", "description": "ZIP code where care was given, for local doctor rates. For equipment, the patient's. For an ambulance, where the patient was picked up"},
                "units": {"type": "integer", "description": "For a drug: the billing units printed on the line, not the number of vials. Leave out if not printed"},
                "modifier": {"type": "string", "description": "For equipment: NU (new), UE (used) or RR (rented), if printed"},
                "date": {"type": "string", "description": "Date of service, YYYY-MM-DD. Drug prices change every quarter"},
            },
            "required": ["billing_code"],
        },
    },
    "find_hospital_billing_office": {
        "handler": find_hospital_billing_office,
        "description": "Find a U.S. hospital's address and main phone, whether it's nonprofit, and how its list prices compare with Medicare.",
        "inputSchema": {
            "type": "object",
            "properties": {"query": {"type": "string", "description": "Hospital name or city"}},
            "required": ["query"],
        },
    },
    "get_hospital_prices": {
        "handler": get_hospital_prices,
        "description": "A hospital's own posted list price and cash price for one billing code, or for its highest-markup procedures, next to Medicare's hospital rate or the typical US hospital's price. Get facility_id from find_hospital_billing_office.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "facility_id": {"type": "string", "description": "facility_id returned by find_hospital_billing_office"},
                "billing_code": {"type": "string", "description": "Optional CPT code, e.g. 74176; leave out for the highest-markup procedures"},
            },
            "required": ["facility_id"],
        },
    },
    "get_hospital_free_care_limits": {
        "handler": get_hospital_free_care_limits,
        "description": ("The income limits a nonprofit hospital reported to the IRS for free and discounted care, and how to apply. Get facility_id from "
                        "find_hospital_billing_office. Never send income: compare it with the limits yourself, and never say the person qualifies."),
        "inputSchema": {
            "type": "object",
            "properties": {
                "facility_id": {"type": "string", "description": "facility_id returned by find_hospital_billing_office"},
                "household_size": {"type": "integer", "description": "People in the household, for limits in dollars"},
            },
            "required": ["facility_id"],
        },
    },
    "write_itemized_bill_request": {
        "handler": write_itemized_bill_request,
        "description": "Write a letter asking a hospital for an itemized bill with every billing code, citing the HIPAA right of access (30-day response). Ask the person for the fields first.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "your_name": {"type": "string"},
                "your_address": {"type": "string", "description": "Mailing address for the reply"},
                "hospital_name": {"type": "string"},
                "hospital_address": {"type": "string"},
                "hospital_city_line": {"type": "string", "description": "City, state and ZIP of the hospital"},
                "account_number": {"type": "string"},
                "service_dates": {"type": "string"},
                "patient_name": {"type": "string", "description": "Only if the patient is someone else"},
                "reply_email": {"type": "string", "description": "Email the hospital can reply to"},
            },
            "required": ["your_name", "your_address", "hospital_name"],
        },
    },
    "get_dispute_price": {
        "handler": get_dispute_price,
        "description": "What BillKarma charges: the free bill check, the report with dispute letter and phone script, and optional Certified Mail.",
        "inputSchema": {
            "type": "object",
            "properties": {"bill_total": {"type": "number", "description": "Optional. What the patient owes, in dollars; the price is the same for any bill"}},
            "required": [],
        },
    },
}

PARSE_ERROR, _INVALID_REQUEST, _METHOD_NOT_FOUND, _INVALID_PARAMS = -32700, -32600, -32601, -32602


def _reply(msg_id, result=None, error=None) -> dict:
    body = {"jsonrpc": "2.0", "id": msg_id}
    if error:
        body["error"] = error
    else:
        body["result"] = result
    return body


# For app directories that don't allow selling digital services or collecting personal details: no prices, no letter fields.
DIRECTORY_TOOLS = ("check_hospital_bill", "check_hospital_charge", "find_hospital_billing_office", "get_hospital_prices")
DIRECTORY_INSTRUCTIONS = (
    "BillKarma checks U.S. hospital bills against what Medicare pays for the same billing code. Use check_hospital_bill for two or more "
    "charges and check_hospital_charge for one. Send only codes, amounts and dates, never a name, account number or member ID. "
    "Medicare rates are a benchmark, not what a hospital is required to charge. Not legal or medical advice."
)


def _tool_list(names) -> list[dict]:
    return [
        {"name": name, "title": name.replace("_", " ").capitalize(), "description": spec["description"],
         "inputSchema": spec["inputSchema"], "annotations": _READ_ONLY}
        for name, spec in TOOLS.items() if name in names
    ]


_JSON_TYPES = {"string": str, "number": (int, float), "integer": int, "array": list, "object": dict, "boolean": bool}


def _call_tool(params: dict, names) -> dict:
    spec = TOOLS.get(params.get("name")) if params.get("name") in names else None
    if not spec:
        raise LookupError(f"Unknown tool: {params.get('name')}")
    args = params.get("arguments") or {}
    if not isinstance(args, dict):
        return {"content": [{"type": "text", "text": "arguments must be an object"}], "isError": True}
    allowed = spec["inputSchema"]["properties"]
    wrong = [k for k, v in args.items() if k in allowed and v is not None and not isinstance(v, _JSON_TYPES.get(allowed[k].get("type"), object))]
    if wrong:
        return {"content": [{"type": "text", "text": f"Wrong type: {', '.join(wrong)}"}], "isError": True}
    missing = [k for k in spec["inputSchema"].get("required", []) if args.get(k) in (None, "")]
    if missing:
        return {"content": [{"type": "text", "text": f"Missing: {', '.join(missing)}"}], "isError": True}
    try:
        data = spec["handler"](**{k: v for k, v in args.items() if k in allowed})
    except (TypeError, ValueError, OverflowError, AttributeError) as exc:
        return {"content": [{"type": "text", "text": f"Couldn't run {params['name']}: {exc}"}], "isError": True}
    return {"content": [{"type": "text", "text": json.dumps(data, indent=1)}], "structuredContent": data, "isError": False}


def handle_message(message, directory: bool = False) -> dict | None:
    """One JSON-RPC message in, one reply out (None for notifications). directory: only the tools app directories allow."""
    names = DIRECTORY_TOOLS if directory else tuple(TOOLS)
    if not isinstance(message, dict) or message.get("jsonrpc") != "2.0" or "method" not in message:
        return _reply(message.get("id") if isinstance(message, dict) else None,
                      error={"code": _INVALID_REQUEST, "message": "Expected a JSON-RPC 2.0 request"})
    method, msg_id, params = message["method"], message.get("id"), message.get("params") or {}
    if not isinstance(params, dict):
        return _reply(msg_id, error={"code": _INVALID_PARAMS, "message": "params must be an object"})
    if msg_id is None:
        return None
    if method == "initialize":
        requested = params.get("protocolVersion")
        version = requested if requested in config.MCP_PROTOCOL_VERSIONS else config.MCP_PROTOCOL_VERSIONS[0]
        return _reply(msg_id, {
            "protocolVersion": version,
            "capabilities": {"tools": {"listChanged": False}},
            "serverInfo": {"name": "billkarma", "title": "BillKarma", "version": config.MCP_SERVER_VERSION},
            "instructions": DIRECTORY_INSTRUCTIONS if directory else INSTRUCTIONS,
        })
    if method == "ping":
        return _reply(msg_id, {})
    if method == "tools/list":
        return _reply(msg_id, {"tools": _tool_list(names)})
    if method == "tools/call":
        try:
            return _reply(msg_id, _call_tool(params, names))
        except LookupError as exc:
            return _reply(msg_id, error={"code": _INVALID_PARAMS, "message": str(exc)})
    return _reply(msg_id, error={"code": _METHOD_NOT_FOUND, "message": f"Method not found: {method}"})
