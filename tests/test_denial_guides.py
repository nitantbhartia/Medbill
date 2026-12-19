"""Guides for people holding an insurance denial: each renders, sends readers to /appeals/ and cites sources."""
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
import guide_seo  # noqa: E402
from guides import GUIDES  # noqa: E402
from main import app  # noqa: E402

client = TestClient(app)

DENIAL_GUIDES = (
    "wegovy-zepbound-denied-appeal",
    "mri-ct-scan-denied-insurance-appeal",
    "physical-therapy-visits-denied-limit",
    "residential-mental-health-treatment-denied",
    "ivf-fertility-treatment-denied-appeal",
    "emergency-claim-denied-out-of-network",
    "ambulance-claim-denied-appeal",
    "genetic-testing-denied-appeal",
    "specialty-drug-biologic-denied-appeal",
    "medicare-skilled-nursing-home-health-ending-appeal",
    "not-medically-necessary-denial",
    "experimental-investigational-denial-appeal",
    "claim-denied-no-prior-authorization",
    "out-of-network-claim-denied-appeal",
    "duplicate-claim-denial",
    "coding-error-or-real-denial",
    "timely-filing-denial-co-29",
    "internal-appeal-vs-external-review",
    "urgent-expedited-insurance-appeal-72-hours",
    "medicare-appeal-redetermination-levels",
    "medicare-advantage-denial-appeal",
    "medicaid-denial-fair-hearing",
    "sample-appeal-letter-medical-necessity",
    "sample-appeal-letter-prior-authorization-denial",
    "ask-doctor-for-letter-of-medical-necessity",
    # Named drug and procedure denials
    "aba-therapy-denied-appeal",
    "adhd-medication-prior-authorization-denied",
    "bariatric-surgery-denied-appeal",
    "botox-chronic-migraine-denied-appeal",
    "breast-reduction-denied-appeal",
    "cataract-premium-lens-denied",
    "continuous-glucose-monitor-denied-appeal",
    "cgrp-migraine-drug-denied-appeal",
    "dupixent-denied-appeal",
    "gender-affirming-care-denied-appeal",
    "hearing-aids-denied-insurance",
    "humira-biosimilar-switch-denied",
    "insulin-pump-denied-appeal",
    "knee-hip-replacement-denied-appeal",
    "mounjaro-denied-appeal",
    "off-label-cancer-drug-denied-appeal",
    "pet-scan-denied-appeal",
    "wheelchair-power-mobility-denied-appeal",
    "proton-beam-therapy-denied-appeal",
    "saxenda-denied-appeal",
    "septoplasty-rhinoplasty-denied-appeal",
    "skyrizi-stelara-denied-appeal",
    "sleep-study-cpap-denied-appeal",
    "spinal-fusion-denied-appeal",
    "varicose-vein-treatment-denied-appeal",
)


@pytest.mark.parametrize("slug", DENIAL_GUIDES)
def test_denial_guide_renders_links_to_appeals_and_cites_sources(slug):
    r = client.get(f"/guides/{slug}/")
    assert r.status_code == 200
    assert 'href="/appeals/"' in r.text and "Check your denial free" in r.text
    sources = r.text.split('id="sources"', 1)[1]
    assert re.search(r'<li><a href="https://', sources)
    assert 'id="faq"' in r.text and "{{" not in r.text


@pytest.mark.parametrize("slug", DENIAL_GUIDES)
def test_denial_guide_title_and_description_fit_search_results(slug):
    guide = GUIDES[slug]
    assert len(guide_seo.seo_title(guide)) <= config.SEO_TITLE_MAX_CHARS
    assert len(guide_seo.seo_description(guide)) <= config.SEO_META_MAX_CHARS


def test_denial_guides_are_in_the_index_and_sitemap():
    index = client.get("/guides/").text
    sitemap = client.get("/sitemap-guides.xml").text
    for slug in DENIAL_GUIDES:
        assert f"/guides/{slug}/" in index, slug
        assert f"/guides/{slug}/</loc>" in sitemap, slug


def test_denial_guides_make_no_promises():
    for slug in DENIAL_GUIDES:
        text = " ".join([GUIDES[slug]["body"], str(GUIDES[slug]["faqs"])])
        assert not re.search(r"you (?:don['’]t|do not) owe|don&rsquo;t owe|chance of winning|success rate", text, re.I), slug


def test_denial_guides_send_readers_to_appeals_not_the_bill_checker(monkeypatch):
    import feature_flags
    monkeypatch.setattr(config, "APP_APPEALS_ENABLED", True)
    feature_flags.set_mode("appeals", "on")
    page = client.get("/guides/wegovy-zepbound-denied-appeal/").text
    assert "Got a denial like this?" in page and "Check my denial" in page
    assert 'href="/scan"' not in page.split('id="main"', 1)[-1].split("bk-footer", 1)[0]
    assert "Have a bill like this?" not in page
    bill_guide = client.get("/guides/hospital-payment-plans/")  # an ordinary bill guide keeps the bill checker
    assert bill_guide.status_code == 200 and "Have a bill like this?" in bill_guide.text


def test_denial_guides_fall_back_to_the_bill_checker_while_appeals_is_off(monkeypatch):
    import feature_flags
    monkeypatch.setattr(config, "APP_APPEALS_ENABLED", False)
    feature_flags.set_mode("appeals", "off")
    page = client.get("/guides/wegovy-zepbound-denied-appeal/").text
    assert "Have a bill like this?" in page and "Got a denial like this?" not in page


def test_sample_letters_wrap_instead_of_scrolling_sideways():
    css = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "static/css/site.css")).read()
    rule = re.search(r"main pre \{([^}]*)\}", css).group(1)
    assert "white-space: pre-wrap" in rule
