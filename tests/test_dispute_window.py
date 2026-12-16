"""The 30-day dispute window starts when the consumer receives the validation notice (15 U.S.C. 1692g; 12 CFR 1006.34)."""
import html
import re
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

import main
from quiz import get_recommendation
from tools_catalog import TOOLS
from tools_engine import run_tool

ROOT = Path(main.__file__).parent
PAGES = [*ROOT.glob("*.py"), *ROOT.glob("templates/**/*.html")]
WRONG_START = re.compile(
    r"30[- ]days?[^.]{0,30}(of|from|after)[^.]{0,30}first[^.]{0,20}(contact|notice|letter|communication|call)"
    r"|30[- ]days? (of|from|after) (the |your |its )?(collector|agency)\S* (notice|letter|call)"
    r"|collector\S* first contact[^.]{0,40}30 days"
    r"|30 días (desde|después de)[^.]{0,20}primer",
    re.I,
)


def test_no_page_starts_the_dispute_window_at_first_contact():
    found = []
    for path in PAGES:
        text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", path.read_text())))
        found += [f"{path.name}: {m.group(0)}" for m in WRONG_START.finditer(text)]
    assert found == []


@pytest.mark.parametrize("path", ["/collection-notice", "/rights", "/rights/texas", "/guides/debt-validation-letter-medical-debt/"])
def test_pages_start_the_window_at_receipt_of_the_notice(path):
    page = TestClient(main.app).get(path)
    assert page.status_code == 200
    text = html.unescape(re.sub(r"<[^>]+>", "", page.text)).replace("’", "'")
    assert re.search(r"30 days after you receive (a|the) collector's validation notice", text)


@pytest.mark.parametrize("answer, expected", [("yes", "window may still be open"), ("no", "does not have to pause for a late dispute")])
def test_rights_checker_explains_the_window(answer, expected):
    result = run_tool("medical-debt-rights-checker", {"state": "TX", "first_notice_within_30_days": answer})
    assert expected in str(result)
    assert "after you receive the collector's validation notice" in str(result)


def test_rights_checker_asks_when_the_notice_was_received():
    tool = next(t for t in TOOLS if t["slug"] == "medical-debt-rights-checker")
    field = next(f for f in tool["form_fields"] if f["name"] == "first_notice_within_30_days")
    assert "receive the collector's validation notice" in field["label"]


def test_generated_validation_letter_disputes_the_debt():
    assert "I dispute this debt." in str(run_tool("debt-validation-letter-generator", {"collector_name": "ABC Collections"}))


@pytest.mark.parametrize("bill_received", ["this_week", "over_6"])
def test_quiz_does_not_count_the_window_from_the_bill_date(bill_received):
    plan = get_recommendation({"situation": "collections", "timing": bill_received})
    assert "validation notice" in plan["urgency"]
