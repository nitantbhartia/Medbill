"""Member appeal contacts on /insurance-denials/{insurer}/: sourced from the insurer's own site, display only."""

import json
import re
from pathlib import Path
from urllib.parse import urlparse

import pytest
from fastapi.testclient import TestClient

import config
import insurer_appeal_contacts
import insurer_denial_pages
from main import app

client = TestClient(app, follow_redirects=False)
ROOT = Path(__file__).resolve().parent.parent
INSURERS = insurer_appeal_contacts._insurers()
CONTACTS = [(slug, item) for slug, entry in INSURERS.items() for item in entry["contacts"]]
PAGE_SLUGS = {item["slug"] for item in insurer_denial_pages.all_pages()}
LETTER_LINE = "Use the address or fax on your denial letter if it&rsquo;s different. Plans often use different addresses for different products."
PROMISES = re.compile(r"odds|chance of (winning|success)|likely to win|success rate|win rate|guarantee|you don.t owe|will (win|be approved|be overturned)",
                      re.IGNORECASE)


@pytest.fixture(autouse=True)
def slim_launch_on(monkeypatch):
    monkeypatch.setattr(config, "SLIM_LAUNCH", True)


def _official(url: str, domains: list[str]) -> bool:
    parsed = urlparse(url)
    host = parsed.netloc.lower()
    return parsed.scheme == "https" and any(host == domain or host.endswith("." + domain) for domain in domains)


def test_keys_are_insurer_page_slugs():
    assert set(INSURERS) <= PAGE_SLUGS
    assert len(CONTACTS) >= 40


@pytest.mark.parametrize("slug,item", CONTACTS, ids=[f"{slug}-{n}" for n, (slug, _) in enumerate(CONTACTS)])
def test_every_contact_has_an_official_source_and_date(slug, item):
    domains = INSURERS[slug]["domains"]
    assert _official(item["source"], domains), item["source"]
    assert item["source_title"] and item["plan"]
    assert item["checked"] == "2026-12-18"
    assert any(item.get(key) for key in ("mail", "fax", "phone", "portal"))
    if item.get("portal"):
        assert _official(item["portal"], domains), item["portal"]
    for key in ("fax", "phone"):
        for number in re.split(r"\bor\b", item.get(key) or ""):
            digits = re.sub(r"\D", "", number)
            if digits:
                assert len(digits) == 10 or (len(digits) == 11 and digits[0] == "1"), number


def test_notes_are_sourced_on_official_domains_and_promise_nothing():
    for slug, entry in INSURERS.items():
        if entry.get("note_source"):
            assert _official(entry["note_source"], entry["domains"]), slug
        text = json.dumps(entry)
        assert not PROMISES.search(text), (slug, PROMISES.search(text).group(0))


def test_page_with_contacts_shows_them_with_source_and_date():
    resp = client.get("/insurance-denials/molina-healthcare/")
    assert resp.status_code == 200
    item = INSURERS["molina-healthcare"]["contacts"][0]
    assert "How to appeal Molina Healthcare" in resp.text
    assert item["fax"] in resp.text and item["phone"] in resp.text
    assert "P.O. Box 182273" in resp.text
    assert f'href="{item["source"]}"' in resp.text
    assert "checked December 18, 2026" in resp.text
    assert 'data-testid="letter-fallback"' not in resp.text


def test_page_without_contacts_falls_back_to_the_denial_letter():
    missing = sorted(PAGE_SLUGS - {slug for slug, entry in INSURERS.items() if entry["contacts"]})
    assert missing, "expected some insurers without checked contacts"
    for slug in missing:
        resp = client.get(f"/insurance-denials/{slug}/")
        assert resp.status_code == 200, slug
        assert 'data-testid="letter-fallback"' in resp.text, slug
        assert "Check your denial letter" in resp.text
        assert "<dt>Fax</dt>" not in resp.text and "<dt>Mail</dt>" not in resp.text


@pytest.mark.parametrize("slug", sorted(PAGE_SLUGS))
def test_every_insurer_page_has_letter_line_deadlines_and_free_check(slug):
    text = client.get(f"/insurance-denials/{slug}/").text
    assert LETTER_LINE in text
    assert "at least 180 days" in text and "65 days" in text
    assert "section-422.582" in text
    assert 'data-testid="check-denial-free"' in text and 'href="/appeals/"' in text
    insurer = insurer_denial_pages.page(slug)["insurer"]
    assert '"@type": "FAQPage"' in text
    assert json.dumps(f"How do I appeal a {insurer} denial?") in text
    assert not PROMISES.search(text), PROMISES.search(text).group(0)


def test_faq_quotes_an_address_only_when_there_is_one():
    info = insurer_denial_pages.page("molina-healthcare")
    answer = insurer_denial_pages.faqs(info)[1]["a"]
    assert "P.O. Box 182273" in answer and "denial letter" in answer
    ambetter = insurer_denial_pages.faqs(insurer_denial_pages.page("ambetter"))[1]["a"]
    assert "lists this appeals address" not in ambetter  # Ohio and Florida use different addresses


def test_contacts_are_display_only():
    """Nothing that mails or faxes an appeal may read this address book: we send only to what the denial letter says."""
    users = [path.name for path in ROOT.glob("*.py") if "insurer_appeal_contacts" in path.read_text()]
    assert sorted(users) == ["insurer_appeal_contacts.py", "insurer_denial_pages.py"]
