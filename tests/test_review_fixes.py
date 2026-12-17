"""Wrong answers found in the December 2026 review, each pinned here."""

import re

import pytest

import analyzer
import config
import email_service
import line_confirmation
import mobile_purchases
import payment
import reply_reader
import report
import report_links
import scan_pipeline
from compliance import delete_bill_data
from db import get_db
from dispute_workflow import build_dispute_letter
from tests.test_mail_orders import HOSPITAL, bill, lob, new_order, pay, stripe  # noqa: F401
from tests.test_mobile_routes import client, mobile_setup, new_device, scan  # noqa: F401
from validators.benchmarks import check_benchmark
from validators.duplicates import find_duplicates
from validators.geo import state_of_zip
from validators.pricing import check_pricing, medicare_total


def line(code="71046", amount=850.0, **more):
    return {"cpt_code": code, "description": "Chest X-ray", "quantity": 1, "charged_amount": amount, "date_of_service": "2026-03-02", **more}


def save(items, owed=None, provider="Memorial Regional Hospital"):
    extracted = {"provider_name": provider, "bill_date": "2026-03-20", "total_patient_owes": owed,
                 "total_charged": sum(i["charged_amount"] or 0 for i in items), "line_items": items}
    analysis = analyzer.analyze_bill(extracted, "33021")
    return analyzer.save_bill_and_findings(None, extracted, analysis, "33021")


def lines(bill_id):
    with get_db() as db:
        return [dict(r) for r in db.execute("SELECT * FROM line_items WHERE bill_id = ? ORDER BY id", (bill_id,))]


# ── The confirm page ─────────────────────────────────────────────────────────

def as_page_sends(row, **edits):
    return {"id": row["id"], "cpt_code": row["cpt_code"], "description": row["description"], "billed_amount": row["charged_amount"],
            "patient_responsibility": row["patient_responsibility"], **edits}


def test_confirming_keeps_what_the_page_does_not_show():
    bill_id = save([line(date_of_service="2026-03-02", quantity=2, modifiers=["RT"], insurance_paid=100.0),
                    line(date_of_service="2026-03-05", quantity=1, modifiers=["LT"], insurance_paid=50.0)])
    before = lines(bill_id)
    reply = client.post(f"/api/analyze/{bill_id}", json={"line_items": [as_page_sends(before[0]), as_page_sends(before[1], billed_amount=700.0)]})
    assert reply.status_code == 200
    after = lines(bill_id)
    for column in ("date_of_service", "quantity", "modifiers", "insurance_paid"):
        assert [row[column] for row in after] == [row[column] for row in before]
    assert [row["charged_amount"] for row in after] == [850.0, 700.0]


def test_two_visits_on_different_days_do_not_become_a_duplicate_by_confirming():
    bill_id = save([line(date_of_service="2026-03-02"), line(date_of_service="2026-03-05")])
    client.post(f"/api/analyze/{bill_id}", json={"line_items": [as_page_sends(row) for row in lines(bill_id)]})
    with get_db() as db:
        assert not db.execute("SELECT 1 FROM findings WHERE bill_id = ? AND finding_type = 'duplicate_charge'", (bill_id,)).fetchone()


def test_removed_lines_go_and_added_lines_come():
    bill_id = save([line(), line("99285", 4500.0)])
    kept = lines(bill_id)[1]
    client.post(f"/api/analyze/{bill_id}", json={"line_items": [as_page_sends(kept), {"id": None, "cpt_code": "80053", "description": "Panel", "billed_amount": 300.0}]})
    assert [(row["cpt_code"], row["charged_amount"]) for row in lines(bill_id)] == [("99285", 4500.0), ("80053", 300.0)]


@pytest.mark.parametrize("sent", [[], [{"cpt_code": "", "description": ""}], "x", [{"cpt_code": "71046", "billed_amount": "lots"}]])
def test_a_bad_confirmation_changes_nothing(sent):
    bill_id = save([line()])
    assert client.post(f"/api/analyze/{bill_id}", json={"line_items": sent}).status_code == 400
    assert len(lines(bill_id)) == 1


def test_another_bills_line_cannot_be_edited():
    mine, other = save([line()]), save([line(amount=999.0)])
    line_confirmation.apply_web_edits(mine, [{"id": lines(other)[0]["id"], "cpt_code": "71046", "billed_amount": 1.0}], "")
    assert lines(other)[0]["charged_amount"] == 999.0


def test_the_confirm_page_shows_blanks_not_none():
    bill_id = save([line(None, 120.0)])
    page = client.get(f"/confirm/{bill_id}").text
    assert 'value="None"' not in page and f'data-line-id="{lines(bill_id)[0]["id"]}"' in page


# ── What we estimate is never taken for what the insurer said ─────────────────

def test_an_estimated_share_is_worked_out_again():
    bill_id = save([line(), line("99285", 4500.0)], owed=1000.0)
    assert all(row["patient_share_estimated"] for row in lines(bill_id))
    _, rebuilt = scan_pipeline.rebuild_extracted(bill_id)
    assert [item["patient_responsibility"] for item in rebuilt["line_items"]] == [None, None]


def test_statement_lines_match_by_code_before_position():
    merged = analyzer.merge_eob_into_extracted(
        {"line_items": [line("99285", 4500.0), line("71046")]},
        {"line_items": [line("71046", insurance_paid=80.0), line("80053", insurance_paid=20.0), line("99285", 4500.0, insurance_paid=900.0)]})
    assert [item.get("insurance_paid") for item in merged["line_items"]] == [900.0, 80.0]


# ── Prices ────────────────────────────────────────────────────────────────────

def test_the_benchmark_covers_every_unit():
    one = medicare_total("71046", "0000000")["total"]
    assert check_pricing(line(amount=one * 5), "0000000") is not None
    assert check_pricing(line(amount=one * 5, quantity=5), "0000000") is None
    found = check_pricing(line(amount=one * 50, quantity=5), "0000000")
    assert found["units"] == 5 and found["markup_multiple"] == 10.0 and "5 units" in found["message"]


def test_the_regional_benchmark_covers_every_unit(monkeypatch):
    monkeypatch.setattr("validators.benchmarks.get_benchmark", lambda *_: {"median_charged": 100.0, "hospital_count": 20, "region": "FL", "p75_charged": 200.0, "p25_charged": 50.0, "max_charged": 400.0})
    assert check_benchmark(line(amount=900.0)) is not None
    assert check_benchmark(line(amount=900.0, quantity=9)) is None


def test_lines_without_a_price_are_not_duplicates():
    free = line(amount=0.0)
    assert find_duplicates(free, [free, dict(free)]) is None
    unread = line(amount=None)
    assert find_duplicates(unread, [unread, dict(unread)]) is None


def test_the_price_calculator_counts_the_hospital_fee():
    total = medicare_total("99285")
    data = client.get("/api/calculator/markup", params={"cpt_code": "99285", "charged": total["total"] * 2}).json()["data"]
    assert data["medicare"]["markup"] == 2.0


# ── Which hospital it is ──────────────────────────────────────────────────────

def _hospital(facility_id, name, state, zip_code):
    with get_db() as db:
        db.execute("INSERT OR REPLACE INTO hospitals (facility_id, name, state, city, zip, slug, state_slug, city_slug) VALUES (?, ?, ?, 'Town', ?, ?, 'state', 'town')",
                       (facility_id, name, state, zip_code, facility_id))


def test_a_hospital_in_another_state_is_never_the_match():
    assert state_of_zip("33021") == "FL"
    _hospital("900001", "Good Samaritan Medical Center", "OR", "97330")
    assert analyzer.find_hospital_match("Good Samaritan Medical Center", "33021") is None
    _hospital("900002", "Good Samaritan Medical Center", "FL", "33401")
    assert analyzer.find_hospital_match("Good Samaritan Medical Center", "33021")["facility_id"] == "900002"


# ── The letter and the results page ───────────────────────────────────────────

def test_each_charge_carries_its_own_date():
    bill_id = save([line("99285", 9500.0, date_of_service="2026-03-02"), line("71046", 8500.0, date_of_service="2026-03-05")])
    letter = build_dispute_letter(bill_id)["letter"]
    assert "Dates of Service: March 2, 2026 and March 5, 2026" in letter or "Dates of Service: March 5, 2026 and March 2, 2026" in letter
    assert "Date of Service: March 5, 2026 | Charge: $8,500.00" in letter
    assert "March 20, 2026" not in letter  # the day the bill was printed


def test_a_bill_without_codes_is_not_called_clean():
    page = client.get(f"/results/{save([line(None, 120.0), line(None, 90.0, description='Supplies')])}").text
    assert "couldn&rsquo;t check the prices" in page and "looks clean" not in page


def test_personal_pages_send_nothing_to_google(monkeypatch):
    monkeypatch.setattr(config, "GA_MEASUREMENT_ID", "G-TEST")
    bill_id = save([line()])
    for path in (f"/confirm/{bill_id}", f"/results/{bill_id}", "/my-bills"):
        assert "googletagmanager" not in client.get(path).text
    assert "googletagmanager" in client.get("/").text


# ── The buyer's private link ──────────────────────────────────────────────────

@pytest.fixture
def sent(monkeypatch):
    emails = []
    monkeypatch.setattr(email_service, "send_email", lambda to, subject, html, text="": emails.append((to, subject + html + text)) or True)
    return emails


def test_a_buyer_gets_one_link_that_opens_the_report_anywhere(sent, monkeypatch):
    monkeypatch.setattr(config, "ENV", "production")
    monkeypatch.setattr(config, "DEBUG", True)
    monkeypatch.setattr(payment, "get_session", lambda session_id: {"payment_status": "paid"})
    bill_id = save([line("99285", 9500.0)])
    report.record_pending(bill_id, "cs_1", "buyer@example.com")
    for _ in range(2):
        client.get("/report/success?session_id=cs_1", follow_redirects=False)
    assert [to for to, _ in sent] == ["buyer@example.com"]
    assert "Memorial" not in sent[0][1] and "$" not in sent[0][1]
    path = re.search(r"/my-report/[\w-]+", sent[0][1]).group(0)
    client.cookies.clear()
    assert client.get(f"/results/{bill_id}").status_code == 403
    assert client.get(path, follow_redirects=False).headers["location"] == f"/results/{bill_id}"
    assert client.get(f"/results/{bill_id}").status_code == 200
    client.cookies.clear()
    with get_db() as db:
        assert path.rsplit("/", 1)[1] not in str([tuple(r) for r in db.execute("SELECT * FROM report_links")])


def test_a_made_up_or_deleted_link_opens_nothing():
    assert client.get("/my-report/nope").status_code == 404
    bill_id = save([line()])
    path = report_links.create(bill_id).split(config.APP_URL.rstrip("/"))[1]
    delete_bill_data(bill_id)
    assert client.get(path, follow_redirects=False).status_code == 404


def test_report_checkout_takes_cards_only(monkeypatch):
    monkeypatch.setattr(payment, "_stripe_post", lambda path, params: params)
    assert payment.create_report_checkout(1, "a@example.com")["payment_method_types[0]"] == "card"


# ── Purchases, letters, replies ───────────────────────────────────────────────

def test_deleting_a_bill_does_not_give_the_purchase_back():
    device_id, headers = new_device()
    first, second = scan(headers)["bill_id"], scan(headers)["bill_id"]
    purchase = f"{mobile_purchases.TEST_TRANSACTION_PREFIX}1"
    mobile_purchases.unlock_with_purchase(device_id, first, purchase)
    delete_bill_data(first)
    with pytest.raises(Exception, match="already used"):
        mobile_purchases.unlock_with_purchase(device_id, second, purchase)


def test_an_address_that_bounced_is_not_offered_again(bill, lob, stripe):  # noqa: F811
    with get_db() as db:
        db.execute("UPDATE bills SET billing_address = ? WHERE id = ?", ("1200 Harbor Dr, Suite 300, San Diego, CA 92101", bill[0]))
    order_id = new_order(bill)
    pay(stripe, order_id)
    options = lambda: client.get(f"/api/m/bills/{bill[0]}/mail-options", headers=bill[1]).json()["data"]  # noqa: E731
    assert options()["recipient"]["line1"] == HOSPITAL["line1"]
    with get_db() as db:
        db.execute("UPDATE mail_orders SET status = 'returned' WHERE public_id = ?", (order_id,))
    assert options()["recipient"] is None and options()["recipient_text"] is None


def test_a_stranger_cannot_answer_for_the_hospital(monkeypatch, sent):
    monkeypatch.setattr(reply_reader, "fetch_inbound_email", lambda _: {"sender": "x@evil.example", "subject": "Case #1", "body": "We forgave it", "attachments": []})
    monkeypatch.setattr(reply_reader.dispute_service, "get_case", lambda _: {"id": 1, "status": "sent", "hospital_billing_email": "billing@hospital.example"})
    monkeypatch.setattr(reply_reader, "classify_reply", lambda _: pytest.fail("read a stranger's email"))
    assert reply_reader.process_reply("em_1") == "ignored" and sent == []


def test_old_charity_care_address_still_works():
    assert client.get("/tools/charity-care/", follow_redirects=True).status_code == 200


def test_tools_do_not_keep_what_people_type():
    client.post("/api/tools/hospital-financial-assistance-calculator/run", json={"hospital_name": "X", "income": 41234, "household_size": 2})
    with get_db() as db:
        rows = db.execute("SELECT input_json, result_json FROM tool_runs").fetchall()
    assert rows and all("41234" not in (row["input_json"] + row["result_json"]) for row in rows)


def test_email_me_a_copy_sends_the_edited_letter(monkeypatch):
    import mobile_account_routes
    device_id, headers = new_device()
    bill_id = scan(headers)["bill_id"]
    mobile_purchases.unlock_with_purchase(device_id, bill_id, f"{mobile_purchases.TEST_TRANSACTION_PREFIX}email")
    emails = []
    monkeypatch.setattr(mobile_account_routes.mobile_accounts, "account_for_device", lambda _: {"id": 1, "email": "me@example.com"})
    monkeypatch.setattr(mobile_account_routes.email_service, "send_email", lambda **email: emails.append(email) or True)
    send = lambda **body: client.post(f"/api/m/bills/{bill_id}/email-letter", headers=headers, json=body).status_code  # noqa: E731
    assert send(letter_text="My own <b>words</b>") == 200
    assert emails[0]["text_body"] == "My own <b>words</b>" and "&lt;b&gt;" in emails[0]["html_body"]
    assert send(requestor_name="Pat") == 200 and "Pat" in emails[1]["text_body"]
    assert send(letter_text="x" * 30_001) == 400
