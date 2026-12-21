import re

from fastapi.testclient import TestClient

import config
import es_pages
from main import app


def _links(html):
    return set(re.findall(r'href="(/es/guias/[^"]+)"', html))


def test_no_spanish_page_links_to_a_hidden_appeal_guide(monkeypatch):
    monkeypatch.setattr(config, "ES_APPEALS_ENABLED", False)
    monkeypatch.setattr(config, "ES_PAGES_ENABLED", True)
    hidden = {f"/es/guias/{slug}/" for slug in es_pages.APPEAL_GUIDE_SLUGS}
    client = TestClient(app)
    for slug, guide in es_pages.GUIDES_BY_SLUG.items():
        if slug in es_pages.APPEAL_GUIDE_SLUGS:
            continue
        page = client.get(f"/es/guias/{slug}/")
        assert page.status_code == 200, slug
        assert not (_links(page.text) & hidden), slug
    assert not (_links(client.get("/es/").text) & hidden)


def test_the_links_come_back_when_the_guides_are_on(monkeypatch):
    monkeypatch.setattr(config, "ES_APPEALS_ENABLED", True)
    html = '<a href="/es/guias/apelacion-urgente-seguro-medico/">apelación urgente</a>'
    assert es_pages.without_hidden_links(html) == html
