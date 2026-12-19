"""The 2026 Insurer Denial Report: every number traces back to data/published/insurer_denials.csv."""

import csv
import io
import json
import re
import xml.dom.minidom

import pytest
from fastapi.testclient import TestClient

import config
import insurer_report
import insurer_stats
from main import app
from tests.test_denial_pages import FORBIDDEN

client = TestClient(app, follow_redirects=False)
PATH = insurer_report.PATH
YEAR = config.INSURER_REPORT_YEAR


@pytest.fixture(autouse=True)
def slim_launch_on(monkeypatch):
    """Production runs the slim launch; the report must not be hidden by it."""
    monkeypatch.setattr(config, "SLIM_LAUNCH", True)


def _raw_rows(year: int) -> list[dict]:
    with insurer_stats.DENIALS.open(newline="") as handle:
        return [row for row in csv.DictReader(handle) if row["year"] == str(year)]


def _brand_rates(year: int) -> dict[str, tuple[int, float]]:
    """Each brand's pooled claims and denial rate, straight from the CSV, using rows that have a published rate."""
    totals: dict[str, list[int]] = {}
    for row in _raw_rows(year):
        if not row["in_network_denial_rate"]:
            continue
        brand = totals.setdefault(row["marketplace_brand"], [0, 0])
        brand[0] += int(row["in_network_claims"])
        brand[1] += int(row["in_network_denied"])
    return {name: (claims, denied / claims) for name, (claims, denied) in totals.items()}


def test_page_renders_with_seo_tags_and_schema():
    resp = client.get(PATH)
    assert resp.status_code == 200
    assert f'<link rel="canonical" href="{config.APP_URL.rstrip("/")}{PATH}"/>' in resp.text
    assert '<meta property="og:image" content="' + config.APP_URL.rstrip("/") + insurer_report.SHARE_IMAGES["summary"] in resp.text
    blocks = [json.loads(block) for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', resp.text, re.S)]
    by_type = {block.get("@type"): block for block in blocks}
    assert by_type["Article"]["datePublished"] == config.INSURER_REPORT_PUBLISHED
    dataset = by_type["Dataset"]
    assert dataset["license"] == "https://creativecommons.org/licenses/by/4.0/"
    assert [item["contentUrl"].rsplit("/", 1)[1] for item in dataset["distribution"]] == list(insurer_report.CSV_FILES.values())


def test_no_outcome_promises():
    for path in (PATH, insurer_report.SHARE_IMAGES["summary"], insurer_report.SHARE_IMAGES["insurers"]):
        text = client.get(path).text
        assert not FORBIDDEN.search(text), (path, FORBIDDEN.search(text).group(0))


def test_national_numbers_match_the_csv():
    rows = _raw_rows(YEAR)
    claims = sum(int(row["in_network_claims"] or 0) for row in rows)
    denied = sum(int(row["in_network_denied"] or 0) for row in rows)
    appealed = sum(int(row["internal_appeals_filed"] or 0) for row in rows)
    overturned = sum(int(row["internal_appeals_overturned"] or 0) for row in rows)
    found = insurer_report.findings()
    assert found["national"] == insurer_stats.national_for(YEAR)
    assert (found["national"]["claims"], found["national"]["denied"]) == (claims, denied)
    text = client.get(PATH).text
    assert f"{denied / claims:.1%} of in-network claims were denied" in text
    assert f"{denied:,} of {claims:,}" in text
    assert f"About {appealed / denied * 1000:.0f} in every 1,000 denied claims were appealed" in text
    assert f"{overturned / appealed:.1%} of them were overturned" in text
    prior = _raw_rows(config.INSURER_REPORT_PRIOR_YEAR)
    prior_rate = sum(int(r["in_network_denied"] or 0) for r in prior) / sum(int(r["in_network_claims"] or 0) for r in prior)
    assert f"when the rate was {prior_rate:.1%}" in text


def test_highest_and_lowest_insurers_match_the_csv():
    eligible = {name: rate for name, (claims, rate) in _brand_rates(YEAR).items() if claims >= config.INSURER_REPORT_MIN_CLAIMS}
    found = insurer_report.findings()
    assert found["ranked_insurers"] == len(eligible)
    assert {item["name"] for item in found["highest"]} == {n for n, r in eligible.items() if round(r * 100, 1) == round(max(eligible.values()) * 100, 1)}
    assert {item["name"] for item in found["lowest"]} == {n for n, r in eligible.items() if round(r * 100, 1) == round(min(eligible.values()) * 100, 1)}
    text = client.get(PATH).text
    assert f"{found['highest'][0]['name']} reported the highest denial rate, {found['highest'][0]['denial_rate']:.1%}" in text


def test_states_add_up_to_the_insurer_table():
    insurers, states = insurer_report.insurers(), insurer_report.states()
    assert sum(item["claims"] for item in insurers) == sum(item["claims"] for item in states)
    assert sum(item["denied"] for item in insurers) == sum(item["denied"] for item in states)
    text = client.get(PATH).text
    top, bottom = insurer_report.findings()["highest_states"][0], insurer_report.findings()["lowest_states"][0]
    assert f"By state, {top['name']} had the highest rate, {top['denial_rate']:.1%}" in text
    assert f"{bottom['name']} the lowest, {bottom['denial_rate']:.1%}" in text


def test_withheld_rate_stays_out_of_the_tables():
    withheld = [row for row in _raw_rows(YEAR) if row["in_network_claims"] and int(row["in_network_claims"]) >= insurer_stats.MIN_CLAIMS
                and row["in_network_denied"] and not row["in_network_denial_rate"]]
    assert withheld, "the data file withholds at least one rate; update this test if that changes"
    names = {item["name"] for item in insurer_report.insurers()}
    for row in withheld:
        assert row["marketplace_brand"] not in names
    assert client.get("/insurance-denials/capital-health-plan/").status_code == 404


def test_equal_printed_rates_share_a_rank():
    items = [{"name": name, "denial_rate": rate, "ranked": ranked, "rank": None}
             for name, rate, ranked in [("A", 0.2041, True), ("B", 0.2039, True), ("C", 0.15, True), ("D", 0.40, False)]]
    ranked = insurer_report._rank(items)
    assert [(item["name"], item["rank"]) for item in ranked] == [("A", 1), ("B", 1), ("C", 3), ("D", None)]


@pytest.mark.parametrize("table", ["insurers", "states"])
def test_csv_downloads_with_the_table_rows(table):
    filename = insurer_report.CSV_FILES[table]
    resp = client.get(f"{PATH}{filename}")
    assert resp.status_code == 200
    assert resp.headers["content-type"].startswith("text/csv")
    assert filename in resp.headers["content-disposition"]
    rows = list(csv.DictReader(io.StringIO(resp.text)))
    items = insurer_report.insurers() if table == "insurers" else insurer_report.states()
    assert len(rows) == len(items)
    key = "insurer" if table == "insurers" else "state_name"
    for row, item in zip(rows, items):
        assert row[key] == item["name"]
        assert row[f"denial_rate_pct_{YEAR}"] == f"{item['denial_rate'] * 100:.1f}"
        assert int(row[f"in_network_claims_{YEAR}"]) == item["claims"]
        assert row["rank"] == (str(item["rank"]) if item["rank"] else "")
    page = client.get(PATH).text
    assert f'href="{filename}"' in page
    assert page.count("<tr>") - 2 == len(insurer_report.insurers()) + len(insurer_report.states())


def test_unknown_download_is_404():
    assert client.get(f"{PATH}nope.csv").status_code == 404


def test_insurer_rows_link_to_insurer_pages():
    text = client.get(PATH).text
    for item in insurer_report.insurers():
        assert item["page_url"] and f'href="{item["page_url"]}"' in text
        assert client.get(item["page_url"]).status_code == 200


def test_cta_and_citation():
    text = client.get(PATH).text
    assert '<a href="/appeals/" class="bk-btn" data-cta="report-check-denial">Check your denial free</a>' in text
    assert "Cite this report" in text and "Published December 18, 2026" in text


def test_share_images_are_svg():
    for path in insurer_report.SHARE_IMAGES.values():
        resp = client.get(path)
        assert resp.status_code == 200 and resp.headers["content-type"] == "image/svg+xml"
        xml.dom.minidom.parseString(resp.text)


def test_sitemap_and_links():
    assert f"<loc>{config.APP_URL.rstrip('/')}{PATH}</loc>" in client.get("/sitemap-denials.xml").text
    for page in ("/press/", "/data/", "/insurance-denials/"):
        assert f'href="{PATH}"' in client.get(page).text, page
