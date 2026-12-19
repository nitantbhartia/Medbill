"""State external review pages: /external-review/ and one page per state, their data and the sitemap."""

import re

import pytest
from fastapi.testclient import TestClient

import config
import state_external_review
from main import app
from state_rights import STATE_NAMES

client = TestClient(app, follow_redirects=False)
STATES = state_external_review.all_states()
STATE_PATHS = [f"/external-review/{item['slug']}/" for item in STATES]
# Promises we never make: odds of winning, "you don't owe this", or acting as a lawyer.
FORBIDDEN = re.compile(r"odds|chance of (winning|success)|likely to win|success rate|win rate|guarantee|you don.t owe|"
                       r"\bour (attorney|lawyer)|legal representative|we represent", re.IGNORECASE)


@pytest.fixture(autouse=True)
def slim_launch_on(monkeypatch):
    """Production runs the slim launch; these pages must not be hidden by it."""
    monkeypatch.setattr(config, "SLIM_LAUNCH", True)


def test_every_state_and_dc_has_data():
    assert {item["code"] for item in STATES} == set(STATE_NAMES)
    assert len(STATES) == 51


@pytest.mark.parametrize("path", ["/external-review/", *STATE_PATHS])
def test_page_renders_without_promises(path):
    resp = client.get(path)
    assert resp.status_code == 200, path
    assert f'<link rel="canonical" href="{config.APP_URL.rstrip("/")}{path}"/>' in resp.text
    assert 'href="/appeals/"' in resp.text
    assert not FORBIDDEN.search(resp.text), FORBIDDEN.search(resp.text).group(0)


@pytest.mark.parametrize("path", STATE_PATHS)
def test_state_page_names_official_sources_and_checked_date(path):
    text = client.get(path).text
    assert state_external_review.CMS_STATUS_URL in text
    assert "Checked 2026-12-18" in text
    assert "/guides/medicaid-denial-fair-hearing/" in text
    assert "/guides/medicare-appeal-redetermination-levels/" in text


def test_every_confirmed_fact_has_a_source_url():
    for row in state_external_review._rows().values():
        for key in ("who", "deadline", "expedited", "standard", "fee"):
            if row[key] is not None:
                assert row["sources"][key].startswith("https://"), (row["state"], key)


def test_unconfirmed_facts_show_the_federal_default_and_who_to_check_with():
    info = state_external_review.page("tennessee")
    assert not info["confirmed"]
    deadline = info["facts"][0]
    assert not deadline["confirmed"]
    assert "4 months" in deadline["value"]
    assert "check with the Tennessee Department of Commerce and Insurance" in deadline["check"]
    assert "check with the Tennessee Department of Commerce and Insurance" in client.get("/external-review/tennessee/").text


def test_state_specific_facts():
    maine = state_external_review.page("maine")
    assert maine["deadline"] == "12 months" and maine["longer"]
    assert state_external_review.page("florida")["federal"]
    assert not state_external_review.page("new-york")["federal"]
    texas = client.get("/external-review/texas/").text
    assert "888-866-6205" in texas
    assert "/insurance-denials/" in texas


def test_unknown_state_is_404():
    assert client.get("/external-review/atlantis/").status_code == 404


def test_sitemap_lists_every_page():
    assert "/sitemap-external-review.xml" in client.get("/sitemap.xml").text
    xml = client.get("/sitemap-external-review.xml").text
    for path in ["/external-review/", *STATE_PATHS]:
        assert f"{config.APP_URL.rstrip('/')}{path}<" in xml


def test_linked_from_rights_and_the_guide():
    assert 'href="/external-review/"' in client.get("/rights/").text
    assert 'href="/external-review/"' in client.get("/guides/internal-appeal-vs-external-review/").text
