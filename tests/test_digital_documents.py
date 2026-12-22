import config
import inbound_bills
import ocr_quality
import reply_reader
import scan_pipeline
from db import get_db
from validators import text_layer

TEXT = """Memorial Regional Hospital
99285 Emergency visit level 5   $4,520.00
71046 Chest X-ray 2 views   $850.00
Total charges $5,370.00"""


def test_text_layer_number_wins_over_a_misread_image_number():
    extracted = {"line_items": [
        {"cpt_code": "99285", "description": "ER visit", "charged_amount": 4250.00},
        {"cpt_code": "71046", "description": "Chest X-ray", "charged_amount": 850.00}]}
    fixed = text_layer.reconcile(extracted, TEXT)
    assert fixed == 1 and extracted["line_items"][0]["charged_amount"] == 4520.00
    assert extracted["line_items"][1]["charged_amount"] == 850.00 and not extracted["line_items"][1].get("needs_confirm")


def test_amount_that_is_nowhere_near_the_text_layer_goes_to_confirm():
    extracted = {"line_items": [{"cpt_code": "99285", "description": "ER visit", "charged_amount": 12.50}]}
    assert text_layer.reconcile(extracted, TEXT) == 0
    item = extracted["line_items"][0]
    assert item["needs_confirm"] and item["issue_kind"] == "text_layer_mismatch" and item["charged_amount"] == 12.50


def test_text_layer_is_cleaned_and_capped():
    assert text_layer.clean("a\x00b\x07c") == "abc"
    assert len(text_layer.clean("x" * (config.MAX_TEXT_LAYER_CHARS + 500))) == config.MAX_TEXT_LAYER_CHARS


def test_scan_passes_the_text_layer_and_records_the_input_kind(monkeypatch):
    seen = {}

    def fake_extract(images, text=None):
        seen["text"] = text
        return {"provider_name": "Memorial Regional Hospital", "total_charged": 5370.0, "total_patient_owes": 5370.0, "line_items": [
            {"cpt_code": "99285", "description": "ER visit", "quantity": 1, "charged_amount": 4250.0, "date_of_service": "2026-03-02"}]}

    monkeypatch.setattr(scan_pipeline, "extract_pages", fake_extract)
    bill_id, extracted, _ = scan_pipeline.run_scan([(b"pdf", "application/pdf")], "33021", None, None, text_layer=TEXT, input_kind="pdf_text")
    assert seen["text"].startswith("Memorial Regional Hospital")
    assert extracted["line_items"][0]["charged_amount"] == 4520.0
    with get_db() as db:
        assert db.execute("SELECT input_kind FROM bills WHERE id = ?", (bill_id,)).fetchone()["input_kind"] == "pdf_text"


def _device(device_id="dev1", zip_code="33021"):
    with get_db() as db:
        db.execute("INSERT INTO mobile_devices (device_id, token_hash, zip_code) VALUES (?, ?, ?)", (device_id, f"h-{device_id}", zip_code))
    return inbound_bills.address_for(device_id)


def _stub_mail(monkeypatch):
    monkeypatch.setattr(reply_reader, "fetch_inbound_email", lambda email_id: {"sender": "x@y.z", "subject": "bill", "body": "",
                        "attachments": [{"id": "a1", "content_type": "application/pdf"}, {"id": "a2", "content_type": "text/html"}]})
    monkeypatch.setattr(reply_reader, "fetch_attachment", lambda email_id, attachment_id: b"%PDF-bill")
    monkeypatch.setattr(scan_pipeline, "extract_pages", lambda images, text=None: {
        "provider_name": "Memorial Regional Hospital", "total_charged": 850.0, "total_patient_owes": 850.0, "line_items": [
            {"cpt_code": "71046", "description": "Chest X-ray", "quantity": 1, "charged_amount": 850.0, "date_of_service": "2026-03-02"}]})


def test_email_to_a_valid_address_creates_a_bill_the_device_can_see(monkeypatch):
    _stub_mail(monkeypatch)
    address = _device()
    assert address.startswith("bills+") and address.endswith("@billkarma.app")
    assert inbound_bills.address_for("dev1") == address  # stable
    assert inbound_bills.process("em1", [f"BillKarma <{address}>"]) == "created"
    with get_db() as db:
        assert db.execute("SELECT COUNT(*) AS n FROM bills WHERE input_kind = 'email'").fetchone()["n"] == 1
        assert db.execute("SELECT COUNT(*) AS n FROM bill_access_sessions WHERE session_id = 'dev1'").fetchone()["n"] == 1


def test_email_to_an_unknown_address_creates_nothing(monkeypatch):
    _stub_mail(monkeypatch)
    _device()
    assert inbound_bills.process("em2", ["bills+deadbeefcafe@billkarma.app"]) == "dropped"
    assert inbound_bills.process("em3", ["support@billkarma.app"]) == "dropped"
    with get_db() as db:
        assert db.execute("SELECT COUNT(*) AS n FROM bills").fetchone()["n"] == 0


def test_email_without_a_usable_attachment_and_over_the_daily_limit(monkeypatch):
    _stub_mail(monkeypatch)
    address = _device()
    monkeypatch.setattr(reply_reader, "fetch_inbound_email", lambda email_id: {"sender": "", "subject": "", "body": "", "attachments": []})
    assert inbound_bills.process("em4", [address]) == "no_attachment"
    monkeypatch.setattr(config, "INBOUND_MAX_PER_DAY", 2)
    assert inbound_bills.process("em5", [address]) == "no_attachment"
    assert inbound_bills.process("em6", [address]) == "rate_limited"


def test_quality_numbers_are_reported_per_input_kind(monkeypatch):
    _stub_mail(monkeypatch)
    inbound_bills.process("em7", [_device()])
    numbers = ocr_quality.weekly_numbers()["by_input_kind"]
    assert numbers["email"]["scans"] == 1 and numbers["photo"]["scans"] == 0


def test_webhook_routes_a_private_address_to_the_bill_maker_and_everything_else_to_replies(monkeypatch):
    from fastapi.testclient import TestClient
    from main import app
    client = TestClient(app)
    monkeypatch.setattr(config, "INBOUND_WEBHOOK_SECRET", "s3cret")
    _stub_mail(monkeypatch)
    address = _device()
    event = {"type": "email.received", "data": {"email_id": "em9", "to": [address]}}
    response = client.post("/api/webhooks/inbound-email?token=s3cret", json=event)
    assert response.status_code == 200 and response.json()["data"]["outcome"] == "created"
    monkeypatch.setattr(reply_reader, "process_reply", lambda email_id: "ignored")
    other = client.post("/api/webhooks/inbound-email?token=s3cret", json={"type": "email.received", "data": {"email_id": "em10", "to": ["disputes@billkarma.app"]}})
    assert other.json()["data"]["outcome"] == "ignored"
    assert client.post("/api/webhooks/inbound-email?token=wrong", json=event).status_code == 403


def test_mobile_scan_accepts_a_text_layer_and_settings_shows_the_address(monkeypatch):
    from fastapi.testclient import TestClient
    from main import app
    client = TestClient(app)
    seen = {}
    monkeypatch.setattr(scan_pipeline, "extract_pages", lambda images, text=None: seen.update(text=text) or {
        "provider_name": "Memorial Regional Hospital", "total_charged": 850.0, "total_patient_owes": 850.0, "line_items": [
            {"cpt_code": "71046", "description": "Chest X-ray", "quantity": 1, "charged_amount": 850.0, "date_of_service": "2026-03-02"}]})
    data = client.post("/api/m/device", json={"app_version": "1.0.0"}).json()["data"]
    headers = {"Authorization": f"Bearer {data['token']}"}
    response = client.post("/api/m/scan", files=[("pages", ("bill.pdf", b"%PDF", "application/pdf"))],
                           data={"zip_code": "33021", "text_layer": "71046 Chest X-ray $850.00"}, headers=headers)
    assert response.status_code == 200 and seen["text"] == "71046 Chest X-ray $850.00"
    with get_db() as db:
        assert db.execute("SELECT input_kind FROM bills ORDER BY id DESC LIMIT 1").fetchone()["input_kind"] == "pdf_text"
    address = client.get("/api/m/inbound-address", headers=headers).json()["data"]["address"]
    assert address.startswith("bills+") and client.get("/api/m/inbound-address", headers=headers).json()["data"]["address"] == address


# ---------------------------------------------------------------- an emailed bill never vanishes without a word

def _mail(monkeypatch, attachments, body=b"%PDF-bill"):
    monkeypatch.setattr(reply_reader, "fetch_inbound_email", lambda email_id: {"sender": "x@y.z", "subject": "secret subject", "body": "", "attachments": attachments})
    monkeypatch.setattr(reply_reader, "fetch_attachment", lambda email_id, attachment_id: body)


def _reasons(device_id="dev1"):
    return [note["reason"] for note in inbound_bills.notes_for(device_id)]


def test_each_email_that_makes_no_bill_says_why(monkeypatch):
    _stub_mail(monkeypatch)
    address = _device()
    _mail(monkeypatch, [])
    assert inbound_bills.process("n1", [address]) == "no_attachment"
    _mail(monkeypatch, [{"id": "a", "content_type": "text/html", "filename": "portal.html"}])
    assert inbound_bills.process("n2", [address]) == "no_attachment"
    _mail(monkeypatch, [{"id": "a", "content_type": "application/pdf"}], b"x" * (config.MAX_UPLOAD_SIZE_MB * 1024 * 1024 + 1))
    assert inbound_bills.process("n3", [address]) == "no_attachment"
    _mail(monkeypatch, [{"id": "a", "content_type": "application/pdf"}])

    def not_a_bill(*_a, **_k):
        raise ValueError("no charges")
    monkeypatch.setattr(scan_pipeline, "run_scan", not_a_bill)
    assert inbound_bills.process("n4", [address]) == "not_a_bill"
    assert _reasons() == ["unreadable", "too_big", "wrong_file", "no_attachment"]
    assert "secret" not in str(inbound_bills.notes_for("dev1"))


def test_a_reader_that_breaks_and_a_full_day_are_told_too_but_only_once_a_day(monkeypatch):
    import pytest
    _stub_mail(monkeypatch)
    address = _device()

    def broken(*_a, **_k):
        raise RuntimeError("reader down")
    monkeypatch.setattr(scan_pipeline, "run_scan", broken)
    with pytest.raises(RuntimeError):
        inbound_bills.process("b1", [address])
    assert inbound_bills.process("b1", [address]) == "duplicate"
    monkeypatch.setattr(config, "INBOUND_MAX_PER_DAY", 1)
    for number in range(5):
        assert inbound_bills.process(f"b2-{number}", [address]) == "rate_limited"
    assert _reasons() == ["daily_limit", "failed"]


def test_a_bill_that_worked_leaves_no_note_and_a_pdf_sent_as_a_plain_file_is_read(monkeypatch):
    _stub_mail(monkeypatch)
    address = _device()
    _mail(monkeypatch, [{"id": "a", "content_type": "application/octet-stream", "filename": "Statement.PDF"}])
    assert inbound_bills.process("ok1", [address]) == "created"
    assert _reasons() == []


def test_notes_belong_to_one_phone_and_can_be_closed():
    from fastapi.testclient import TestClient
    from main import app
    import mobile_auth
    client = TestClient(app)
    mine, other = mobile_auth.register_device("1.0"), mobile_auth.register_device("1.0")
    inbound_bills._note(mine["device_id"], "no_attachment")
    inbound_bills._note(mine["device_id"], "in_appeals", 7)
    me, them = ({"Authorization": f"Bearer {d['token']}"} for d in (mine, other))
    notes = client.get("/api/m/inbound-notes", headers=me).json()["data"]["notes"]
    assert [(n["reason"], n["appeal_id"]) for n in notes] == [("in_appeals", 7), ("no_attachment", None)] and notes[0]["received_on"]
    assert client.get("/api/m/inbound-notes", headers=them).json()["data"]["notes"] == []
    client.delete(f"/api/m/inbound-notes/{notes[0]['id']}", headers=them)
    assert len(client.get("/api/m/inbound-notes", headers=me).json()["data"]["notes"]) == 2
    client.delete(f"/api/m/inbound-notes/{notes[0]['id']}", headers=me)
    assert _reasons(mine["device_id"]) == ["no_attachment"]
    assert client.delete("/api/m/device", headers=me).status_code == 200
    assert _reasons(mine["device_id"]) == []


def test_a_changed_zip_is_the_one_emailed_bills_are_compared_with(monkeypatch):
    from fastapi.testclient import TestClient
    from main import app
    import mobile_auth
    client = TestClient(app)
    device = mobile_auth.register_device("1.0")
    headers = {"Authorization": f"Bearer {device['token']}"}
    client.post("/api/m/profile", json={"zip_code": "33021", "insurance_status": "insured"}, headers=headers)
    client.patch("/api/m/profile", json={"zip_code": "92103"}, headers=headers)
    _stub_mail(monkeypatch)
    seen = []
    monkeypatch.setattr(scan_pipeline, "run_scan", lambda images, zip_code, *a, **k: seen.append(zip_code) or (999, None, None))
    monkeypatch.setattr(inbound_bills, "grant_bill_access", lambda *a: None)
    monkeypatch.setattr(inbound_bills.mobile_accounts, "share_bill_with_account", lambda *a: None)
    inbound_bills.process("z1", [inbound_bills.address_for(device["device_id"])])
    assert seen == ["92103"]
    with get_db() as db:
        assert db.execute("SELECT insurance_status FROM mobile_devices WHERE device_id = ?", (device["device_id"],)).fetchone()[0] == "insured"
