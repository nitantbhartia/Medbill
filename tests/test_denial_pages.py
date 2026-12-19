"""Search pages for insurance denials: /denial-codes/, /insurance-denials/, the two denial tools and the sitemap."""

import re
from datetime import date

import pytest
from fastapi.testclient import TestClient

import appeal_rules
import config
import denial_codes
import insurer_denial_pages
import insurer_stats
from denial_code_data import CODES
from main import app
from tools_denials import run_appeal_deadline, run_denial_code_lookup

client = TestClient(app, follow_redirects=False)
TODAY = date(2026, 12, 18)
CODE_PATHS = [f"/denial-codes/{item['slug']}/" for item in denial_codes.all_pages()]
INSURER_PATHS = [f"/insurance-denials/{item['slug']}/" for item in insurer_denial_pages.all_pages()]
ALL_PATHS = ["/denial-codes/", "/insurance-denials/", *CODE_PATHS, *INSURER_PATHS,
             "/tools/denial-code-lookup/", "/tools/appeal-deadline-calculator/"]
# Promises we never make: odds of winning, "you don't owe this", or acting as a lawyer.
FORBIDDEN = re.compile(r"odds|chance of (winning|success)|likely to win|success rate|win rate|guarantee|you don.t owe|"
                       r"\bour (attorney|lawyer)|legal representative|we represent", re.IGNORECASE)


@pytest.fixture(autouse=True)
def slim_launch_on(monkeypatch):
    """Production runs the slim launch; these pages must not be hidden by it."""
    monkeypatch.setattr(config, "SLIM_LAUNCH", True)


def test_enough_code_and_insurer_pages():
    assert len(CODE_PATHS) >= 40
    assert len(INSURER_PATHS) >= 20


@pytest.mark.parametrize("path", ALL_PATHS)
def test_page_renders_with_seo_tags(path):
    resp = client.get(path)
    assert resp.status_code == 200, path
    assert f'<link rel="canonical" href="{config.APP_URL.rstrip("/")}{path}"/>' in resp.text
    assert '<meta name="description"' in resp.text
    assert '<meta property="og:title"' in resp.text
    assert not FORBIDDEN.search(resp.text), FORBIDDEN.search(resp.text).group(0)


def test_code_page_content_and_appeal_cta():
    resp = client.get("/denial-codes/co-50/")
    assert "CO-50: Not medically necessary" in resp.text
    assert 'href="/appeals/start?code=CO-50"' in resp.text
    assert "Appeal this denial" in resp.text
    assert '"@type": "FAQPage"' in resp.text
    assert "Something you appeal" in resp.text


def test_every_code_page_has_the_appeal_cta():
    for path in CODE_PATHS:
        code = path.split("/")[2].upper()
        assert f'href="/appeals/start?code={code}"' in client.get(path).text, path


def test_provider_fix_code_says_so():
    resp = client.get("/denial-codes/co-16/")
    assert "Usually the provider&#39;s fix" in resp.text or "Usually the provider's fix" in resp.text


def test_codes_match_the_app_categories():
    """Every page's reason is one the app's rules know, so the site and app give the same answer."""
    for number in CODES:
        assert appeal_rules.category_for_code(number) or number == "170", number
        info = denial_codes.page(number)
        assert info["result"] == appeal_rules.result_for(info["category"], "post_service")


def test_unknown_code_is_404():
    assert client.get("/denial-codes/co-999/").status_code == 404
    assert client.get("/denial-codes/not-a-code/").status_code == 404
    assert client.get("/insurance-denials/no-such-insurer/").status_code == 404


def test_other_group_redirects_to_the_code_page():
    resp = client.get("/denial-codes/pr-50/")
    assert resp.status_code == 301
    assert resp.headers["location"] == "/denial-codes/co-50/"


def test_insurer_page_shows_real_numbers_with_source():
    info = insurer_denial_pages.page("oscar")
    rows, year = insurer_stats._rows()
    oscar_rows = [row for row in rows if row["marketplace_brand"] == "Oscar" and float(row["in_network_claims"] or 0) >= insurer_stats.MIN_CLAIMS]
    assert info["claims"] == sum(int(row["in_network_claims"]) for row in oscar_rows)
    resp = client.get("/insurance-denials/oscar/")
    assert f"{info['claims']:,}" in resp.text
    assert insurer_stats.SOURCE in resp.text and insurer_stats.SOURCE_URL in resp.text
    assert f"claims year {year}" in resp.text


def test_insurer_pages_only_for_real_numbers():
    for item in insurer_denial_pages.all_pages():
        assert item["states"]
        assert all(row["claims"] >= insurer_stats.MIN_CLAIMS for row in item["states"])


def test_sitemap_lists_new_pages():
    index = client.get("/sitemap.xml").text
    assert "/sitemap-denials.xml" in index
    sitemap = client.get("/sitemap-denials.xml").text
    for path in ["/denial-codes/", "/insurance-denials/", *CODE_PATHS, *INSURER_PATHS]:
        assert f"<loc>{config.APP_URL.rstrip('/')}{path}</loc>" in sitemap
    tools = client.get("/sitemap-tools.xml").text
    assert "/tools/denial-code-lookup/" in tools and "/tools/appeal-deadline-calculator/" in tools


def test_linked_from_guide_and_tools_index():
    guide = client.get("/guides/eob-denial-codes-explained/").text
    assert 'href="/denial-codes/"' in guide and 'href="/tools/denial-code-lookup/"' in guide
    tools = client.get("/tools/").text
    assert 'href="/denial-codes/"' in tools and 'href="/tools/appeal-deadline-calculator/"' in tools


# --- tools ---

def test_lookup_known_code():
    state, summary, details = run_denial_code_lookup({"code": "co 197"})
    assert state == "appeal"
    assert summary.startswith("CO-197")
    assert details["appeal_url"] == "/appeals/start?code=CO-197"


def test_lookup_keeps_the_group_the_person_typed():
    state, _, details = run_denial_code_lookup({"code": "PR-50"})
    assert state == "appeal" and details["code"] == "PR-50"


def test_lookup_provider_fix_and_unknown():
    assert run_denial_code_lookup({"code": "CO-16"})[0] == "provider_fix"
    assert run_denial_code_lookup({"code": "PR-1"})[0] == "not_a_denial"
    assert run_denial_code_lookup({"code": "ZZ-999"})[0] == "not_found"
    with pytest.raises(ValueError):
        run_denial_code_lookup({"code": ""})


def test_lookup_api_points_cta_at_the_code():
    resp = client.post("/api/tools/denial-code-lookup/run", json={"code": "CO-50"})
    assert resp.status_code == 200
    body = resp.json()
    assert body["cta"]["primary_url"] == "/appeals/start?code=CO-50"
    assert body["cta"]["primary_label"] == "Appeal this denial"
    assert "appeal_url" not in body["details"]


@pytest.mark.parametrize("plan, expected", [
    ("employer", date(2027, 5, 30)),            # 180 days
    ("individual", date(2027, 5, 30)),          # 180 days
    ("medicare_advantage", date(2027, 2, 4)),   # 65 days
    ("medicare", date(2027, 3, 31)),            # 120 days, Original Medicare redetermination
])
def test_deadline_uses_the_app_rule(plan, expected):
    state, summary, details = run_appeal_deadline({"plan_type": plan, "letter_date": "2026-12-01"}, today=TODAY)
    assert state == "open"
    assert expected == appeal_rules.appeal_deadline(plan, date(2026, 12, 1), None)[0]
    assert f"{expected:%B} {expected.day}, {expected.year}" in summary


def test_deadline_medicaid_says_check_the_letter():
    state, _, details = run_appeal_deadline({"plan_type": "medicaid", "letter_date": "2026-12-01"}, today=TODAY)
    assert state == "medicaid"
    assert "vary by state" in details["next_steps"][0]


def test_deadline_passed_and_bad_input():
    assert run_appeal_deadline({"plan_type": "employer", "letter_date": "2025-01-02"}, today=TODAY)[0] == "passed"
    with pytest.raises(ValueError):
        run_appeal_deadline({"plan_type": "employer", "letter_date": "2027-01-02"}, today=TODAY)
    with pytest.raises(ValueError):
        run_appeal_deadline({"plan_type": "space", "letter_date": "2026-12-01"}, today=TODAY)


def test_deadline_api():
    resp = client.post("/api/tools/appeal-deadline-calculator/run", json={"plan_type": "employer", "letter_date": "2026-12-01"})
    assert resp.status_code == 200
    assert resp.json()["cta"]["primary_url"] == "/appeals/start"


def test_co_45_does_not_call_the_write_off_your_share():
    text = client.get("/denial-codes/co-45/").text
    assert "What&#39;s left is your share" not in text and "What's left is your share" not in text
