import os
import sys
from unittest.mock import MagicMock

sys.modules.setdefault("google", MagicMock())
sys.modules.setdefault("google.genai", MagicMock())
sys.modules.setdefault("google.genai.types", MagicMock())
os.environ["DB_PATH"] = ":memory:"

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

import config  # noqa: E402
import guide_seo  # noqa: E402
from guides import GUIDES  # noqa: E402
from main import app  # noqa: E402

client = TestClient(app)

NEW_GUIDES = (
    "insurers-not-paying-er-bills-no-surprises-act",
    "medicaid-work-requirements-hospital-bills",
    "hospital-leaving-medicare-advantage-network",
    "uninsured-hospital-price-limits-refunds",
    "medicare-2027-costs-what-changes",
    "going-uninsured-2027-hospital-bills",
    "medicare-wiser-prior-authorization",
    "new-medical-debt-laws-2026",
    "ai-insurance-claim-denials-appeal",
    "site-neutral-facility-fees-2026",
    "billkarma-vs-goodbill-medical-bills",
    "upcoding-unbundling-hospital-bills",
    "hospital-revenue-codes-explained",
    "multiple-bills-one-hospital-visit",
    "hospital-did-not-bill-insurance",
    "pay-hospital-bill-while-disputing",
    "medical-credit-cards-hospital-bills",
    "er-level-5-charge-99285",
    "trauma-activation-fee",
    "medical-identity-theft-bills",
    "financial-assistance-after-paying-hospital-bill",
    "hospital-bill-higher-than-estimate",
    "medicare-summary-notice-vs-hospital-bill",
    "college-student-hospital-bill",
    "critical-care-charge-99291",
    "er-bill-out-of-state-traveling",
    "er-transfer-two-hospital-bills",
    "er-visit-denied-not-emergency",
    "hospital-bill-interest-late-fees",
    "hospital-bill-medicaid-pending",
    "hospital-credit-balance-refund",
    "hospital-room-and-board-charges",
    "hospital-supply-charges-0270",
    "insurance-canceled-retroactively-hospital-bill",
    "iv-infusion-charges-er-bill",
    "j-codes-hospital-drug-charges",
    "leaving-hospital-against-medical-advice-bill",
    "left-er-without-being-seen-bill",
    "operating-room-time-charges",
    "sexual-assault-exam-hospital-bill",
    "two-charges-one-xray-scan",
    "ub-04-claim-form-hospital-bill",
    "ai-chatbot-read-hospital-bill",
    "big-hospital-bill-first-48-hours",
    "caregiver-managing-parents-hospital-bills",
    "contractual-adjustment-hospital-bill",
    "crowdfunding-hospital-bill",
    "emergency-medicaid-immigrants-hospital-bills",
    "eob-denial-codes-explained",
    "er-visit-billing-checklist",
    "hospital-bill-myths",
    "hospital-billing-email-templates",
    "hospital-or-insurer-who-to-call",
    "how-a-hospital-bill-is-made",
    "language-help-hospital-bill",
    "letter-of-medical-necessity",
    "mental-health-crisis-er-bill",
    "questions-before-surgery-cost",
    "sent-out-lab-test-bill",
    "track-hospital-bills-one-stay",
    "wrong-info-hospital-bill-claim-denied",
    "anatomy-of-an-er-bill",
    "bronze-catastrophic-plans-hsa",
    "deductible-reset-january-hospital-bill",
    "er-doctor-bill-staffing-company",
    "flu-covid-rsv-test-charges",
    "fsa-deadline-use-it-or-lose-it",
    "health-care-sharing-ministry-hospital-bills",
    "hsa-fsa-limits-2027",
    "marketplace-grace-period-unpaid-premium-claims",
    "medicaid-retroactive-coverage-2027",
    "medical-bill-text-message-real-or-fake",
    "medicare-advantage-open-enrollment-january-march",
    "medicare-general-enrollment-period-part-b",
    "medicare-open-enrollment-december-7-deadline",
    "missed-open-enrollment-health-insurance-options",
    "new-insurance-january-hospital-billed-old-plan",
    "no-surprises-act-arbitration-patients",
    "out-of-pocket-maximum-2027",
    "pediatrix-bill-newborn-nicu",
    "premium-tax-credit-repayment-2026",
    "year-end-medical-bill-checklist",
    "ai-medical-coding-higher-hospital-bills",
    "am-i-responsible-for-spouses-medical-bills",
    "ambulance-billing-company-bill",
    "annual-physical-billed-as-office-visit",
    "are-vaccines-free-insurance-2027",
    "can-hospital-put-lien-on-your-house",
    "charged-for-mychart-message",
    "cobra-60-day-election-er-bill",
    "crime-victim-compensation-hospital-bill",
    "cruise-ship-medical-bill",
    "dont-pay-hospital-bill-viral-advice",
    "er-hallway-bed-boarding-charges",
    "facility-fee-laws-by-state",
    "health-care-extenders-improvement-act-hospital-bills",
    "hospital-asking-for-payment-before-surgery",
    "hospital-at-home-bill",
    "hospital-changed-inpatient-to-observation-appeal",
    "hospital-closed-who-do-i-pay",
    "hospital-insurer-contract-ending-january-1-2027",
    "hospital-raised-bill-after-dispute",
    "hospitalist-bill-separate-from-hospital",
    "hospitals-required-to-screen-for-financial-assistance",
    "how-long-does-prior-authorization-take",
    "immigrants-marketplace-tax-credit-2027",
    "insurance-downcoded-claim-what-you-owe",
    "is-forgiven-medical-debt-taxable",
    "marketplace-plan-auto-renewed-2027",
    "massachusetts-medical-debt-credit-reports-2027",
    "medicaid-asset-limits-by-state",
    "medicaid-renewal-every-six-months-2027",
    "medical-data-breach-letter-what-to-do",
    "medicare-advantage-plan-ending-medigap-guaranteed-issue",
    "medicare-glp-1-bridge-50-copay",
    "medicare-hospital-drug-costs-340b-2027",
    "medicare-hospital-outpatient-scan-cost-2027",
    "medicare-inpatient-only-list-surgery-outpatient",
    "medicare-office-visit-and-procedure-same-day-2027",
    "medicare-skin-substitute-charges-summary-notice",
    "natera-genetic-test-bill",
    "one-surgery-billed-as-two",
    "psma-pet-scan-cost",
    "rabies-shots-er-bill",
    "radiology-bill-from-company-you-dont-know",
    "ski-accident-medical-bills",
    "telehealth-visit-cost-more-than-advertised",
    "turning-26-health-insurance-hospital-bill",
    "undue-medical-debt-letter-real",
    "use-cash-price-instead-of-insurance",
    "who-is-this-medical-bill-from",
    "zynex-tens-unit-supplies-bill",
    "can-medical-debt-take-tax-refund",
    "copay-card-not-counting-toward-deductible",
    "direct-primary-care-hsa-2026-rules",
    "doctor-charging-for-fmla-disability-forms",
    "er-stitches-cost",
    "form-1095-a-missing-or-wrong",
    "fracture-care-billed-as-surgery",
    "full-body-mri-cost",
    "insurance-stopped-covering-medication-january-2027",
    "mammogram-callback-diagnostic-bill",
    "medicare-prescription-payment-plan-2027",
    "newborn-insurance-birthday-rule",
    "no-show-fee-doctor-missed-appointment",
    "saw-nurse-practitioner-billed-as-doctor",
    "trumprx-count-toward-deductible",
)


@pytest.mark.parametrize("slug", NEW_GUIDES)
def test_new_guide_renders_with_sources_faq_and_no_leftover_braces(slug):
    r = client.get(f"/guides/{slug}/")
    assert r.status_code == 200
    assert 'id="sources"' in r.text
    assert 'id="faq"' in r.text
    assert "{{" not in r.text and "{_embed" not in r.text


@pytest.mark.parametrize("slug", NEW_GUIDES)
def test_new_guide_title_and_description_fit_search_results(slug):
    guide = GUIDES[slug]
    assert len(guide_seo.seo_title(guide)) <= config.SEO_TITLE_MAX_CHARS
    assert len(guide_seo.seo_description(guide)) <= config.SEO_META_MAX_CHARS


def test_comparison_pages_link_to_each_other():
    resolve = client.get("/guides/billkarma-vs-resolve-medical-bills/").text
    assert "/guides/billkarma-vs-goodbill-medical-bills/" in resolve


def test_goodbill_page_states_verified_terms():
    html = client.get("/guides/billkarma-vs-goodbill-medical-bills/").text
    assert "20% of savings" in html
    assert "$1,000" in html
    assert "help.goodbill.com" in html


def test_guides_sitemap_lastmod_uses_the_review_date():
    guide = GUIDES["cobra-insurance-billing-guide"]
    assert guide["reviewed_on"] > guide["published"]
    xml = client.get("/sitemap-guides.xml").text
    assert f"/guides/cobra-insurance-billing-guide/</loc><lastmod>{guide['reviewed_on']}</lastmod>" in xml
