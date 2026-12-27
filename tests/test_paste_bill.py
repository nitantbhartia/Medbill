import json
from urllib.parse import unquote

import pytest
from fastapi.testclient import TestClient

import pasted_bill
from db import get_db
from main import app

client = TestClient(app)

TABLE = ("Date\tDescription\tCode\tQty\tAmount\n11/03/2026\tER VISIT LEVEL 5\t99285\t1\t$4,500.00\n"
         "11/03/2026\tCT ABD/PELVIS\t74177\t1\t$4,699.00\n11/03/2026\tCT ABD/PELVIS\t74177\t1\t$4,699.00\n"
         "Insurance adjustment -$2,000.00\nTotal charges $13,898.00\nAmount you owe $6,120.55")


def _lines(text):
    return [(i["cpt_code"], i["quantity"], i["charged_amount"], i["description"]) for i in pasted_bill.read(text)["line_items"]]


def test_reads_a_table_with_totals():
    bill = pasted_bill.read(TABLE)
    assert [i["cpt_code"] for i in bill["line_items"]] == ["99285", "74177", "74177"]
    assert (bill["total_charged"], bill["total_patient_owes"]) == (13898.0, 6120.55)
    assert {i["date_of_service"] for i in bill["line_items"]} == {"11/03/2026"}


def test_reads_cells_that_came_through_one_per_line():
    bill = pasted_bill.read("Service date: 11/03/2026\nEmergency visit level 4\n99284\n$2,900.00\n-$900.00\n$2,000.00\nBlood draw\n36415\n$45.00\nPatient balance\n$2,045.00")
    assert [(i["cpt_code"], i["quantity"], i["charged_amount"], i["description"]) for i in bill["line_items"]] == [
        ("99284", 1, 2900.0, "Emergency visit level 4"), ("36415", 1, 45.0, "Blood draw")]
    assert bill["total_patient_owes"] == 2045.0


def test_reads_hand_typed_lines_modifiers_and_units():
    items = pasted_bill.read("99285 4500\n96360-59 IV fluids x2 $1,200\n0250 ONDANSETRON 4MG J2405 4 units 88.00")["line_items"]
    assert [(i["cpt_code"], i["quantity"], i["charged_amount"], i["modifiers"]) for i in items] == [
        ("99285", 1, 4500.0, []), ("96360", 2, 1200.0, ["59"]), ("J2405", 4, 88.0, [])]
    assert items[2]["description"] == "ONDANSETRON 4MG"


def test_payments_credits_and_account_numbers_are_not_charges():
    assert _lines("0301 PANEL 80053 1 410.00\nPayment - thank you -$50.00\nAccount 12345 ZIP 33606\nCredit -$10.00") == [("80053", 1, 410.0, "PANEL")]


def test_a_discount_column_keeps_the_charge():
    assert _lines("ER VISIT | 99285 | $4,500.00 | -$900.00 | $3,600.00") == [("99285", 1, 4500.0, "ER VISIT")]


@pytest.mark.parametrize("text", ["", "hello world", "Total $900.00", "$45.00"])
def test_text_with_no_charges_is_refused(text):
    with pytest.raises(pasted_bill.NothingToCheck):
        pasted_bill.read(text)


def test_pasting_saves_a_bill_and_opens_the_check_step():
    r = client.post("/api/paste-bill", json={"text": TABLE, "zip_code": "33606", "hospital": "Sample Hospital"})
    assert r.status_code == 200 and "bk_sid" in r.headers["set-cookie"]
    page = client.get(r.json()["data"]["next"])
    assert page.status_code == 200 and "Sample Hospital" in page.text and "74177" in page.text
    bill_id = int(r.json()["data"]["next"].rsplit("/", 1)[1])
    with get_db() as db:
        assert db.execute("SELECT input_kind FROM bills WHERE id = ?", (bill_id,)).fetchone()[0] == "paste"


@pytest.mark.parametrize("body, words", [({"text": TABLE, "zip_code": "336"}, "ZIP"), ({"text": "hello", "zip_code": "33606"}, "find any charges")])
def test_problems_are_explained(body, words):
    r = client.post("/api/paste-bill", json=body)
    assert r.status_code == 400 and words in r.json()["detail"]


def _call(path, name, arguments):
    return client.post(path, json={"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": name, "arguments": arguments}}).json()


CHARGES = [{"billing_code": "99285", "amount": 4500, "date": "2026-11-03"},
           {"billing_code": "74177", "amount": 4699, "date": "2026-11-03"}, {"billing_code": "74177", "amount": 4699, "date": "2026-11-03"}]


def test_an_assistant_can_check_a_whole_bill_and_nothing_is_saved():
    with get_db() as db:
        before = db.execute("SELECT COUNT(*) FROM bills").fetchone()[0]
    data = _call("/mcp", "check_hospital_bill", {"charges": CHARGES, "zip_code": "33606"})["result"]["structuredContent"]
    assert data["charges_checked"] == 3 and data["charges_worth_asking_about"] == 2
    assert data["strongest_example"]["billing_code"] == "74177" and data["amount_is"] == "possible billing errors"
    link = data["see_every_flagged_charge"]
    assert "/paste-bill?" in link and unquote(link.split("#")[1]).startswith("99285*4500*2026-11-03~74177*4699")
    with get_db() as db:
        assert db.execute("SELECT COUNT(*) FROM bills").fetchone()[0] == before


@pytest.mark.parametrize("charges", ["99285", [], [{"amount": 0}], [{"amount": "lots", "billing_code": "99285"}], ["x"]])
def test_bad_charges_are_a_tool_error_not_a_crash(charges):
    assert _call("/mcp", "check_hospital_bill", {"charges": charges})["result"]["isError"] is True


def test_the_directory_connector_sells_nothing_and_asks_for_no_personal_details():
    tools = client.post("/mcp/bill-check", json={"jsonrpc": "2.0", "id": 1, "method": "tools/list"}).json()["result"]["tools"]
    names = {t["name"] for t in tools}
    assert names == {"check_hospital_bill", "check_hospital_charge", "find_hospital_billing_office", "get_hospital_prices"}
    said = json.dumps(tools).lower()
    assert "19.99" not in said and "your_name" not in said and "account_number" not in said
    assert "error" in _call("/mcp/bill-check", "get_dispute_price", {})


def test_a_number_that_belongs_to_the_name_is_not_a_quantity():
    lines = pasted_bill.read("11/03/2026 99285 ER visit level 5 $4,500.00\n11/03/2026 82607 Vitamin B 12 $80.00\n11/03/2026 85025 Blood count $118.00")["line_items"]
    assert [line["quantity"] for line in lines] == [1, 1, 1]
    assert lines[0]["description"] == "ER visit level 5"


def test_no_bill_total_is_made_up_when_none_was_pasted():
    assert pasted_bill.read("11/03/2026 99285 ER visit level 5 $4,500.00")["total_charged"] is None


@pytest.mark.parametrize("row, amount, units", [
    ("11/03/2026,99285,ER visit,4500.00", 4500, 1), ("99285,1,450.00", 450, 1), ('11/03/2026,74177,CT abdomen,"$4,699.00"', 4699, 1),
])
def test_rows_copied_from_a_spreadsheet_keep_their_columns_apart(row, amount, units):
    line = pasted_bill.read(row)["line_items"][0]
    assert (line["charged_amount"], line["quantity"]) == (amount, units)


def test_an_amount_owed_that_is_not_a_number_is_ignored():
    found = pasted_bill.check([{"billing_code": "99285", "amount": 4500}], "33606", float("nan"))
    assert found["summary"]["headline_amount"] == found["summary"]["headline_amount"]
