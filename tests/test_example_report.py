"""The public example, the call script and the assistant tool all give the number the results page gives."""

from fastapi.testclient import TestClient

import ask_number
import config
import mcp_server
import own_price
from db import get_db
from dispute_workflow import build_phone_script, split_script_sections
from main import app
from tests.test_ask_number import CT, ER, LAB, hospital, save  # noqa: F401  (hospital is a fixture)

client = TestClient(app)


def test_the_example_adds_up_and_says_it_is_made_up():
    page = client.get("/example-report").text
    assert "Ask to pay $3,100, not $12,610" in page and "made up" in page  # 940 + 1,850 + 310
    assert "correct it to $3,100.00" in page and "One charge appears more than once" in page
    assert "/example-report" in client.get("/").text and "/example-report" in client.get("/sitemap-core.xml").text


def test_the_call_script_asks_for_the_same_number():
    bill = save([ER, CT, dict(CT), LAB], 14400.0)
    sections = {s["title"]: s["body"] for s in split_script_sections(build_phone_script(bill))}
    assert f"correct it to ${ask_number.build(bill)['number']:,.2f}" in sections["THE NUMBER TO ASK FOR"]
    assert "FOR EACH DISPUTED CHARGE" in sections


def test_an_assistant_gets_the_number_only_with_the_hospital(monkeypatch):
    with get_db() as db:
        db.execute("INSERT OR REPLACE INTO hospitals (facility_id, name, city, state, slug, state_slug, city_slug) VALUES ('T1', 'Test Hospital', 'Tampa', 'FL', 'test-hospital', 'fl', 'tampa')")
    charges = [{"billing_code": i["cpt_code"], "description": i["description"], "amount": i["charged_amount"], "date": i["date_of_service"]} for i in (ER, CT, CT, LAB)]
    assert "number_to_ask_for" not in mcp_server.check_hospital_bill(charges, "33606")
    asked = mcp_server.check_hospital_bill(charges, "33606", facility_id="T1")["number_to_ask_for"]
    assert (asked["ask_to_pay"], asked["instead_of"]) == (3900.0, 14400.0)
