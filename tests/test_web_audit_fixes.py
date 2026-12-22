"""Fixes from the December 2026 audit of every web page: real nearby hospitals, filters and links that work, only sourced
claims, markup that matches the page, and one page per question for search engines."""

import json
import re

import pytest
from fastapi.testclient import TestClient

import config
import cost_places
import guides
import hospital_seo
import price_list
import quiz
import savings_estimator
import seo_markup
import slim_launch
import tools_engine
from db import get_db
from hospital_seo import upsert_hospital_row
from main import app

client = TestClient(app, follow_redirects=False)
NOINDEX = '<meta name="robots" content="noindex, follow">'
HOUSTON, EL_PASO = (29.76, -95.37), (31.76, -106.44)


def hospital(facility_id, city, state, position, gross=None, name=None, ownership="Proprietary", code="70551"):
    name = name or f"Test Hospital {facility_id}"
    upsert_hospital_row({"facility_id": facility_id, "name": name, "address": "1 Main St", "city": city, "state": state, "zip": "77002",
                         "phone": "(713) 555-0100", "ownership": ownership, "lat": position[0], "lon": position[1]})
    with get_db() as db:
        if gross:
            db.execute("INSERT INTO price_list (facility_id, cpt_code, gross) VALUES (?, ?, ?)", (facility_id, code, gross))
            db.execute("INSERT OR IGNORE INTO price_list_files VALUES (?, 'https://example.org/p.csv', '2026-04-01')", (facility_id,))
        return dict(db.execute("SELECT state_slug, city_slug, slug FROM hospitals WHERE facility_id = ?", (facility_id,)).fetchone())


def typical(scope, value, code="70551"):
    with get_db() as db:
        db.execute("INSERT INTO price_typical VALUES (?, ?, 9, ?, ?, ?, ?)", (scope, code, value / 2, value, value * 2, value / 3))


@pytest.fixture
def texas():
    """Six priced hospitals in Houston and a cheaper one in El Paso, 670 miles away."""
    for n in range(6):
        hospital(f"45100{n}", "Houston", "TX", HOUSTON, gross=1000 + 100 * n)
    hospital("451009", "El Paso", "TX", EL_PASO, gross=50, name="Far Away Hospital")
    typical("US", 3000)
    typical("TX", 4000)


# ── "Near" means near ──

def test_a_city_is_placed_by_its_hospitals_so_a_po_box_zip_does_not_matter(texas):
    with get_db() as db:
        assert not db.execute("SELECT 1 FROM zip_latlon WHERE zip = ?", (cost_places.CITIES["houston"]["zip"],)).fetchone()
    lat, lon = cost_places.city_positions()["houston"]
    assert (round(lat, 2), round(lon, 2)) == HOUSTON
    html = client.get("/costs/mri-brain/houston/").text
    assert "Test Hospital 451000" in html and "Far Away Hospital" not in html
    assert "$1,250" in html and "6 hospitals near Houston" in html  # the middle of 1,000 to 1,500


def test_a_city_with_nothing_near_says_so_instead_of_listing_the_state(texas):
    hospital("451020", "Dallas", "TX", (32.78, -96.8))
    html = client.get("/costs/mri-brain/dallas/").text
    assert "have hospital prices for this procedure within 25 miles of Dallas yet" in html
    assert "Test Hospital 4510" not in html and "Far Away Hospital" not in html


def test_place_pages_repeat_the_price_pages_numbers_and_stay_out_of_search(texas):
    assert "$4,000" in client.get("/costs/mri-brain/texas/").text
    for path in ("/costs/mri-brain/texas/", "/costs/mri-brain/houston/"):
        html = client.get(path).text
        assert NOINDEX in html and "$3,000" in html and "surgeon" not in html, path


def test_cities_and_states_are_ranked_only_from_enough_real_prices(texas, monkeypatch):
    assert [c["slug"] for c in cost_places.cities_ranked("70551")] == ["houston"]  # El Paso has one hospital
    assert client.get("/guides/cheapest-cities-mri-brain-2026/").status_code == 404
    typical("MD", 1500)
    monkeypatch.setattr(config, "STATE_PRICE_MIN_SERVICES", 1)
    html = client.get("/guides/most-expensive-states-healthcare-2026/").text
    assert html.index("1.33×") < html.index("0.50×") and "Texas" in html and "TX TX" not in html and NOINDEX in html


# ── One page per question ──

def test_repeats_of_a_price_page_send_visitors_to_it(texas):
    for path in ("/procedures/mri-brain/", "/procedures/70551/", "/cost/mri-brain/"):
        response = client.get(path)
        assert response.status_code == 301 and response.headers["location"] == "/prices/70551/", path
    assert client.get("/procedures/70551/?zip=77002").headers["location"] == "/prices/70551/?zip=77002#near"
    assert client.get("/procedures/").headers["location"] == "/prices/"


def test_sitemaps_list_no_repeats_and_no_retired_files(texas):
    index = client.get("/sitemap.xml").text
    for retired in ("costs", "cpt-pages", "legacy-cost-pages", "compare", "data-guides", "facilities", "hospital-procedures"):
        assert f"sitemap-{retired}.xml" not in index
    core = client.get("/sitemap-core.xml").text
    assert "/scan</loc>" in core and "/how-we-grade/</loc>" in core and "/shop<" not in core and "/procedures/<" not in core
    assert "/procedures/" not in client.get("/sitemap-procedures.xml").text


def test_topic_pages_with_a_couple_of_guides_stay_out_of_the_sitemap():
    listed = client.get("/sitemap-guides.xml").text
    for category in guides.get_all_categories():
        assert (f"/guides/category/{category['slug']}/<" in listed) == (category["count"] >= config.GUIDE_CATEGORY_MIN_INDEXED)


# ── Hospital lists ──

def test_state_filters_filter():
    hospital("451030", "Austin", "TX", (30.27, -97.74), name="Kindly Hospital", ownership="Voluntary non-profit - Private")
    hospital("451031", "Austin", "TX", (30.27, -97.74), name="Profit Hospital")
    page = client.get("/hospitals/tx/?sort=name&ownership=nonprofit")
    assert page.status_code == 200 and "Kindly Hospital" in page.text and "Profit Hospital" not in page.text and NOINDEX in page.text
    assert "Profit Hospital" in client.get("/hospitals/tx/?sort=name&ownership=for-profit").text
    assert client.get("/hospitals/tx/austin/?sort=name").status_code == 200
    assert client.get("/hospitals/tx/?utm_source=x").headers["location"] == "/hospitals/tx/"


def test_every_page_of_a_state_can_be_indexed_and_is_one_click_from_the_first():
    for n in range(101):
        hospital(f"46{n:04d}", "Austin" if n % 2 else "Waco", "TX", (30.27, -97.74), name=f"Hospital Number {n:03d}")
    first, third = client.get("/hospitals/tx/").text, client.get("/hospitals/tx/?page=3").text
    assert 'href="?page=2"' in first and 'href="?page=3"' in first
    assert 'content="index, follow"' in third and "/hospitals/tx/?page=3\"" in third and "Page 3" in third
    assert "/hospitals/tx/austin/" in first and "/hospitals/tx/waco/" in first


def test_places_we_do_not_have_are_not_found():
    for path in ("/hospitals/zz/", "/hospitals/tx/nocity/", "/surgery-centers/tx/", "/imaging/tx/houston/", "/procedures/99999/"):
        assert client.get(path).status_code == 404, path


def test_a_city_with_one_hospital_is_open_but_not_indexed():
    hospital("451040", "Buda", "TX", (30.08, -97.84))
    alone = client.get("/hospitals/tx/buda/").text
    assert NOINDEX in alone and "1 hospital, with" in alone
    hospital("451041", "Buda", "TX", (30.08, -97.84))
    assert 'content="index, follow"' in client.get("/hospitals/tx/buda/").text


def test_a_hospital_without_prices_can_still_be_indexed():
    page = hospital("451050", "Buda", "TX", (30.08, -97.84))
    assert 'content="index, follow"' in client.get(f"/hospitals/{page['state_slug']}/{page['city_slug']}/{page['slug']}/").text


def test_titles_tell_hospitals_with_long_or_shared_names_apart():
    def title(name, city):
        return hospital_seo._build_page_title({"name": name, "city": city})
    chain = "Encompass Health Rehabilitation Hospital of "
    titles = [title(chain + city, city) for city in ("Dothan", "Gadsden", "Montgomery")]
    titles += [title("Memorial Hospital", city) for city in ("Carthage", "Chester")]
    assert len(set(titles)) == 5 and max(map(len, titles)) <= config.SEO_TITLE_MAX_CHARS
    blurbs = {hospital_seo._build_meta_description({"name": "Memorial Hospital", "city": city}, []) for city in ("Carthage", "Chester")}
    assert len(blurbs) == 2


# ── Links to products that are not sold ──

@pytest.fixture
def slim(monkeypatch):
    monkeypatch.setattr(config, "SLIM_LAUNCH", True)


def test_the_hospital_pages_letter_button_opens_a_letter(slim):
    page = hospital("451060", "Austin", "TX", (30.27, -97.74), name="St. Mary's & Sons Hospital")
    html = client.get(f"/hospitals/{page['state_slug']}/{page['city_slug']}/{page['slug']}/").text
    assert 'href="/charity-care' not in html
    link = re.search(r'href="(/tools/medical-bill-dispute-letter-generator/[^"]+)" class="bk-btn-outline', html)[1].replace("&amp;", "&")
    form = client.get(link).text
    assert '<option value="financial_assistance" selected>' in form and "St. Mary&#39;s &amp; Sons Hospital" in form
    letter = tools_engine._run_dispute_letter_generator({"dispute_type": "financial_assistance", "hospital_name": "X"})[2]["letter"]
    assert "apply for financial assistance" in letter and "pause collection" in letter and "disputed charges" not in letter


def test_guides_link_to_free_pages_only(slim):
    for slug, guide in guides.GUIDES.items():
        hidden = [path for path in re.findall(r'href="(/[^"#?]*)', slim_launch.free_links(guide["body"])) if slim_launch.hidden_kind(path)]
        assert not hidden, (slug, hidden)


def test_a_hidden_link_goes_where_its_words_say(slim):
    def goes(words):
        return re.search(r'href="([^"]*)"', slim_launch.free_links(f'<p><a href="/fight-debt">{words}</a></p>'))[1]
    assert goes("Upload your bill") == "/scan"
    assert goes("debt validation tools") == "/tools/debt-validation-letter-generator/"
    assert goes("help you build an appeal").startswith(("/appeals/", "/tools/insurance-denial"))


def test_with_every_product_on_links_are_left_alone(monkeypatch):
    monkeypatch.setattr(config, "SLIM_LAUNCH", False)
    assert slim_launch.free_page("/charity-care") == "/charity-care"
    assert slim_launch.free_links('<a href="/fight-debt">x</a>') == '<a href="/fight-debt">x</a>'


def test_the_quiz_sells_nothing_that_is_hidden(slim):
    plan = quiz.get_recommendation({"situation": "collections", "amount": "over_10000", "insurance": "uninsured", "timing": "over_90"})
    assert plan["actions"] and not [a for a in plan["actions"] if slim_launch.hidden_kind(a["url"].split("?")[0]) or a["price"] == "$9"]
    hidden = {"url": "/settle-debt", "button": "Generate Settlement Offer", "price": "$9"}
    assert slim_launch.free_action(hidden)["price"] == "Free" and slim_launch.free_action(hidden)["url"].startswith("/tools/")


def test_the_savings_estimate_works_and_suggests_only_open_pages(slim):
    hospital("451070", "Austin", "TX", (30.27, -97.74), name="Kindly Hospital", ownership="Voluntary non-profit - Private")
    estimate = savings_estimator.estimate_savings(4500, "Kindly Hospital", insurance_status="uninsured", income=20000, household_size=3)
    assert estimate["charity_care"]["eligible"]
    urls = [action["url"] for action in estimate["actions"]]
    assert "/tools/hospital-financial-assistance-calculator/" in urls
    assert not [url for url in urls if slim_launch.hidden_kind(url.split("?")[0])]


# ── Guides ──

def test_every_contents_link_has_its_section():
    for slug, guide in guides.GUIDES.items():
        ids = set(re.findall(r'id="([^"]+)"', guide["body"]))
        assert not set(re.findall(r'href="#([^"]+)"', guide["body"])) - ids, slug


def test_guides_show_no_raw_entities_and_lists_leave_out_redirected_ones():
    for slug, guide in guides.GUIDES.items():
        for key in ("title", "meta_description", "category"):
            assert not re.search(r"&[a-z]+;", guide.get(key, "")), (slug, key)
    index = client.get("/guides/").text
    assert not [slug for slug in guides.GUIDE_REDIRECTS if f'href="/guides/{slug}/"' in index]


def test_question_markup_only_for_questions_the_guide_shows():
    guide = {"body": "<h3>Is it free?</h3><p>Yes, it&rsquo;s free.</p><h3>Why?</h3><p>Another answer.</p>",
             "faqs": [{"q": "Is it free?", "a": "Yes, it’s free."}, {"q": "Why?", "a": "Hidden answer."}, {"q": "Not shown?", "a": "No."}]}
    assert seo_markup.visible_faqs(guide) == [{"q": "Is it free?", "a": "Yes, it’s free."}]


def test_step_markup_is_for_steps_not_the_table_of_contents():
    contents = '<nav class="toc"><h2>In this guide</h2><ol><li>One</li><li>Two</li><li>Three</li><li>Four</li></ol></nav>'
    steps = "<h2>2. How to ask</h2><p>Do this:</p><ol><li><strong>Call.</strong> Ask for billing.</li><li>Write.</li><li>Wait.</li></ol>"
    assert seo_markup.howto({"body": contents + "<h2>Facts</h2><ol><li>a</li><li>b</li><li>c</li></ol>"}) is None
    found = seo_markup.howto({"body": contents + steps})
    assert found["name"] == "How to ask" and [s["name"] for s in found["step"]] == ["Call", "Write.", "Wait."]


# ── Markup matches what is on the page ──

def _letters(text):
    return re.sub(r"\W+", "", seo_markup.plain(text)).lower()


@pytest.mark.parametrize("path", ["/scan", "/appeals/", "/rights/texas/", "/chargemaster/", "/costs/mri-brain/houston/", "/costs/mri-brain/texas/",
                                  "/denial-codes/co-50/", "/external-review/texas/", "/guides/category/medical-debt/",
                                  "/guides/what-is-a-medical-bill-audit/", "/guides/ambulance-claim-denied-appeal/"])
def test_marked_up_questions_are_on_the_page_and_crumbs_lead_somewhere(path, texas):
    html = client.get(path).text
    shown = _letters(re.sub(r"<script.*?</script>", "", html[html.index("<main"):], flags=re.S))
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        data = json.loads(block)
        for question in data.get("mainEntity", []) if data.get("@type") == "FAQPage" else []:
            assert _letters(question["name"]) in shown, question["name"]
        for crumb in data.get("itemListElement", []) if data.get("@type") == "BreadcrumbList" else []:
            if crumb.get("item"):
                assert client.get(re.sub(r"^https?://[^/]+", "", crumb["item"])).status_code in (200, 301), crumb


# ── Claims ──

def test_claims_we_cannot_source_are_gone():
    estimate, chargemaster = client.get("/estimate").text, client.get("/chargemaster/").text
    assert "80%" not in estimate and "$1,200" not in estimate and "schaeffer.usc.edu" in estimate
    assert "6,800" not in chargemaster and "Tylenol" not in chargemaster and "75×" not in chargemaster
    source = open(quiz.__file__).read() + open("tools_catalog.py").read()
    assert "80%" not in source and "Over 50% of Americans" not in source


def test_the_grading_minimum_is_the_same_everywhere():
    minimum = f"at least {config.RANKING_MIN_PROCEDURES} "
    assert minimum in client.get("/data/").text and minimum in client.get("/how-we-grade/").text
    assert "at least five" in guides.GUIDES["hospital-billing-grades-explained"]["body"] and config.RANKING_MIN_PROCEDURES == 5


def test_guides_do_not_offer_enrollment_that_has_closed():
    for slug in ("medicare-2027-costs-what-changes", "hospital-leaving-medicare-advantage-network", "medicare-open-enrollment-december-7-deadline"):
        text = json.dumps(guides.GUIDES[slug])
        assert not re.search(r"you have until December 7|can still switch plans until December 7|Until then you can join|by Dec\. 7", text), slug
        assert "March 31" in text, slug


# ── Reading it ──

def test_a_dead_link_shows_a_page_to_people_and_json_to_programs():
    person = client.get("/no-such-page/", headers={"accept": "text/html,application/xhtml+xml"})
    assert person.status_code == 404 and "Page not found" in person.text and "noindex" in person.text
    assert client.get("/no-such-page/").json() == {"detail": "Not Found"}
    assert client.get("/api/no-such/", headers={"accept": "text/html"}).json() == {"detail": "Not Found"}


def test_pages_that_had_no_description_or_name_have_one(texas):
    for path in ("/shop", "/appeals/", "/surgery-centers/", "/imaging/", "/map/", "/chargemaster/", "/estimate"):
        html = client.get(path).text
        assert re.search(r'<meta name="description" content="[^"]{40,}">', html), path
        assert not re.search(r"<title>\s*BillKarma\s*</title>", html), path


def test_price_pages_link_only_to_prices_that_exist(texas):
    related = price_list.for_procedure("70551")["related"]
    assert related == []  # no other scan has a typical price here


def test_glossary_prints_punctuation_not_entities():
    assert not re.search(r"&amp;[a-z]+;", client.get("/glossary/").text)


def test_phone_tables_script_is_on_every_page():
    assert "/static/js/tables.js" in client.get("/").text
