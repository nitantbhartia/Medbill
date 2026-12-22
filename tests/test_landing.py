import re

from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def _home() -> str:
    return re.sub(r"\s+", " ", client.get("/").text)


def test_landing_leads_with_the_free_check_and_says_what_costs_money():
    text = _home()
    assert "Is your hospital bill wrong?" in text and "Find out free." in text
    assert 'href="/scan"' in text
    assert '<span class="bk-flow-price">$19.99</span> <h3>We write it</h3>' in text
    assert "You pay nothing" in text
    for stale in ("we dispute it for you", "Bills under $1,000", "Full refund", "household", "Household"):
        assert stale not in text


def test_landing_offers_mailing_only_when_it_is_switched_on(monkeypatch):
    import config
    monkeypatch.setattr(config, "MAIL_LETTERS_ENABLED", True)
    assert "+$14.99" in _home() and "Certified Mail" in _home()
    monkeypatch.setattr(config, "MAIL_LETTERS_ENABLED", False)
    assert "$14.99" not in _home() and "You send it" in _home()


def test_landing_promises_no_reduction_and_no_legal_help():
    text = _home()
    assert "we can&rsquo;t promise it" in text and "not a law firm" in text


def test_landing_shows_typical_prices_for_people_without_a_bill(monkeypatch):
    import price_list
    monkeypatch.setattr(price_list, "typical_prices", lambda names: [{"code": "45378", "name": "Colonoscopy", "typical": 3228.0}])
    text = _home()
    assert 'href="/prices/45378/"' in text and "$3,228" in text
    monkeypatch.setattr(price_list, "typical_prices", lambda names: [])
    assert "Typical US list prices" not in _home() and 'id="hospital-search"' in _home()


def test_search_console_tag_renders_only_when_configured(monkeypatch):
    import config
    assert "google-site-verification" not in client.get("/").text
    monkeypatch.setattr(config, "GOOGLE_SITE_VERIFICATION", "abc123")
    assert '<meta name="google-site-verification" content="abc123">' in client.get("/").text


def test_landing_hero_upload_posts_to_the_scan_api_and_falls_back_to_the_scan_page():
    text = client.get("/").text
    assert 'id="bill-file"' in text and "fetch('/api/scan'" in text
    assert '<a href="/scan" class="bk-btn" id="bill-pick">' in text


def test_results_page_explains_in_spanish_that_the_letter_is_english(monkeypatch):
    import config
    from analyzer import analyze_bill, save_bill_and_findings
    from tests.conftest import SAMPLE_BILL

    bill_id = save_bill_and_findings(None, SAMPLE_BILL, analyze_bill(SAMPLE_BILL, "33021"), "33021")
    monkeypatch.setattr(config, "SLIM_LAUNCH", True)
    monkeypatch.setattr(config, "ES_PAGES_ENABLED", True)
    html = client.get(f"/results/{bill_id}").text
    assert "la carta de disputa está escrita en inglés" in html
    assert "En español:" in html
    monkeypatch.setattr(config, "ES_PAGES_ENABLED", False)
    assert "la carta de disputa está escrita en inglés" not in client.get(f"/results/{bill_id}").text


def test_landing_character_is_decoration_only():
    text = _home()
    assert text.count('class="bk-buddy"') == 1 and '<svg class="bk-buddy" width="104" height="110" viewBox="30 40 170 180" aria-hidden="true"' in text


def test_landing_links_to_help_that_exists():
    section = client.get("/").text.split('id="help"')[1].split("</section>")[0]
    links = re.findall(r'href="([^"]+)"', section)
    assert len(links) == 9
    for link in links:
        assert client.get(link, follow_redirects=False).status_code == 200, link
