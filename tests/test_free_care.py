"""The free-care finder: limits from IRS filings, loaded once, shown with their limits, and never an income sent anywhere."""

import csv
import gzip

import pytest
from fastapi.testclient import TestClient

import assistance_application
import assistance_policies
import config
import free_care
import mcp_server
import published_data
from db import get_db
from main import app

client = TestClient(app)
ROW = {"hospital": "oh/town/fc1", "tax_year": "2024", "period_end": "2024-12-31", "filer": "TOWN HEALTH INC", "ein": "340000001", "object_id": "202500000000000001",
       "free_fpl": "200", "discount_fpl": "400", "looks_at": "savings and other assets;where you live", "policy_url": "https://example.org/policy", "application_url": ""}
HOSPITALS = [("FC1", "oh", "Voluntary non-profit - Private", 1), ("FC2", "oh", "Proprietary", 0), ("FC3", "oh", "Government - Local", 0),
             ("FC4", "oh", "Voluntary non-profit - Church", 1), ("FC5", "ak", "Voluntary non-profit - Private", 1), ("FC6", "oh", None, None)]


@pytest.fixture
def hospitals(monkeypatch, tmp_path):
    rows = [ROW, {**ROW, "hospital": "ak/town/fc5", "discount_fpl": ""}, {**ROW, "hospital": "oh/nowhere/none"}]
    with gzip.open(tmp_path / "assistance_filings.csv.gz", "wt", newline="") as f:
        writer = csv.DictWriter(f, ROW)
        writer.writeheader()
        writer.writerows(rows)
    monkeypatch.setattr(config, "PUBLISHED_DATA_DIR", str(tmp_path))
    with get_db() as db:
        db.execute("DELETE FROM data_refresh_log WHERE source = ?", (published_data.ASSISTANCE_SOURCE,))
        for fid, state, ownership, nonprofit in HOSPITALS:
            db.execute("INSERT INTO hospitals (facility_id, name, city, state, phone, ownership, is_nonprofit, state_slug, city_slug, slug) "
                       "VALUES (?, ?, 'Town', ?, '(555) 010-2000', ?, ?, ?, 'town', ?)", (fid, f"Hospital {fid}", state.upper(), ownership, nonprofit, state, fid.lower()))
    yield
    with get_db() as db:
        db.execute("DELETE FROM hospitals WHERE facility_id LIKE 'FC_'")
        db.execute("DELETE FROM hospital_assistance_policies WHERE facility_id LIKE 'FC_'")
        db.execute("DELETE FROM data_refresh_log WHERE source = ?", (published_data.ASSISTANCE_SOURCE,))


@pytest.fixture
def loaded(hospitals):
    assert published_data.load_assistance_filings_once() == 2


def test_filings_load_once_and_stay_apart_from_policies_read_from_the_documents(loaded):
    assert published_data.load_assistance_filings_once() is None
    assert free_care.filing("FC1")["free"] == 200 and free_care.filing("FC2") is None
    assert assistance_policies.get_policy("FC1") is None  # the app calls those "From the hospital's policy", which this is not


def test_limits_are_the_poverty_guideline_times_the_reported_percent(loaded):
    second = free_care.yearly_limits(free_care.filing("FC1"), "OH")[1]
    assert (second["guideline"], second["free"], second["discount"]) == (21640, 43280, 86560)
    alaska = free_care.yearly_limits(free_care.filing("FC5"), "AK")[0]
    assert alaska["free"] == 39900 and alaska["discount"] is None


def test_other_pages_can_ask_for_the_limits(loaded):
    assert free_care.reported_limits("FC1") == {"free_percent": 200, "discount_percent": 400, "tax_year": "2024", "page_url": "/free-care/oh/town/fc1/",
                                                "source_url": "https://projects.propublica.org/nonprofits/organizations/340000001"}
    assert free_care.reported_limits("FC5")["discount_percent"] is None
    assert free_care.reported_limits("FC2") is None and free_care.reported_limits(None) is None


def test_the_result_page_says_who_reported_what_and_when(loaded):
    page = client.get("/free-care/oh/town/fc1/").text
    assert "In its filing for tax year 2024, this hospital reported" in page and "free care up to 200%" in page and "discounted care up to 400%" in page
    assert "may have changed" in page and "the hospital decides" in page and "savings and other assets and where you live" in page
    assert "at least 240 days" in page and "even if you have insurance" in page
    assert "you qualify" not in page.lower() and 'href="https://example.org/policy"' in page
    assert "2026 Alaska poverty level" in client.get("/free-care/ak/town/fc5/").text


@pytest.mark.parametrize("slug,words", [("fc2", "For-profit hospitals don&rsquo;t report"), ("fc3", "This is a government hospital"),
                                        ("fc4", "couldn&rsquo;t match this hospital"), ("fc6", "no IRS filing matched")])
def test_without_a_filing_the_page_says_why_and_still_sends_them_to_ask(loaded, slug, words):
    page = client.get(f"/free-care/oh/town/{slug}/").text
    assert words in page and "Call (555) 010-2000" in page and "free care up to" not in page


def test_income_is_compared_in_the_browser_only(loaded):
    for path in ("/free-care/oh/town/fc1/", "/hospitals/oh/town/fc1/"):
        page = client.get(path).text
        form = page[page.index('<form id="fc-check"'):page.index("</form>", page.index('<form id="fc-check"'))]
        assert "action=" not in form and " name=" not in form  # nothing to send
        assert "/api/charity-care/check" not in page and "free care up to 200%" in page


def test_the_finder_searches_and_admits_when_it_finds_nothing(loaded):
    assert 'href="/free-care/oh/town/fc1/"' in client.get("/free-care/?q=Hospital FC1").text
    assert "No hospital found" in client.get("/free-care/?q=zzqqxx").text
    assert client.get("/free-care/oh/town/nope/").status_code == 404
    assert "/free-care/</loc>" in client.get("/sitemap-core.xml").text and "/free-care/" in client.get("/llms.txt").text


def test_an_application_letter_gets_the_policy_link(loaded):
    assert assistance_application.links("FC1")["policy_url"] == "https://example.org/policy"


def test_the_assistant_tool_gives_limits_and_asks_for_no_income(loaded):
    found = mcp_server.get_hospital_free_care_limits("FC1", 2)
    assert found["free_care_income_limit"] == 43280 and found["tax_year"] == "2024" and "hospital decides" in found["note"]
    assert mcp_server.get_hospital_free_care_limits("FC2")["found"] is False
    assert "income" not in mcp_server.TOOLS["get_hospital_free_care_limits"]["inputSchema"]["properties"]


def test_the_shipped_file_is_sound():
    with gzip.open("data/published/assistance_filings.csv.gz", "rt", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) > 1000 and len({r["hospital"] for r in rows}) == len(rows)
    for r in rows:
        assert int(r["tax_year"]) >= 2023 and r["object_id"].isdigit() and r["ein"].isdigit()
        assert all(not r[k] or 50 <= int(r[k]) <= 1000 for k in ("free_fpl", "discount_fpl"))
        assert not (r["free_fpl"] and r["discount_fpl"]) or int(r["discount_fpl"]) > int(r["free_fpl"])
        assert all(not r[k] or r[k].startswith(("https://", "http://")) for k in ("policy_url", "application_url"))
