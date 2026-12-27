"""A public example of the paid report, on a made-up bill from a made-up hospital.

The number, the letter and the call script come from the same code as a real report, so the example can't promise more."""

from __future__ import annotations

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse

import ask_number
import config
import feature_flags
import report
from web_templates import Templates

router = APIRouter()
templates = Templates(directory="templates")
templates.env.globals["config"] = config
templates.env.globals["appeals_open"] = lambda: feature_flags.is_on("appeals")
PATH = "/example-report"

DAY = "2026-11-03"
BILL = [("99284", "ER visit, level 4", 2900.0, 940.0), ("74177", "CT scan, abdomen and pelvis", 4700.0, 1850.0),
        ("74177", "CT scan, abdomen and pelvis", 4700.0, 1850.0), ("80053", "Blood panel", 310.0, None)]  # code, name, charged, posted cash price


def example() -> dict:
    items = [{"id": n, "cpt_code": code, "description": name, "quantity": 1, "charged_amount": charged, "date_of_service": DAY}
             for n, (code, name, charged, _) in enumerate(BILL)]
    repeat = {"finding_type": "duplicate_charge", "severity": "high", "parsed_details": {"line_item": items[1]}}
    lines = [{"line_id": n, "code": code, "description": name, "date": DAY, "units": 1, "asked": charged, "cash_price": cash, "gap": charged - cash}
             for n, (code, name, charged, cash) in enumerate(BILL) if cash]
    prices = {"over": len(lines), "lines": lines, "hospital": {"name": "Example Hospital"}, "source_url": None, "source_updated_on": None}
    total = sum(charged for _, _, charged, _ in BILL)
    found = ask_number.work_out({"bill": {"total_charged": total}, "line_items": items, "findings": [repeat]}, prices)
    return {**found, "items": items, "letter": ask_number.letter(found), "script": ask_number.say(found)}


@router.get(PATH, response_class=HTMLResponse)
async def example_page(request: Request):
    title = "Example Hospital Bill Report: See What You Get | BillKarma"
    description = "See a full BillKarma report on a made-up hospital bill: the number to ask for, the letter that asks for it, and what to say on the phone."
    return templates.TemplateResponse("example_report.html", {
        "request": request, "example": example(), "report_price": report.price_text(), "canonical_url": f"{config.APP_URL.rstrip('/')}{PATH}",
        "page_title": title, "og_title": title, "meta_description": description, "og_description": description})
