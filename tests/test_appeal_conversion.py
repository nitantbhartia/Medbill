"""Paths from existing traffic into Appeals: guides about denials, the homepage, and a bill whose statement shows a denial."""
import os
import re
import sys
from unittest.mock import MagicMock

sys.modules.setdefault("google", MagicMock())
sys.modules.setdefault("google.genai", MagicMock())
sys.modules.setdefault("google.genai.types", MagicMock())
os.environ["DB_PATH"] = ":memory:"

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

import config  # noqa: E402
import feature_flags  # noqa: E402
import insurance_check  # noqa: E402
from db import get_db  # noqa: E402
from guides import GUIDES  # noqa: E402
from main import app  # noqa: E402

client = TestClient(app)

CROSS_LINKED_GUIDES = (
    "how-to-appeal-insurance-denial", "how-to-appeal-insurance-denial-and-win", "insurance-claim-denied-what-to-do",
    "ai-insurance-claim-denials-appeal", "er-visit-denied-not-emergency", "letter-of-medical-necessity",
    "eob-denial-codes-explained", "explanation-of-benefits-eob", "prior-authorization", "prior-authorization-for-medication",
    "insurance-prior-authorization-denied", "medicare-wiser-prior-authorization", "glp1-drug-coverage", "ozempic-wegovy-cost",
    "insurance-stopped-covering-medication-january-2027", "unitedhealthcare-billing-disputes", "aetna-insurance-billing-disputes",
    "blue-cross-blue-shield-billing-disputes", "cigna-billing-disputes-guide", "humana-billing-disputes-guide",
    "kaiser-permanente-billing-disputes", "medicaid-managed-care-billing-disputes", "how-to-dispute-medicare-bill",
    "medicare-advantage-billing-problems", "mental-health-parity-billing", "mental-health-billing-and-parity-rights",
    "aba-therapy-insurance-coverage", "eating-disorder-treatment-insurance", "addiction-treatment-billing",
    "plastic-surgery-billing", "weight-loss-surgery-billing", "insurers-not-paying-er-bills-no-surprises-act",
    "wrong-info-hospital-bill-claim-denied", "tummy-tuck-covered-by-insurance",
)


def _appeals(monkeypatch, on: bool):
    monkeypatch.setattr(config, "APP_APPEALS_ENABLED", on)
    feature_flags.set_mode("appeals", "on" if on else "off")


def _box(slug: str) -> str:
    return GUIDES[slug]["body"].split('<div class="guide-cta-inline">\n    <h3>What BillKarma does</h3>')[1].split("</div>")[0]


@pytest.mark.parametrize("slug", CROSS_LINKED_GUIDES)
def test_denial_guides_get_one_appeals_box_with_no_promises(slug, monkeypatch):
    _appeals(monkeypatch, True)
    assert GUIDES[slug]["body"].count("Check your denial free") == 1  # one "What BillKarma does" box per guide
    box = _box(slug)
    assert "not a law firm" in box and "Check your denial free" in box
    assert not re.search(r"owe|win|chance|success|guarantee", box, re.I)
    page = client.get(f"/guides/{slug}/").text
    assert "Got a denial like this?" in page and "guide_inline_appeal" in page


def test_a_hospital_bill_guide_keeps_the_bill_checker(monkeypatch):
    _appeals(monkeypatch, True)
    assert 'href="/appeals/' not in GUIDES["hospital-payment-plans"]["body"]
    assert "Have a bill like this?" in client.get("/guides/hospital-payment-plans/").text


def test_homepage_offers_the_denial_path_only_while_appeals_is_on(monkeypatch):
    _appeals(monkeypatch, True)
    home = client.get("/").text
    assert "Insurance denied your claim?" in home and "bkTrack('home_appeal_path')" in home and "bkTrack('home_faq_appeal')" in home
    assert "which we don&rsquo;t handle" not in home
    _appeals(monkeypatch, False)
    home = client.get("/").text
    assert 'href="/appeals/' not in home and "home_appeal_path" not in home
    assert "which we don&rsquo;t handle" in home


@pytest.mark.parametrize("codes, expected", [
    (["CO-45", "PR-1", "PR-2"], None),       # discount and cost sharing are not denials
    (["CO-16", "N290"], None),               # paperwork the provider fixes
    (["OA-18"], None),                       # duplicate
    (["CO 50"], "CO-50"),
    (["PR-204"], "PR-204"),
    (["co-197", "N130"], "CO-197"),
])
def test_only_appealable_codes_count_as_a_denial(codes, expected):
    statement = {"line_items": [{"cpt_code": "99285", "charged_amount": 3150.0, "adjustment_codes": ["CO-45"]},
                                {"cpt_code": "74177", "charged_amount": 2480.0, "adjustment_codes": codes}]}
    assert insurance_check.appealable_denial_code(None, statement) == expected


def _bill_with_denial(code: str | None) -> int:
    with get_db() as db:
        bill_id = db.execute("INSERT INTO bills (provider_name, bill_date, total_charged, total_patient_owes) VALUES (?, ?, ?, ?)",
                             ("Sample Regional Medical Center", "2026-11-02", 5630.0, 2480.0)).lastrowid
        db.execute("INSERT INTO line_items (bill_id, cpt_code, description, charged_amount) VALUES (?, ?, ?, ?)",
                   (bill_id, "74177", "CT abdomen and pelvis with contrast", 2480.0))
    insurance_check.record_denial(bill_id, {"line_items": [{"adjustment_codes": [code] if code else []}]})
    return bill_id


def test_results_page_links_a_denied_statement_to_appeals(monkeypatch):
    _appeals(monkeypatch, True)
    page = client.get(f"/results/{_bill_with_denial('CO-50')}").text
    assert "Your insurer denied part of this" in page and 'href="/appeals/start?code=CO-50"' in page
    assert "bkTrack('results_appeal_link'" in page
    plain = client.get(f"/results/{_bill_with_denial('CO-45')}").text
    assert "Your insurer denied part of this" not in plain


def test_results_page_hides_the_denial_link_while_appeals_is_off(monkeypatch):
    _appeals(monkeypatch, False)
    page = client.get(f"/results/{_bill_with_denial('CO-50')}").text
    assert page and "Your insurer denied part of this" not in page


def test_denial_guide_boxes_send_people_to_the_denial_check_not_the_bill_scanner():
    import re
    from guides import get_guide
    for slug in ("how-to-appeal-insurance-denial", "addiction-treatment-billing"):
        body = get_guide(slug)["body"]
        for box in re.findall(r'<div class="guide-cta-inline">(.*?)</div>', body, re.S):
            if "denial" in box.lower():
                assert 'href="/scan' not in box, (slug, box[:80])
    body = get_guide("addiction-treatment-billing")["body"]
    assert "ASAM-based appeal language" not in body and "identify parity violations" not in body


def test_guide_calculator_frames_size_to_their_content():
    from fastapi.testclient import TestClient
    from main import app
    page = TestClient(app).get("/guides/how-to-appeal-insurance-denial/").text
    assert 'iframe[src^="/calculator/embed"]' in page and "ResizeObserver" in page
