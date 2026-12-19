"""The partner channel: the denial-check widget, the /partners/ page and its snippet, the flyer, and per-partner counts."""

import html

import pytest
from fastapi.testclient import TestClient

import config
import main
import partner_routes
from db import get_db
from referrals import partner_appeal_counts, valid_partner_ref
from tests.test_appeals import appeals_on, jpeg  # noqa: F401

START = "https://billkarma.app/appeals/start"


@pytest.fixture(autouse=True)
def production_like(monkeypatch):
    monkeypatch.setattr(config, "SLIM_LAUNCH", True)
    monkeypatch.setattr(config, "APP_URL", "https://billkarma.app")
    monkeypatch.setattr(config, "DEBUG", True)  # the test client talks plain http


def browser() -> TestClient:
    return TestClient(main.app, base_url="http://testserver")


def test_the_widget_can_be_framed_anywhere_and_sets_no_cookies_or_analytics():
    response = browser().get("/embed/denial-check?ref=ms-support-network")
    assert response.status_code == 200
    assert "frame-ancestors *" in response.headers["content-security-policy"]
    assert "x-frame-options" not in response.headers
    assert "set-cookie" not in response.headers
    assert "googletagmanager" not in response.text and "gtag(" not in response.text
    assert "<script" not in response.text and "fonts.googleapis" not in response.text
    assert 'type="file"' not in response.text  # nothing is uploaded inside someone else's page
    with get_db() as db:
        assert db.execute("SELECT COUNT(*) AS n FROM traffic_landings").fetchone()["n"] == 0


def test_the_widget_links_carry_the_partner_code_and_open_a_new_tab():
    page = browser().get("/embed/denial-check?ref=MS-Support-Network").text
    assert f'<form action="{START}" method="get" target="_blank"' in page
    assert 'name="code"' in page and 'placeholder="For example CO-50"' in page
    assert '<input type="hidden" name="ref" value="ms-support-network">' in page
    assert f'href="{START}?ref=ms-support-network" target="_blank" rel="noopener">My insurer denied my claim</a>' in page


def test_a_bad_code_is_left_off_the_widget_links():
    page = browser().get('/embed/denial-check?ref="><script>alert(1)</script>').text
    assert 'name="ref"' not in page and "alert(1)" not in page
    assert f'href="{START}" target="_blank"' in page


def test_widget_themes_and_compact_size():
    dark = browser().get("/embed/denial-check?theme=dark&size=compact").text
    assert "--bg: #111827" in dark and '<body class="compact">' in dark
    auto = browser().get("/embed/denial-check?theme=auto").text
    assert "prefers-color-scheme: dark" in auto
    odd = browser().get("/embed/denial-check?theme=neon&size=huge").text
    assert "--bg: #111827" not in odd and '<body class="">' in odd


@pytest.mark.parametrize("raw, expected", [
    ("ms-support-network", "ms-support-network"), ("  Riverside-Clinic ", "riverside-clinic"), ("ab", "ab"), ("a" * 40, "a" * 40),
    ("x", None), ("a" * 41, None), ("ms_society", None), ("ms society", None), ("ms.org", None), ("", None), (None, None),
])
def test_partner_code_validation(raw, expected):
    assert valid_partner_ref(raw) == expected


def test_a_web_appeal_records_the_partner_code_and_nothing_else(appeals_on):  # noqa: F811
    page = browser()
    assert page.get("/appeals/start?code=CO-50&ref=ms-support-network").status_code == 200  # the widget's link, in a new tab
    response = page.post("/appeals/start", files=[("pages", ("letter.jpg", jpeg(), "image/jpeg"))], follow_redirects=False)
    assert response.status_code == 303, response.text
    appeal_id = int(response.headers["location"].rsplit("/", 1)[1])
    with get_db() as db:
        row = db.execute("SELECT referral_code FROM device_appeals WHERE id = ?", (appeal_id,)).fetchone()
    assert row["referral_code"] == "ms-support-network"
    assert partner_appeal_counts() == [{"referral_code": "ms-support-network", "appeals": 1, "bought": 0}]


def test_a_web_appeal_without_a_partner_has_no_code(appeals_on):  # noqa: F811
    page = browser()
    page.get("/appeals/start?ref=x")  # a one-letter traffic source is not a partner
    response = page.post("/appeals/start", files=[("pages", ("letter.jpg", jpeg(), "image/jpeg"))], follow_redirects=False)
    assert response.status_code == 303
    with get_db() as db:
        assert db.execute("SELECT referral_code FROM device_appeals").fetchone()["referral_code"] is None
    assert partner_appeal_counts() == []


def test_ops_partners_shows_denial_checks_per_code(monkeypatch, appeals_on):  # noqa: F811
    page = browser()
    page.get("/appeals/start?ref=riverside-clinic")
    page.post("/appeals/start", files=[("pages", ("letter.jpg", jpeg(), "image/jpeg"))], follow_redirects=False)
    monkeypatch.setattr(config, "ADMIN_API_TOKEN", "ops-secret")
    ops = browser().get("/ops/partners", headers={"x-admin-token": "ops-secret"})
    assert ops.status_code == 200 and "Denial checks per partner code" in ops.text
    assert '<td class="bk-mono">riverside-clinic</td><td style="text-align: right">1</td>' in ops.text
    assert browser().get("/ops/partners").status_code == 403


def test_the_partner_page_renders_with_a_snippet_for_the_code():
    response = browser().get("/partners/?org=ms-support-network&theme=dark&size=compact")
    assert response.status_code == 200
    page = html.unescape(response.text)
    assert "Help your members appeal insurance denials" in page
    assert partner_routes.embed_snippet("ms-support-network", "dark", "compact") in page
    assert 'src="https://billkarma.app/embed/denial-check?ref=ms-support-network&theme=dark&size=compact"' in page
    assert f'value="{START}?ref=ms-support-network"' in page
    assert "/partners/flyer?org=ms-support-network" in page
    assert f"mailto:{config.PARTNER_CONTACT_EMAIL}" in page
    assert "don’t keep names" in page and "delete our copy of the denial pages" in page
    assert "set-cookie" not in response.headers  # trying codes here doesn't count as the partner's own visitor


def test_the_partner_page_without_a_code_shows_the_example_and_flags_a_bad_one():
    plain = html.unescape(browser().get("/partners/").text)
    assert "embed/denial-check?ref=your-org" in plain and "won’t work" not in plain
    bad = html.unescape(browser().get("/partners/?org=Bad Code!").text)
    assert "That code won’t work" in bad and "ref=your-org" in bad


def test_the_flyer_prints_the_partner_link():
    response = browser().get("/partners/flyer?org=riverside-clinic")
    assert response.status_code == 200
    assert "billkarma.app/appeals/start?ref=riverside-clinic" in response.text
    assert 'content="noindex, nofollow"' in response.text
