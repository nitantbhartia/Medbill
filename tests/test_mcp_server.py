import os
import sys
from unittest.mock import MagicMock

sys.modules.setdefault("google", MagicMock())
sys.modules.setdefault("google.genai", MagicMock())
sys.modules.setdefault("google.genai.types", MagicMock())
os.environ["DB_PATH"] = ":memory:"

from fastapi.testclient import TestClient  # noqa: E402

from hospital_seo import upsert_hospital_row  # noqa: E402
from main import app  # noqa: E402

client = TestClient(app)


def rpc(method, params=None, msg_id=1):
    body = {"jsonrpc": "2.0", "id": msg_id, "method": method}
    if params is not None:
        body["params"] = params
    return client.post("/mcp", json=body)


def call(name, arguments):
    return rpc("tools/call", {"name": name, "arguments": arguments}).json()["result"]


def test_initialize_negotiates_version_and_lists_tools_capability():
    r = rpc("initialize", {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "test", "version": "1"}})
    result = r.json()["result"]
    assert result["protocolVersion"] == "2025-06-18"
    assert "tools" in result["capabilities"]
    assert result["serverInfo"]["name"] == "billkarma"


def test_unknown_protocol_version_gets_latest_supported():
    result = rpc("initialize", {"protocolVersion": "1999-01-01"}).json()["result"]
    assert result["protocolVersion"] == "2025-11-25"


def test_notification_is_accepted_without_body():
    r = client.post("/mcp", json={"jsonrpc": "2.0", "method": "notifications/initialized"})
    assert r.status_code == 202


def test_tools_are_listed_read_only():
    tools = rpc("tools/list").json()["result"]["tools"]
    names = {t["name"] for t in tools}
    assert names == {"check_hospital_bill", "check_hospital_charge", "find_hospital_billing_office", "get_hospital_prices", "get_hospital_free_care_limits", "write_itemized_bill_request", "get_dispute_price"}
    assert all(t["annotations"]["readOnlyHint"] for t in tools)


def test_charge_check_compares_with_physician_plus_hospital_rate():
    data = call("check_hospital_charge", {"billing_code": "99285", "amount_charged": 4500})["structuredContent"]
    assert data["medicare_total"] == 1000.0
    assert data["times_medicare"] == 4.5
    assert "question in writing" in data["summary"]
    assert "utm_source=ai_assistant" in data["check_whole_bill"]


def test_unknown_code_is_explained_not_an_error():
    result = call("check_hospital_charge", {"billing_code": "ZZ999"})
    assert result["isError"] is False
    assert result["structuredContent"]["found"] is False


def test_missing_required_argument_is_a_tool_error():
    result = call("check_hospital_charge", {})
    assert result["isError"] is True


def test_billing_office_lookup_returns_phone_and_request_link():
    upsert_hospital_row({"facility_id": "100128", "name": "Tampa General Hospital", "address": "1 Tampa General Circle",
                         "city": "Tampa", "state": "FL", "zip": "33606", "phone": "(813) 844-7000", "slug": "tampa-general-hospital"})
    [hospital] = call("find_hospital_billing_office", {"query": "Tampa General"})["structuredContent"]["hospitals"]
    assert hospital["main_phone"] == "(813) 844-7000"
    assert "/itemized-bill?facility=100128" in hospital["request_itemized_bill"]


def test_letter_tool_reports_what_is_missing_then_writes_letter():
    partial = call("write_itemized_bill_request", {"your_name": "Dana Whitfield", "your_address": "4410 Bayshore Blvd, Tampa, FL", "hospital_name": "Tampa General Hospital"})
    assert partial["structuredContent"]["ready"] is False
    full = call("write_itemized_bill_request", {"your_name": "Dana Whitfield", "your_address": "4410 Bayshore Blvd, Tampa, FL",
                                                 "hospital_name": "Tampa General Hospital", "account_number": "TGH-7781"})
    assert "45 CFR 164.524" in full["structuredContent"]["letter"]


def test_dispute_price_is_the_current_price():
    import config
    data = call("get_dispute_price", {"bill_total": 2400})["structuredContent"]
    assert data["bill_check"] == 0
    assert data["report_price"] == config.REPORT_PRICE_CENTS / 100
    assert data["certified_mail_price"] == config.MAIL_LETTER_PRICE_CENTS / 100
    assert "flat_fee" not in data and "Phone negotiation" in data["does_not_include"]
    assert call("get_dispute_price", {})["structuredContent"]["report_price"] == config.REPORT_PRICE_CENTS / 100


def test_bad_json_and_unknown_method_and_get():
    assert client.post("/mcp", content=b"{not json").status_code == 400
    assert rpc("resources/list").json()["error"]["code"] == -32601
    assert client.get("/mcp").status_code == 405


def test_ai_page_shows_connector_url_and_every_tool():
    html = client.get("/ai").text
    assert "/mcp" in html and "Add custom connector" in html and "Add custom MCP server" in html
    for name in ("check_hospital_charge", "find_hospital_billing_office", "write_itemized_bill_request", "get_dispute_price"):
        assert name in html
    assert "/ai</loc>" in client.get("/sitemap-core.xml").text


def test_hospital_prices_shows_list_cash_and_medicare_for_real_scan_rows():
    from db import get_db
    upsert_hospital_row({"facility_id": "440053", "name": "Saint Thomas Rutherford Hospital", "city": "Murfreesboro", "state": "TN",
                         "zip": "37129", "slug": "saint-thomas-rutherford-hospital-murfreesboro"})
    rows = [("72148", "MRI lower back without contrast", 3339.60, 1001.88, 243.77, 13.7),
            ("99282", "ER visit level 2", 1910.00, 573.00, 156.87, 12.2)]
    with get_db() as db:
        for code, description, gross, cash, medicare, markup in rows:
            db.execute("INSERT INTO hospital_prices (facility_id, cpt_code, description, gross_charge, cash_price, medicare_rate, markup_vs_medicare, data_year) "
                       "VALUES (?, ?, ?, ?, ?, ?, ?, ?)", ("440053", code, description, gross, cash, medicare, markup, 2026))
    top = call("get_hospital_prices", {"facility_id": "440053"})["structuredContent"]
    assert [p["billing_code"] for p in top["prices"]] == ["72148", "99282"]
    one = call("get_hospital_prices", {"facility_id": "440053", "billing_code": "99282"})["structuredContent"]["prices"][0]
    assert (one["list_price"], one["cash_price"], one["medicare_hospital_rate"], one["list_times_medicare"]) == (1910.0, 573.0, 156.87, 12.2)


def test_a_hospital_with_only_a_price_file_still_gets_an_answer():
    from db import get_db
    with get_db() as db:
        db.execute("INSERT OR REPLACE INTO price_list_files VALUES ('L77777', 'https://hospital.example/prices.csv', '2026-03-01')")
        db.execute("INSERT OR REPLACE INTO price_list (facility_id, cpt_code, gross, cash) VALUES ('L77777', '74177', 8097, 2833.95)")
    answer = call("get_hospital_prices", {"facility_id": "L77777", "billing_code": "74177"})["structuredContent"]
    assert (answer["prices"][0]["list_price"], answer["prices"][0]["cash_price"]) == (8097, 2833.95)
    assert answer["source_file"] == "https://hospital.example/prices.csv" and "insurers_pay_from" not in answer["prices"][0]
    assert call("get_hospital_prices", {"facility_id": "L77777", "billing_code": "99285"})["structuredContent"]["found"] is False


def test_hospital_prices_without_data_says_so():
    data = call("get_hospital_prices", {"facility_id": "999999"})["structuredContent"]
    assert data["found"] is False


def test_hospital_prices_fills_missing_description_from_medicare_rate_table():
    from db import get_db
    upsert_hospital_row({"facility_id": "440053", "name": "Saint Thomas Rutherford Hospital", "city": "Murfreesboro", "state": "TN",
                         "zip": "37129", "slug": "saint-thomas-rutherford-hospital-murfreesboro"})
    with get_db() as db:
        db.execute("INSERT OR REPLACE INTO hospital_opps_rates (cpt_code, apc, description, national_payment_rate, effective_year) VALUES (?, ?, ?, ?, ?)",
                   ("74176", "5522", "CT abdomen and pelvis without contrast", 243.77, 2026))
        db.execute("INSERT OR REPLACE INTO hospital_prices (facility_id, cpt_code, gross_charge, cash_price, medicare_rate, markup_vs_medicare, data_year) "
                   "VALUES (?, ?, ?, ?, ?, ?, ?)", ("440053", "74176", 4699.40, 1409.82, 243.77, 19.3, 2026))
    price = call("get_hospital_prices", {"facility_id": "440053", "billing_code": "74176"})["structuredContent"]["prices"][0]
    assert price["description"] == "CT abdomen and pelvis without contrast"


def test_a_link_that_already_has_a_question_mark_keeps_both_parts():
    import mcp_server
    assert mcp_server._link("/itemized-bill?facility=100128").count("?") == 1
    assert "facility=100128&utm_source=ai_assistant" in mcp_server._link("/itemized-bill?facility=100128")


def test_a_tilde_in_a_description_does_not_split_the_prefilled_row():
    import mcp_server
    link = mcp_server._prefilled_link([{"description": "Supplies ~ misc", "amount": 40}, {"billing_code": "99285", "amount": 4500}])
    assert link.split("#")[1].split("~") == ["Supplies%20%7E%20misc*40", "99285*4500"]
