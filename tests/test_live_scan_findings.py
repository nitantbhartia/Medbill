"""Found by scanning made-up bills on the live site, December 21, 2026."""

import copy
from types import SimpleNamespace

import pytest

import analyzer
import extraction_selfcheck
import scan_dates
import scanner
from db import get_db
from validators import pricing
from validators.duplicates import find_duplicates

IMAGE = [(b"page", "image/jpeg")]


@pytest.fixture()
def hospitals():
    rows = [("990101", "LAC/HARBOR-UCLA MEDICAL CENTER", "TORRANCE", "90509", 33.83, -118.29), ("990102", "KAISER PERMANENTE", "FRESNO", "93720", 36.87, -119.76),
            ("990103", "SCRIPPS MERCY HOSPITAL", "SAN DIEGO", "92103", 32.75, -117.16), ("990104", "PANA COMMUNITY HOSPITAL", "PANA", "62557", 39.39, -89.08)]
    with get_db() as db:
        for zip_code, lat, lon in (("92103", 32.75, -117.17), ("60611", 41.89, -87.62)):
            db.execute("INSERT OR REPLACE INTO zip_latlon (zip, lat, lon) VALUES (?, ?, ?)", (zip_code, lat, lon))
        for facility_id, name, city, zip_code, lat, lon in rows:
            state = "IL" if city == "PANA" else "CA"
            db.execute("INSERT OR REPLACE INTO hospitals (facility_id, name, city, state, zip, lat, lon, slug, state_slug, city_slug) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                       (facility_id, name, city, state, zip_code, lat, lon, f"live-{facility_id}", state.lower(), city.lower().replace(" ", "-")))
    yield
    with get_db() as db:
        db.execute("DELETE FROM hospitals WHERE facility_id LIKE '9901%'")


@pytest.mark.parametrize("printed, zip_code, facility", [
    ("Harbor View Medical Center", "92103", None),  # alike letter by letter, a different place
    ("Kaiser Permanente San Diego", "92103", None),  # the only one by that name is 300 miles away
    ("Community Hospital", "60611", None),  # no word of its own to match on
    ("Scripps Mercy Hosp", "92103", "990103"),
    ("SCRIPPS MERCY HOSPITAL", "92103", "990103"),
])
def test_a_bill_is_matched_to_its_own_hospital_or_none(hospitals, printed, zip_code, facility):
    found = analyzer.find_hospital_match(printed, zip_code)
    assert (found and found["facility_id"]) == facility


def line(code, **over):
    return {"cpt_code": code, "description": "Midazolam injection", "quantity": 1, "charged_amount": 64.0, "date_of_service": "10/21/2026", **over}


def test_a_code_medicare_has_no_price_for_is_not_a_question_when_the_pdf_prints_it(monkeypatch):
    monkeypatch.setattr(extraction_selfcheck.scanner, "reread_line", lambda *a: pytest.fail("nothing to re-read"))
    bill = extraction_selfcheck.check_lines({"line_items": [line("J2250"), line("A4550")]}, IMAGE, "10/21/2026 J2250 MIDAZOLAM 64.00\nA4550 TRAY 310.00")
    assert not any(item.get("needs_confirm") for item in bill["line_items"])


def test_a_code_read_the_same_twice_is_not_a_question_either(monkeypatch):
    reads = []
    monkeypatch.setattr(extraction_selfcheck.scanner, "reread_line", lambda data, kind, item: reads.append(1) or {"cpt_code": item["cpt_code"]})
    bill = extraction_selfcheck.check_lines({"line_items": [line("J2250") for _ in range(6)]}, IMAGE)
    assert not any(item.get("needs_confirm") for item in bill["line_items"])
    assert len(reads) == 1  # one look settles every line with that code


def test_a_code_that_reads_differently_the_second_time_is_still_asked(monkeypatch):
    monkeypatch.setattr(extraction_selfcheck.scanner, "reread_line", lambda data, kind, item: {"cpt_code": "J2259"})
    bill = extraction_selfcheck.check_lines({"line_items": [line("J2250")]}, IMAGE)
    assert bill["line_items"][0]["needs_confirm"]


@pytest.mark.parametrize("reply, code", [
    ('{"cpt_code": "J2250", "description": "Midazolam injection", "charged_amount": 86.0}', "J2250"),
    ('{"line_items": [{"cpt_code": "J2250", "charged_amount": 86.0}]}', "J2250"),
    ('{"cpt_code": null, "charged_amount": null}', None),
    ('{"line_items": [{"cpt_code": "J2250"}, {"cpt_code": "J3010"}]}', None),
])
def test_the_second_look_at_a_line_is_used(monkeypatch, reply, code):
    """The real parser adds an empty line_items list to every reply, and the second look used to be thrown away for having one."""
    monkeypatch.setattr(scanner, "_get_client", lambda: None)
    monkeypatch.setattr(scanner, "_prepare_media_for_ocr", lambda data, kind: (data, kind))
    monkeypatch.setattr(scanner, "_enlarge", lambda data, kind: (data, kind))
    monkeypatch.setattr(scanner, "generate", lambda *a, **k: SimpleNamespace(text=reply))
    found = scanner.reread_line(b"page", "image/jpeg", line("J2250"))
    assert (found and found["cpt_code"]) == code


def test_an_estimated_share_is_not_said_as_a_fact(monkeypatch):
    monkeypatch.setattr(pricing, "medicare_total", lambda *a: {"doctor": 106.55, "hospital": 106.81})
    item = {"cpt_code": "70450", "description": "CT head without contrast", "quantity": 1, "charged_amount": 3850.0, "patient_responsibility": 619.84}
    assert "You owe $619.84 for CT head" in pricing.check_pricing(dict(item), "0000000")["message"]
    assert pricing.check_pricing({**item, "_patient_resp_prorated": True}, "0000000")["message"].startswith("About $620 of what you owe is for CT head")


def test_dates_are_stored_one_way_and_said_in_words():
    bill = scan_dates.normalise({"bill_date": None, "line_items": [line("J2250"), line("J2250", date_of_service="2026-10-20"), line("J2250", date_of_service="10/2?/26")]})
    assert [item["date_of_service"] for item in bill["line_items"]] == ["2026-10-21", "2026-10-20", "10/2?/26"]
    assert bill["bill_date"] == "2026-10-20"  # the first day of care, when the bill has no date of its own
    assert scan_dates.normalise({"bill_date": "09/14/2026", "line_items": []})["bill_date"] == "2026-09-14"
    assert scan_dates.say("2026-09-14") == scan_dates.say("09/14/2026") == "September 14, 2026"


def test_a_duplicate_reads_like_a_sentence():
    lines = [line("71046", description="Chest X-ray, 2 views", date_of_service="2026-09-14", charged_amount=386.0) for _ in range(2)]
    assert find_duplicates(lines[0], copy.copy(lines))["message"] == (
        "Chest X-ray, 2 views looks like it was billed twice on September 14, 2026. Taking one off would lower the charges by $386.00.")
