"""Appeals in Spanish: /es/apelaciones/, the guide to the English case pages, and eight translated denial guides."""

import json
import re

import pytest

import config
import es_pages
import feature_flags
from db import get_db
from tests.test_appeals import appeals_on, jpeg  # noqa: F401
from tests.test_mobile_routes import mobile_setup  # noqa: F401
from tests.test_web_appeals import browser, web  # noqa: F401  (Stripe, Lob and the reader faked, appeals on)

GUIDE_PATHS = [(f"/guides/{g['en_slug']}/", f"/es/guias/{g['slug']}/") for g in es_pages.APPEAL_GUIDES]


@pytest.fixture
def spanish(web, monkeypatch):  # noqa: F811
    monkeypatch.setattr(config, "ES_PAGES_ENABLED", True)
    monkeypatch.setattr(config, "ES_APPEALS_ENABLED", True)
    return web


def appeals_off(monkeypatch):
    monkeypatch.setattr(config, "APP_APPEALS_ENABLED", False)
    feature_flags.set_mode("appeals", "off")


def alternates(html: str) -> dict:
    return dict(re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', html))


def absolute(path: str) -> str:
    return config.APP_URL.rstrip("/") + path


def test_the_spanish_pages_render_with_their_faq_data(spanish):
    page = browser()
    landing = page.get("/es/apelaciones/")
    assert landing.status_code == 200 and '<html lang="es">' in landing.text
    assert "Apele hoy mismo" in landing.text and "C&oacute;mo funciona" in landing.text and "Precios" in landing.text
    assert "$19.99" in landing.text and "$49" in landing.text and "se escribe en ingl&eacute;s" in landing.text
    faq = json.loads(re.search(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@type": "FAQPage".*?)</script>',
                               landing.text).group(1))
    assert faq["inLanguage"] == "es" and any("bufete de abogados" in q["acceptedAnswer"]["text"] for q in faq["mainEntity"])
    help_page = page.get("/es/apelaciones/su-caso/")
    assert help_page.status_code == 200 and "45 CFR 92.201" in help_page.text and "45 CFR 147.136(e)" in help_page.text
    assert "noindex" in help_page.text
    for _, es_path in GUIDE_PATHS:
        guide = page.get(es_path)
        assert guide.status_code == 200 and '"@type": "FAQPage"' in guide.text, es_path
        assert 'href="/es/apelaciones/"' in guide.text  # the side card sends readers to the Spanish appeals page
    assert page.get("/es/apelaciones", follow_redirects=False).headers["location"] == "/es/apelaciones/"


def test_no_spanish_page_promises_a_win_or_says_the_money_is_not_owed(spanish):
    page = browser()
    for path in ["/es/apelaciones/", "/es/apelaciones/su-caso/"] + [es for _, es in GUIDE_PATHS]:
        text = page.get(path).text.lower()
        assert "no lo debe" not in text and "probabilidad de ganar" not in text, path


def test_each_english_page_and_its_spanish_page_point_at_each_other(spanish):
    page = browser()
    for en_path, es_path in GUIDE_PATHS + [("/appeals/", "/es/apelaciones/")]:
        english, spanish_page = alternates(page.get(en_path).text), alternates(page.get(es_path).text)
        assert english == spanish_page == {"en": absolute(en_path), "es": absolute(es_path), "x-default": absolute(en_path)}, en_path


def test_the_spanish_form_posts_to_the_same_start_and_marks_the_case_spanish(spanish):
    page = browser()
    form = page.get("/es/apelaciones/").text
    assert 'action="/appeals/start"' in form and '<input type="hidden" name="lang" value="es">' in form
    started = page.post("/appeals/start", data={"lang": "es"}, files=[("pages", ("carta.jpg", jpeg(), "image/jpeg"))],
                        follow_redirects=False)
    assert started.status_code == 303
    appeal_id = int(started.headers["location"].rsplit("/", 1)[1])
    with get_db() as db:
        assert db.execute("SELECT lang FROM device_appeals WHERE id = ?", (appeal_id,)).fetchone()["lang"] == "es"
    case_page = page.get(f"/appeals/case/{appeal_id}").text
    assert "En español:" in case_page and 'href="/es/apelaciones/su-caso/"' in case_page
    assert "Your appeal letter" in case_page  # the case page itself stays in English


def test_an_english_upload_gets_no_spanish_note(spanish):
    page = browser()
    started = page.post("/appeals/start", files=[("pages", ("letter.jpg", jpeg(), "image/jpeg"))], follow_redirects=False)
    assert "En español:" not in page.get(started.headers["location"]).text


def test_a_turned_down_spanish_upload_comes_back_in_spanish(spanish):
    page = browser()
    too_many = [("pages", (f"p{n}.jpg", jpeg(), "image/jpeg")) for n in range(config.WEB_APPEAL_MAX_FILES + 1)]
    spanish_reply = page.post("/appeals/start", data={"lang": "es"}, files=too_many)
    assert spanish_reply.status_code == 400 and '<html lang="es">' in spanish_reply.text and "No pudimos leer" in spanish_reply.text
    english_reply = page.post("/appeals/start", files=too_many)
    assert english_reply.status_code == 400 and "Choose between 1 and" in english_reply.text


def test_the_spanish_sitemap_lists_the_appeal_pages(spanish):
    sitemap = browser().get("/sitemap-es.xml").text
    for _, es_path in GUIDE_PATHS + [("", "/es/apelaciones/")]:
        assert f"<loc>{absolute(es_path)}</loc>" in sitemap, es_path
    assert "su-caso" not in sitemap


def test_spanish_nav_and_footer_link_appeals_only_while_they_are_open(spanish, monkeypatch):
    page = browser()
    home = page.get("/es/").text
    assert home.count('href="/es/apelaciones/"') >= 3  # nav, mobile menu, footer
    assert 'href="/es/guias/audiencia-imparcial-medicaid/"' in home
    appeals_off(monkeypatch)
    home = page.get("/es/").text
    assert 'href="/es/apelaciones/"' not in home and 'href="/es/guias/audiencia-imparcial-medicaid/"' in home


def test_with_appeals_off_the_spanish_page_says_soon_and_drops_out_of_search(spanish, monkeypatch):
    appeals_off(monkeypatch)
    page = browser()
    landing = page.get("/es/apelaciones/")
    assert landing.status_code == 200 and "abren pronto" in landing.text and 'action="/appeals/start"' not in landing.text
    assert "noindex" in landing.text and alternates(landing.text) == {}
    assert "es/apelaciones" not in page.get("/sitemap-es.xml").text
    assert "hreflang" not in page.get("/appeals/").text.split("</head>")[0]
    assert alternates(page.get(GUIDE_PATHS[0][1]).text)  # the guides keep their pairs
    reply = page.post("/appeals/start", data={"lang": "es"}, files=[("pages", ("carta.jpg", jpeg(), "image/jpeg"))])
    assert reply.status_code == 503 and "no están disponibles" in reply.text


def test_with_the_spanish_section_off_nothing_spanish_shows(web, monkeypatch):  # noqa: F811
    monkeypatch.setattr(config, "ES_PAGES_ENABLED", False)
    page = browser()
    assert page.get("/es/apelaciones/").status_code == 404
    assert page.get(GUIDE_PATHS[0][1]).status_code == 404
    assert alternates(page.get("/appeals/").text) == {} and alternates(page.get(GUIDE_PATHS[0][0]).text) == {}
    started = page.post("/appeals/start", data={"lang": "es"}, files=[("pages", ("carta.jpg", jpeg(), "image/jpeg"))],
                        follow_redirects=False)
    assert "En español:" not in page.get(started.headers["location"]).text


def test_spanish_appeals_have_their_own_switch_until_reviewed(web, monkeypatch):  # noqa: F811
    """The Spanish home page can be live while the Spanish appeals pages and guides wait for a native speaker's review."""
    monkeypatch.setattr(config, "ES_PAGES_ENABLED", True)
    monkeypatch.setattr(config, "ES_APPEALS_ENABLED", False)
    page = browser()
    assert page.get("/es/").status_code == 200
    assert "/es/apelaciones/" not in page.get("/es/").text
    assert page.get("/es/apelaciones/").status_code == 404
    for _, es_path in GUIDE_PATHS:
        assert page.get(es_path).status_code == 404
    sitemap = page.get("/sitemap-es.xml").text
    assert "/es/apelaciones/" not in sitemap and not any(es_path in sitemap for _, es_path in GUIDE_PATHS)
    assert "/es/apelaciones/" not in page.get("/appeals/").text
