"""Insurance denial appeals in the app: reading the denial, the deadline, the case, the letter, paying for it, mailing it,
and deleting it. The reader is replaced by a fixed result; Lob and Stripe by the fakes the mail tests use."""

import io
import os
from datetime import date, timedelta

import pytest
from PIL import Image
from pypdf import PdfReader

import appeal_case_letter
import appeal_reader
import appeal_rules as rules
import compliance
import config
import device_appeals
import insurer_stats
import mail_orders
from db import get_db
from tests.test_mail_orders import FakeLob, FakeStripe, SENDER, pay  # noqa: F401
from tests.test_mobile_routes import client, mobile_setup, new_device, scan  # noqa: F401

INSURER = {"name": "Ambetter from Superior HealthPlan", "line1": "PO Box 10341", "line2": "", "city": "Van Nuys", "state": "CA", "zip": "91410"}


def jpeg(color="white") -> bytes:
    out = io.BytesIO()
    Image.new("RGB", (60, 80), color).save(out, "JPEG")
    return out.getvalue()


def denial(**changes) -> dict:
    letter_day = (device_appeals._today() - timedelta(days=15)).isoformat()
    return {"document_kind": "denial_letter", "insurer_name": "Ambetter from Superior HealthPlan", "insurer_state": "TX",
            "plan_type_hint": "individual", "patient_name": "Alex Rivera", "member_id": "U12345678901", "group_number": "G-778",
            "claim_number": "CLM-2026-88812", "provider_name": "Harbor View Imaging", "service_description": "MRI of the lower back",
            "service_date": "2026-11-02", "letter_date": letter_day, "amount_billed": 2840, "amount_denied": 2840, "plan_paid": 0,
            "denial_codes": ["CO-50"], "denial_reason_text": "The service is not medically necessary.",
            "appeal_address": "Appeals Unit, PO Box 10341, Van Nuys, CA 91410", "appeal_fax": "1-866-555-0142", **changes}


@pytest.fixture
def appeals_on(monkeypatch, tmp_path):
    monkeypatch.setattr(config, "APP_APPEALS_ENABLED", True)
    monkeypatch.setattr(config, "PRIVATE_UPLOAD_DIR", str(tmp_path))
    found = {"value": denial()}

    def read(pages, kind=None):
        result = appeal_reader.clean(found["value"])
        if result["document_kind"] == "not_insurance":
            raise appeal_reader.NotInsurance()
        return result
    monkeypatch.setattr(appeal_reader, "read", read)
    return found


@pytest.fixture
def device(appeals_on):
    return new_device()


def scan_denial(headers, pages=1) -> dict:
    files = [("pages", (f"p{i}.jpg", jpeg(), "image/jpeg")) for i in range(pages)]
    response = client.post("/api/m/appeals/scan", files=files, data={"kind": "denial_letter"}, headers=headers)
    assert response.status_code == 200, response.text
    return response.json()["data"]


def add_pages(headers, appeal_id, role="doctor_letter", count=1):
    files = [("pages", (f"d{i}.jpg", jpeg("gray"), "image/jpeg")) for i in range(count)]
    return client.post(f"/api/m/appeals/{appeal_id}/files", files=files, data={"role": role}, headers=headers)


def event(headers, appeal_id, **payload):
    return client.post(f"/api/m/appeals/{appeal_id}/events", json=payload, headers=headers)


def unlock(headers, appeal_id, transaction="test_tx1"):
    return client.post(f"/api/m/appeals/{appeal_id}/unlock", json={"transaction_id": transaction}, headers=headers)


def write(headers, appeal_id, attachments=(), **extra):
    payload = {"name": "Alex Rivera", "member_id": "U12345678901", "claim_number": "CLM-2026-88812", "attachments": list(attachments), **extra}
    response = client.post(f"/api/m/appeals/{appeal_id}/letter", json=payload, headers=headers)
    assert response.status_code == 200, response.text
    return response.json()["data"]


# ── The rules ─────────────────────────────────────────────────────────────────

@pytest.mark.parametrize("codes, category", [
    (["CO-50"], "necessity"), (["CO-197"], "prior_auth"), (["CO-16"], "provider_paperwork"), (["PR-1"], "patient_share"),
    (["CO-18"], "duplicate"), (["CO-29"], "timely_filing"), (["PR-204"], "not_covered"), (["CO-242"], "out_of_network"),
])
def test_denial_codes_map_to_what_happened(codes, category):
    assert rules.classify(codes, "", None, None)[0] == category


def test_wording_is_used_when_there_is_no_code_and_unknown_stays_unsure():
    assert rules.classify([], "This is not medically necessary", None, None)[0] == "necessity"
    category, confidence, _ = rules.classify([], "", 0, 500)
    assert category == "other" and confidence < 0.5


def test_who_acts_depends_on_the_reason_and_urgency_wins():
    assert rules.result_for("necessity", "post_service") == "appeal"
    assert rules.result_for("necessity", "urgent") == "urgent"
    assert rules.result_for("provider_paperwork", "post_service") == "provider_fix"
    assert rules.result_for("patient_share", "urgent") == "not_a_denial"
    assert rules.provider_is_responsible(["CO-16"]) and not rules.provider_is_responsible(["PR-1"])


def test_deadlines_follow_the_plan_and_an_earlier_printed_date_wins():
    letter = date(2026, 12, 3)
    assert rules.appeal_deadline("individual", letter, None)[0] == date(2027, 6, 1)
    assert rules.appeal_deadline("employer", letter, None)[0] == date(2027, 6, 1)
    assert rules.appeal_deadline("medicare_advantage", letter, None)[0] == date(2027, 2, 6)
    assert rules.appeal_deadline("medicare", letter, None)[0] == letter + timedelta(days=120)
    assert rules.appeal_deadline("unknown", letter, None)[0] == letter + timedelta(days=60)
    assert rules.appeal_deadline("individual", letter, date(2027, 1, 10)) == (date(2027, 1, 10), "The deadline your letter gives.")
    assert rules.appeal_deadline("individual", letter, date(2028, 1, 1))[0] == date(2027, 6, 1)
    assert rules.appeal_deadline("individual", None, None)[0] is None


def test_decision_and_review_clocks():
    sent = date(2026, 12, 18)
    assert rules.decision_due("urgent", sent) == date(2026, 12, 21)
    assert rules.decision_due("pre_service", sent) == date(2027, 1, 17)
    assert rules.decision_due("post_service", sent) == date(2027, 2, 16)
    assert rules.next_level_deadline("individual", sent) == date(2027, 4, 17)
    assert rules.next_level_deadline("medicare_advantage", sent) is None  # Medicare Advantage sends it on by itself


# ── What the reader returns is cleaned before it's kept ────────────────────────

def test_reader_output_is_cleaned():
    found = appeal_reader.clean({"insurer_name": "  Aetna  ", "amount_denied": "$1,204.50", "letter_date": "12/03/2026",
                                 "denial_codes": ["co-50", "junk code that is far too long", "PR 1", "co-50", "N130"],
                                 "plan_type_hint": "spaceship", "printed_appeal_days": "180", "member_id": "W" * 500,
                                 "insurer_state": "Texas", "document_kind": "poem"})
    assert found["insurer_name"] == "Aetna" and found["amount_denied"] == 1204.5 and found["letter_date"] == "2026-12-03"
    assert found["denial_codes"] == ["CO-50", "PR-1", "N130"]
    assert found["plan_type_hint"] is None and found["insurer_state"] is None and found["document_kind"] == "denial_letter"
    assert found["printed_appeal_days"] == 180 and len(found["member_id"]) == 40
    assert appeal_reader.clean({"denial_codes": "CO-50, CO-16"})["denial_codes"] == ["CO-50", "CO-16"]  # a string, not a list
    assert appeal_reader.clean({"printed_appeal_days": 9000, "amount_denied": -5})["printed_appeal_days"] is None


# ── Real data: CMS denial rates and state offices ─────────────────────────────

def test_insurer_stats_come_from_the_cms_file_with_their_scope():
    overall = insurer_stats.national()
    assert overall and 0.05 < overall["denial_rate"] < 0.4 and overall["insurers"] > 50
    stats = insurer_stats.for_insurer("Blue Cross Blue Shield of Texas", "TX")
    assert stats["state"] == "TX" and stats["comparison"] in ("higher", "lower", "about the same")
    assert stats["scope"] == "Its HealthCare.gov plans" and stats["source_url"].startswith("https://www.cms.gov/")
    assert insurer_stats.for_insurer("Zzyzx Mutual of Nowhere", "TX") is None


def test_state_help_is_written_for_people_not_codes():
    help_ = insurer_stats.state_help("ny")
    assert help_["state"] == "NY" and help_["regulator"] and help_["phone"]
    assert help_["external_review_process"].startswith("If your plan says no again")
    assert "CMS-listed" not in (insurer_stats.state_help("TX")["consumer_assistance"] or "")
    assert insurer_stats.state_help("ZZ") is None
    assert len(insurer_stats.all_states()) == 51


def test_intro_uses_the_loaded_numbers(device):
    data = client.get("/api/m/appeals/intro", headers=device[1]).json()["data"]
    assert data["enabled"] is True and len(data["facts"]) == 3
    assert data["facts"][0]["number"] == f"{round(insurer_stats.national()['denial_rate'] * 100)}%"


# ── Scanning and checking the denial ──────────────────────────────────────────

def test_scan_reads_the_denial_and_keeps_only_the_last_four_of_ids(device):
    data = scan_denial(device[1])
    assert data["category"] == "necessity" and data["result"] == "appeal"
    assert data["deadline"]["days_left"] == 165
    assert data["private"]["member_id"] == "U12345678901"  # back to the phone once
    with get_db() as db:
        row = dict(db.execute("SELECT * FROM device_appeals WHERE id = ?", (data["id"],)).fetchone())
    assert "U12345678901" not in str(row) and "CLM-2026-88812" not in str(row) and "Alex Rivera" not in str(row)
    assert row["member_id_last4"] == "8901"
    assert [item["role"] for item in data["files"]] == ["denial"]
    assert data["insurer_stats"]["state"] == "TX" and data["state_help"]["state"] == "TX"


def test_appeals_are_hidden_until_switched_on(monkeypatch):
    monkeypatch.setattr(config, "APP_APPEALS_ENABLED", False)
    _, headers = new_device()
    files = [("pages", ("p.jpg", jpeg(), "image/jpeg"))]
    assert client.post("/api/m/appeals/scan", files=files, headers=headers).status_code == 503
    assert client.get("/api/m/appeals", headers=headers).json()["data"]["enabled"] is False


def test_something_that_isnt_a_denial_is_turned_away(device, appeals_on):
    appeals_on["value"] = {"document_kind": "not_insurance"}
    files = [("pages", ("p.jpg", jpeg(), "image/jpeg"))]
    assert client.post("/api/m/appeals/scan", files=files, headers=device[1]).status_code == 422


def test_only_images_and_pdfs_are_read_and_only_images_are_kept(device):
    files = [("pages", ("x.txt", b"hello", "text/plain"))]
    assert client.post("/api/m/appeals/scan", files=files, headers=device[1]).status_code == 400
    appeal = scan_denial(device[1])
    pdf = [("pages", ("x.pdf", b"%PDF-1.4 fake", "application/pdf"))]
    assert client.post(f"/api/m/appeals/{appeal['id']}/files", files=pdf, data={"role": "records"}, headers=device[1]).status_code == 400
    assert add_pages(device[1], appeal["id"], role="selfie").status_code == 400


def test_the_person_corrects_the_details_and_the_deadline_follows(device):
    appeal = scan_denial(device[1])
    response = client.patch(f"/api/m/appeals/{appeal['id']}", json={"plan_type": "medicare_advantage", "timing": "urgent"}, headers=device[1])
    data = response.json()["data"]
    assert data["plan_type"] == "medicare_advantage" and data["result"] == "urgent"
    assert data["deadline"]["days_left"] == 65 - 15
    assert client.patch(f"/api/m/appeals/{appeal['id']}", json={"plan_type": "spaceship"}, headers=device[1]).status_code == 400
    data = client.patch(f"/api/m/appeals/{appeal['id']}", json={"category": "prior_auth"}, headers=device[1]).json()["data"]
    assert data["category"] == "prior_auth"


def test_typing_it_in_works_without_a_letter(device):
    payload = {"insurer_name": "Aetna", "service_description": "Knee surgery", "plan_type": "employer", "timing": "pre_service",
               "category": "prior_auth", "letter_date": device_appeals._today().isoformat()}
    data = client.post("/api/m/appeals/manual", json=payload, headers=device[1]).json()["data"]
    assert data["category"] == "prior_auth" and data["deadline"]["days_left"] == 180 and data["files"] == []
    assert client.post("/api/m/appeals/manual", json={"insurer_name": " "}, headers=device[1]).status_code == 400


def test_one_device_cannot_see_or_change_anothers_appeal(device):
    appeal = scan_denial(device[1])
    _, other = new_device()
    assert client.get(f"/api/m/appeals/{appeal['id']}", headers=other).status_code == 404
    assert client.patch(f"/api/m/appeals/{appeal['id']}", json={"timing": "urgent"}, headers=other).status_code == 404
    assert client.get(f"/api/m/appeals/{appeal['id']}/files/{appeal['files'][0]['id']}", headers=other).status_code == 404
    assert client.delete(f"/api/m/appeals/{appeal['id']}", headers=other).status_code == 404
    assert client.get("/api/m/appeals", headers=other).json()["data"]["appeals"] == []


# ── Building the case ─────────────────────────────────────────────────────────

def test_pages_are_added_shown_and_removed(device):
    appeal = scan_denial(device[1])
    data = add_pages(device[1], appeal["id"], count=2).json()["data"]
    doctor = [item for item in data["files"] if item["role"] == "doctor_letter"]
    assert len(doctor) == 2 and next(item for item in data["strong_case"] if item["key"] == "doctor_letter")["have"]
    image = client.get(f"/api/m/appeals/{appeal['id']}/files/{doctor[0]['id']}", headers=device[1])
    assert image.status_code == 200 and image.headers["content-type"] == "image/jpeg"
    data = client.delete(f"/api/m/appeals/{appeal['id']}/files/{doctor[0]['id']}", headers=device[1]).json()["data"]
    assert len(data["files"]) == 2


def test_an_appeal_holds_a_limited_number_of_pages(device, monkeypatch):
    monkeypatch.setattr(config, "APPEAL_MAX_FILES", 2)
    appeal = scan_denial(device[1])
    assert add_pages(device[1], appeal["id"]).status_code == 200
    assert add_pages(device[1], appeal["id"]).status_code == 400


def test_the_doctor_request_is_free_and_names_the_deadline(device):
    appeal = scan_denial(device[1])
    text = client.post(f"/api/m/appeals/{appeal['id']}/doctor-request", json={"name": "Alex Rivera"}, headers=device[1]).json()["data"]["text"]
    assert "Ambetter" in text and "MRI of the lower back" in text and "Alex Rivera" in text
    assert "They wrote: \u201cThe service is not medically necessary.\u201d" in text


def test_steps_go_in_order(device):
    appeal_id = scan_denial(device[1])["id"]
    assert event(device[1], appeal_id, kind="decision", decision="paid").status_code == 409
    assert event(device[1], appeal_id, kind="sent", channel="mail").status_code == 400  # only our mailing marks that
    assert event(device[1], appeal_id, kind="sent", channel="fax", on=(device_appeals._today() + timedelta(days=2)).isoformat()).status_code == 400
    data = event(device[1], appeal_id, kind="sent", channel="fax").json()["data"]
    assert data["current_step"] == "decision" and data["decision_due"] == (device_appeals._today() + timedelta(days=60)).isoformat()
    assert event(device[1], appeal_id, kind="next_level").status_code == 409
    data = event(device[1], appeal_id, kind="decision", decision="no").json()["data"]
    assert data["current_step"] == "next_level" and data["next_level"]["deadline"]
    data = event(device[1], appeal_id, kind="next_level").json()["data"]
    assert data["next_level"]["asked_on"] == device_appeals._today().isoformat()


def test_a_paid_decision_records_the_amount(device):
    appeal_id = scan_denial(device[1])["id"]
    event(device[1], appeal_id, kind="sent", channel="portal")
    data = event(device[1], appeal_id, kind="decision", decision="partial", amount_paid=1200).json()["data"]
    assert data["decision"] == "partial" and data["amount_paid"] == 1200


# ── The letter, and paying for it ─────────────────────────────────────────────

def test_before_unlocking_only_the_opening_shows(device):
    appeal_id = scan_denial(device[1])["id"]
    data = write(device[1], appeal_id)
    assert data["locked"] is True and "Alex Rivera" in data["preview"] and "45 CFR" not in data["preview"]
    assert client.post(f"/api/m/appeals/{appeal_id}/pdf", json={"letter_text": "x", "attachments": []}, headers=device[1]).status_code == 402


def test_the_letter_speaks_for_the_person_and_lists_only_what_is_attached(device):
    appeal = scan_denial(device[1])
    unlock(device[1], appeal["id"])
    doctor_id = add_pages(device[1], appeal["id"]).json()["data"]["files"][-1]["id"]
    bare = write(device[1], appeal["id"])["letter_text"]
    assert "Attached:" not in bare and "letter from my doctor" not in bare.lower()
    text = write(device[1], appeal["id"], attachments=[appeal["files"][0]["id"], doctor_id])["letter_text"]
    assert "I am writing to appeal" in text and "45 CFR 147.136" in text and "U12345678901" in text
    assert "- The denial letter or statement (1 page)" in text and "(1 page)" in text.split("Attached:")[1]
    assert "on behalf of" not in text.lower() and "representative" not in text.lower()
    assert "at the address below" not in text


def test_an_urgent_appeal_asks_for_a_fast_decision(device):
    appeal_id = scan_denial(device[1])["id"]
    client.patch(f"/api/m/appeals/{appeal_id}", json={"timing": "urgent"}, headers=device[1])
    unlock(device[1], appeal_id)
    assert "72 hours" in write(device[1], appeal_id)["letter_text"]


def test_service_names_read_naturally_mid_sentence():
    assert appeal_case_letter._in_sentence("Knee surgery") == "knee surgery"
    assert appeal_case_letter._in_sentence("MRI of the knee") == "MRI of the knee"
    assert appeal_case_letter._in_sentence("Humira") == "Humira"


def test_one_purchase_unlocks_one_appeal_or_one_bill(device):
    first, second = scan_denial(device[1])["id"], scan_denial(device[1])["id"]
    assert unlock(device[1], first).status_code == 200
    assert unlock(device[1], second).status_code == 409
    bill_id = scan(device[1])["bill_id"]
    used = client.post(f"/api/m/bills/{bill_id}/unlock", json={"transaction_id": "test_tx1"}, headers=device[1])
    assert used.status_code == 409
    assert client.post(f"/api/m/appeals/{second}/unlock", json={}, headers=device[1]).status_code == 402


def test_the_pdf_has_the_letter_and_the_pages(device):
    appeal = scan_denial(device[1])
    unlock(device[1], appeal["id"])
    text = write(device[1], appeal["id"], attachments=[appeal["files"][0]["id"]])["letter_text"]
    response = client.post(f"/api/m/appeals/{appeal['id']}/pdf", json={"letter_text": text, "attachments": [appeal["files"][0]["id"]]},
                           headers=device[1])
    assert response.status_code == 200 and response.content.startswith(b"%PDF")
    from pypdf import PdfReader
    assert len(PdfReader(io.BytesIO(response.content)).pages) == 3  # two letter pages and the denial
    assert client.post(f"/api/m/appeals/{appeal['id']}/pdf", json={"letter_text": text, "attachments": [99999]},
                       headers=device[1]).status_code == 400


# ── Mailing it for them ───────────────────────────────────────────────────────

class AppealLob(FakeLob):
    def __init__(self):
        super().__init__()
        self.descriptions, self.pdfs = {}, {}

    def create_letter(self, pdf, sender, recipient, order_id, description="Billing letter"):
        self.descriptions[order_id] = description
        self.pdfs[order_id] = pdf
        return super().create_letter(pdf, sender, recipient, order_id)


@pytest.fixture
def mailing(monkeypatch, device):
    import lob_client
    import mobile_mail_routes
    import payment
    lob, stripe = AppealLob(), FakeStripe()
    for name in ("create_letter", "find_letter", "get_letter", "cancel_letter", "verify_address"):
        monkeypatch.setattr(lob_client, name, getattr(lob, name))
    mobile_mail_routes._checked.clear()
    for key, value in {"MAIL_LETTERS_ENABLED": True, "LOB_API_KEY": "test_x", "STRIPE_SECRET_KEY": "sk_test_x",
                       "STRIPE_WEBHOOK_SECRET": "", "DEBUG": True}.items():
        monkeypatch.setattr(config, key, value)

    monkeypatch.setattr(payment, "create_mail_checkout", stripe.checkout)
    monkeypatch.setattr(payment, "get_session", lambda session_id: stripe.sessions[session_id])
    monkeypatch.setattr(payment, "issue_refund_for_checkout_session", stripe.refund)
    appeal = scan_denial(device[1])
    unlock(device[1], appeal["id"])
    return {"lob": lob, "stripe": stripe, "headers": device[1], "appeal": appeal}


def mail_preview(m, attachments):
    letter = write(m["headers"], m["appeal"]["id"], attachments=attachments, sender=SENDER, recipient=INSURER)["letter_text"]
    payload = {"letter_text": letter, "sender": SENDER, "recipient": INSURER, "attachments": attachments}
    response = client.post(f"/api/m/appeals/{m['appeal']['id']}/mail-preview", json=payload, headers=m["headers"])
    assert response.status_code == 200, response.text
    return response.json()["data"], payload


def place_order(m, attachments, **changes):
    preview, payload = mail_preview(m, attachments)
    body = {**payload, "letter_text": preview["letter_text"], "consent_version": config.MAIL_CONSENT_VERSION,
            "price_cents": preview["price_cents"], **changes}
    return client.post(f"/api/m/appeals/{m['appeal']['id']}/mail-orders", json=body, headers=m["headers"])


def test_mail_options_split_the_insurers_appeals_address(mailing):
    data = client.get(f"/api/m/appeals/{mailing['appeal']['id']}/mail-options", headers=mailing["headers"]).json()["data"]
    assert data["enabled"] and data["recipient"] == {"line1": "PO Box 10341", "line2": "", "city": "Van Nuys", "state": "CA", "zip": "91410"}
    assert data["po_box"] is True and data["fax"] == "1-866-555-0142"


def test_bigger_envelopes_cost_more_and_there_is_a_page_limit(mailing, monkeypatch):
    first_page = mailing["appeal"]["files"][0]["id"]
    small, _ = mail_preview(mailing, [first_page])
    assert small["price_cents"] == config.MAIL_LETTER_PRICE_CENTS and small["pages"] == small["letter_pages"] + 1
    extra = add_pages(mailing["headers"], mailing["appeal"]["id"], role="records", count=5).json()["data"]["files"]
    big, _ = mail_preview(mailing, [item["id"] for item in extra] + [first_page])
    assert big["pages"] >= config.APPEAL_MAIL_LARGE_FROM_PAGES and big["price_cents"] == config.APPEAL_MAIL_LARGE_PRICE_CENTS
    monkeypatch.setattr(config, "APPEAL_MAIL_MAX_PAGES", 4)
    assert place_order(mailing, [item["id"] for item in extra]).status_code == 400


def test_paying_mails_the_letter_with_its_pages_and_marks_the_appeal_sent(mailing):
    first_page = mailing["appeal"]["files"][0]["id"]
    response = place_order(mailing, [first_page])
    assert response.status_code == 200, response.text
    order_id = response.json()["data"]["order_id"]
    session = next(iter(mailing["stripe"].sessions.values()))
    assert session["amount_total"] == config.MAIL_LETTER_PRICE_CENTS
    pay(mailing["stripe"], order_id)
    assert mailing["lob"].descriptions[order_id] == "Insurance appeal"
    from pypdf import PdfReader
    pdf = PdfReader(io.BytesIO(mailing["lob"].pdfs[order_id]))
    assert len(pdf.pages) == mail_orders.get_order(order_id)["pages"]
    data = client.get(f"/api/m/appeals/{mailing['appeal']['id']}", headers=mailing["headers"]).json()["data"]
    assert data["sent_on"] == device_appeals._today().isoformat() and data["sent_channel"] == "mail"
    assert place_order(mailing, []).status_code == 409  # already sent (and the denial photos are gone)


def test_a_changed_price_or_missing_consent_is_refused(mailing):
    first_page = mailing["appeal"]["files"][0]["id"]
    assert place_order(mailing, [first_page], price_cents=1).status_code == 409
    assert place_order(mailing, [first_page], consent_version="old").status_code == 400


def test_a_page_deleted_before_printing_refunds_instead_of_mailing(mailing):
    page = add_pages(mailing["headers"], mailing["appeal"]["id"]).json()["data"]["files"][-1]
    order_id = place_order(mailing, [page["id"]]).json()["data"]["order_id"]
    os.remove(next(item["path"] for item in device_appeals.files(mailing["appeal"]["id"]) if item["id"] == page["id"]))
    pay(mailing["stripe"], order_id)
    assert order_id not in mailing["lob"].created and mailing["stripe"].refunds
    data = client.get(f"/api/m/appeals/{mailing['appeal']['id']}", headers=mailing["headers"]).json()["data"]
    assert data["sent_on"] is None


def test_a_refunded_purchase_locks_the_appeal_again(mailing):
    import mobile_purchases
    mobile_purchases._mark_refunded("test_tx1")
    data = client.get(f"/api/m/appeals/{mailing['appeal']['id']}", headers=mailing["headers"]).json()["data"]
    assert data["unlocked"] is False


# ── Deleting ──────────────────────────────────────────────────────────────────

def test_deleting_an_appeal_removes_its_pages_and_the_letter_text(mailing):
    first_page = mailing["appeal"]["files"][0]["id"]
    order_id = place_order(mailing, [first_page]).json()["data"]["order_id"]
    paths = [item["path"] for item in device_appeals.files(mailing["appeal"]["id"])]
    response = client.delete(f"/api/m/appeals/{mailing['appeal']['id']}", headers=mailing["headers"])
    assert response.status_code == 200 and response.json()["data"]["deleted"] is True
    assert not any(os.path.exists(path) for path in paths)
    order = mail_orders.get_order(order_id)
    assert order["status"] == "expired" and order["letter_text"] is None and order["recipient_json"] is None
    assert client.get(f"/api/m/appeals/{mailing['appeal']['id']}", headers=mailing["headers"]).status_code == 404


def test_deleting_the_device_deletes_its_appeals(device):
    appeal = scan_denial(device[1])
    path = device_appeals.files(appeal["id"])[0]["path"]
    assert client.delete("/api/m/device", headers=device[1]).status_code == 200
    with get_db() as db:
        assert db.execute("SELECT COUNT(*) FROM device_appeals").fetchone()[0] == 0
    assert not os.path.exists(path)


def test_old_appeals_are_purged(device):
    appeal = scan_denial(device[1])
    with get_db() as db:
        db.execute("UPDATE device_appeals SET updated_at = datetime('now', '-500 days'), created_at = datetime('now', '-500 days')")
    compliance.purge_old_data()
    with get_db() as db:
        assert db.execute("SELECT COUNT(*) FROM device_appeals WHERE id = ?", (appeal["id"],)).fetchone()[0] == 0


# ── Found in review ───────────────────────────────────────────────────────────

def test_refunding_a_stale_checkout_leaves_the_mailed_letter_sent(mailing):
    first_page = mailing["appeal"]["files"][0]["id"]
    stale = place_order(mailing, [first_page]).json()["data"]["order_id"]
    mailed = place_order(mailing, [first_page]).json()["data"]["order_id"]
    pay(mailing["stripe"], mailed)
    pay(mailing["stripe"], stale)  # the old tab, paid late: refunded, never printed
    assert mail_orders.get_order(stale)["status"] == "refunded"
    data = client.get(f"/api/m/appeals/{mailing['appeal']['id']}", headers=mailing["headers"]).json()["data"]
    assert data["sent_on"] and data["sent_channel"] == "mail"
    assert place_order(mailing, []).status_code == 409


def test_a_letter_returned_to_sender_can_be_mailed_again(mailing, monkeypatch):
    from tests.test_mail_orders import lob_event
    monkeypatch.setattr(config, "LOB_WEBHOOK_SECRET", "lob-secret")
    first_page = mailing["appeal"]["files"][0]["id"]
    order_id = place_order(mailing, [first_page]).json()["data"]["order_id"]
    pay(mailing["stripe"], order_id)
    assert lob_event(order_id, "letter.certified.returned_to_sender").status_code == 200
    assert mail_orders.get_order(order_id)["status"] == "returned"
    data = client.get(f"/api/m/appeals/{mailing['appeal']['id']}", headers=mailing["headers"]).json()["data"]
    assert data["sent_on"] is None and data["decision_due"] is None
    assert place_order(mailing, []).status_code == 200  # the denial photos went with the first letter


def test_medicaid_plans_decide_in_30_days():
    sent = date(2026, 12, 18)
    assert rules.decision_due("post_service", sent, "medicaid") == date(2027, 1, 17)
    assert rules.decision_due("urgent", sent, "medicaid") == date(2026, 12, 21)
    assert rules.decision_due("post_service", sent, "employer") == date(2027, 2, 16)


def test_a_bad_manual_entry_leaves_nothing_behind(device):
    response = client.post("/api/m/appeals/manual", json={"insurer_name": "Aetna", "plan_type": "spaceship"}, headers=device[1])
    assert response.status_code == 400
    assert client.get("/api/m/appeals", headers=device[1]).json()["data"]["appeals"] == []


def test_kept_pages_must_really_be_images_and_are_shrunk(device, monkeypatch):
    appeal_id = scan_denial(device[1])["id"]
    fake = [("pages", ("p.jpg", b"%PDF-1.4 not a photo", "image/jpeg"))]
    assert client.post(f"/api/m/appeals/{appeal_id}/files", files=fake, data={"role": "records"}, headers=device[1]).status_code == 400
    out = io.BytesIO()
    Image.new("RGB", (5000, 3000), "white").save(out, "PNG")
    big = [("pages", ("big.png", out.getvalue(), "image/png"))]
    data = client.post(f"/api/m/appeals/{appeal_id}/files", files=big, data={"role": "records"}, headers=device[1]).json()["data"]
    kept = data["files"][-1]
    assert kept["mime_type"] == "image/jpeg"
    image = client.get(f"/api/m/appeals/{appeal_id}/files/{kept['id']}", headers=device[1]).content
    assert max(Image.open(io.BytesIO(image)).size) == config.APPEAL_PAGE_MAX_SIDE


def test_adding_pages_is_rate_limited(device, monkeypatch):
    monkeypatch.setattr(config, "APPEAL_FILE_UPLOADS_PER_HOUR", 1)
    appeal_id = scan_denial(device[1])["id"]
    assert add_pages(device[1], appeal_id).status_code == 200
    assert add_pages(device[1], appeal_id).status_code == 429


def test_oversized_appeal_uploads_are_refused_before_reading(device):
    headers = {**device[1], "content-type": "multipart/form-data; boundary=x", "content-length": str(500 * 1024 * 1024)}
    assert client.post("/api/m/appeals/scan", content=b"--x--", headers=headers).status_code == 413


def test_a_purchase_already_claimed_cannot_unlock_a_bill_too(device):
    import mobile_purchases
    appeal_id = scan_denial(device[1])["id"]
    bill_id = scan(device[1])["bill_id"]
    assert mobile_purchases._claim("iap:test_race")  # the appeal request got there first
    used = client.post(f"/api/m/bills/{bill_id}/unlock", json={"transaction_id": "test_race"}, headers=device[1])
    assert used.status_code == 409
    assert unlock(device[1], appeal_id, "test_race").status_code == 409


# ── The denial's photos go once the letter has gone out ───────────────────────

def test_sharing_the_pdf_deletes_the_denial_photos_but_not_other_pages(device):
    appeal = scan_denial(device[1])
    denial_path = device_appeals.files(appeal["id"])[0]["path"]
    add_pages(device[1], appeal["id"])
    assert client.post(f"/api/m/appeals/{appeal['id']}/shared", headers=device[1]).status_code == 402  # nothing to share yet
    unlock(device[1], appeal["id"])
    data = client.post(f"/api/m/appeals/{appeal['id']}/shared", headers=device[1]).json()["data"]
    assert [item["role"] for item in data["files"]] == ["doctor_letter"]
    assert data["denial_pages_removed_on"] == device_appeals._today().isoformat()
    assert not os.path.exists(denial_path)
    assert client.post(f"/api/m/appeals/{appeal['id']}/shared", headers=device[1]).status_code == 200  # sharing again is fine


def test_mailing_deletes_the_denial_photos_once_the_letter_is_on_its_way(mailing):
    first_page = mailing["appeal"]["files"][0]["id"]
    path = device_appeals.files(mailing["appeal"]["id"])[0]["path"]
    order_id = place_order(mailing, [first_page]).json()["data"]["order_id"]
    assert os.path.exists(path)  # still needed until it's paid for and printed
    pay(mailing["stripe"], order_id)
    assert len(PdfReader(io.BytesIO(mailing["lob"].pdfs[order_id])).pages) == mail_orders.get_order(order_id)["pages"]
    assert os.path.exists(path)  # it can still be canceled, and then the pages have to go with the next letter
    import mail_tracking
    mail_tracking._record_step(mail_orders.get_order(order_id), "in_transit", mail_orders.stamp())
    assert not os.path.exists(path) and device_appeals.files(mailing["appeal"]["id"]) == []


# ── Switching appeals on and off from /ops/flags ──────────────────────────────

import feature_flags  # noqa: E402

OPS = {"x-admin-token": "ops-secret"}


@pytest.fixture
def ops(monkeypatch):
    monkeypatch.setattr(config, "ADMIN_API_TOKEN", "ops-secret")


def switch(name, mode):
    assert client.post(f"/ops/flags/{name}/mode", data={"mode": mode}, headers=OPS, follow_redirects=False).status_code == 303


def test_the_ops_page_needs_the_admin_token(monkeypatch):
    monkeypatch.setattr(config, "ADMIN_API_TOKEN", "ops-secret")
    assert client.get("/ops/flags").status_code == 403
    assert client.post("/ops/flags/appeals/mode", data={"mode": "off"}).status_code == 403
    assert feature_flags.state("appeals")["set_here"] is False


def test_a_flag_follows_its_environment_variable_until_set_here(ops, monkeypatch):
    monkeypatch.setattr(config, "APP_APPEALS_ENABLED", True)
    page = client.get("/ops/flags", headers=OPS)
    text = " ".join(page.text.split())
    assert page.status_code == 200 and "Appeals tab: on for everyone" in text and "Following its environment variable" in text
    switch("appeals", "off")
    assert feature_flags.is_on("appeals", "any") is False  # takes effect at once: setting it clears the cache
    assert "Appeals tab: off" in " ".join(client.get("/ops/flags", headers=OPS).text.split())
    assert client.post("/ops/flags/appeals/mode", data={"mode": "sideways"}, headers=OPS).status_code == 400
    assert client.post("/ops/flags/nonsense/mode", data={"mode": "on"}, headers=OPS).status_code == 400


def test_off_stops_new_appeals_but_people_keep_theirs(device, ops):
    appeal = scan_denial(device[1])
    unlock(device[1], appeal["id"])
    switch("appeals", "off")
    files = [("pages", ("p.jpg", jpeg(), "image/jpeg"))]
    assert client.post("/api/m/appeals/scan", files=files, headers=device[1]).status_code == 503
    assert client.post("/api/m/appeals/manual", json={"insurer_name": "Aetna"}, headers=device[1]).status_code == 503
    intro = client.get("/api/m/appeals/intro", headers=device[1]).json()["data"]
    assert intro["enabled"] is False and intro["has_appeals"] is True
    assert client.get(f"/api/m/appeals/{appeal['id']}", headers=device[1]).status_code == 200
    assert add_pages(device[1], appeal["id"]).status_code == 200
    assert write(device[1], appeal["id"])["locked"] is False  # the letter they paid for
    assert event(device[1], appeal["id"], kind="sent", channel="fax").status_code == 200


def test_testers_only_lets_listed_devices_in(appeals_on, ops):
    tester, other = new_device()[1], new_device()[1]
    code = client.get("/api/m/appeals/intro", headers=tester).json()["data"]["tester_code"]
    assert len(code) == 8
    switch("appeals", "testers")
    assert client.post("/ops/flags/appeals/testers", data={"code": code.lower(), "action": "add"}, headers=OPS,
                       follow_redirects=False).status_code == 303
    assert client.get("/api/m/appeals/intro", headers=tester).json()["data"]["enabled"] is True
    assert client.get("/api/m/appeals/intro", headers=other).json()["data"]["enabled"] is False
    scan_denial(tester)
    files = [("pages", ("p.jpg", jpeg(), "image/jpeg"))]
    assert client.post("/api/m/appeals/scan", files=files, headers=other).status_code == 503
    bad = client.post("/ops/flags/appeals/testers", data={"code": "nope", "action": "add"}, headers=OPS, follow_redirects=False)
    assert "error=" in bad.headers["location"]
    client.post("/ops/flags/appeals/testers", data={"code": code, "action": "remove"}, headers=OPS)
    assert client.get("/api/m/appeals/intro", headers=tester).json()["data"]["enabled"] is False


def test_appeal_mailing_has_its_own_switch(mailing, ops):
    switch("appeal_mail", "off")
    appeal_id = mailing["appeal"]["id"]
    assert client.get(f"/api/m/appeals/{appeal_id}/mail-options", headers=mailing["headers"]).json()["data"]["enabled"] is False
    payload = {"letter_text": "x", "sender": SENDER, "recipient": INSURER, "attachments": []}
    assert client.post(f"/api/m/appeals/{appeal_id}/mail-preview", json=payload, headers=mailing["headers"]).status_code == 503
    assert client.post(f"/api/m/appeals/{appeal_id}/mail-orders", json=payload, headers=mailing["headers"]).status_code == 503
    assert client.get("/api/m/appeals/intro", headers=mailing["headers"]).json()["data"]["enabled"] is True  # appeals stay on
    switch("appeal_mail", "on")
    assert client.get(f"/api/m/appeals/{appeal_id}/mail-options", headers=mailing["headers"]).json()["data"]["enabled"] is True


# ── A bill that shows a denial becomes an appeal ───────────────────────────────

def _scanned_bill_with_denial(headers, code):
    import insurance_check
    bill_id = scan(headers)["bill_id"]
    with get_db() as db:
        db.execute("UPDATE bills SET insurer_name = ? WHERE id = ?", ("Ambetter from Superior HealthPlan", bill_id))
    insurance_check.record_denial(bill_id, {"line_items": [
        {"cpt_code": "99213", "description": "Office visit", "charged_amount": 600.0, "adjustment_codes": ["CO-45"]},
        {"cpt_code": "72148", "description": "MRI lumbar spine without contrast", "date_of_service": "2026-11-02",
         "charged_amount": 2840.0, "patient_responsibility": 2840.0, "adjustment_codes": [code]}]})
    return bill_id


def test_a_bill_with_a_denial_offers_an_appeal_and_starts_one(device):
    _, headers = device
    bill_id = _scanned_bill_with_denial(headers, "CO-50")
    view = client.get(f"/api/m/bills/{bill_id}", headers=headers).json()["data"]
    assert view["denial"] == {"code": "CO-50", "title": "They said it wasn't medically necessary",
                              "insurer_name": "Ambetter from Superior HealthPlan"}
    response = client.post(f"/api/m/appeals/from-bill/{bill_id}", headers=headers)
    assert response.status_code == 200, response.text
    appeal = response.json()["data"]
    assert appeal["denial_codes"] == ["CO-50"] and appeal["category"] == "necessity"
    assert appeal["insurer_name"] == "Ambetter from Superior HealthPlan" and appeal["source"] == "bill"
    assert appeal["service_description"] == "MRI lumbar spine without contrast" and appeal["amount_denied"] == 2840.0
    assert appeal["service_date"] == "2026-11-02"
    again = client.post(f"/api/m/appeals/from-bill/{bill_id}", headers=headers).json()["data"]
    assert again["id"] == appeal["id"]  # a second tap opens the same appeal
    assert len(client.get("/api/m/appeals", headers=headers).json()["data"]["appeals"]) == 1


def test_only_the_bills_owner_can_start_an_appeal_from_it(device):
    _, headers = device
    bill_id = _scanned_bill_with_denial(headers, "CO-50")
    _, other = new_device()
    assert client.post(f"/api/m/appeals/from-bill/{bill_id}", headers=other).status_code in (403, 404)


def test_no_denial_means_no_offer(device):
    _, headers = device
    bill_id = _scanned_bill_with_denial(headers, "CO-45")  # the network discount, not a denial
    assert client.get(f"/api/m/bills/{bill_id}", headers=headers).json()["data"]["denial"] is None
    assert client.post(f"/api/m/appeals/from-bill/{bill_id}", headers=headers).status_code == 400


def test_no_offer_while_appeals_is_off(monkeypatch):
    monkeypatch.setattr(config, "APP_APPEALS_ENABLED", False)
    _, headers = new_device()
    bill_id = _scanned_bill_with_denial(headers, "CO-50")
    assert client.get(f"/api/m/bills/{bill_id}", headers=headers).json()["data"]["denial"] is None


def test_a_spending_cap_refusal_from_google_says_try_later_not_a_server_error(monkeypatch):
    import scanner

    class SpendingCap(Exception):  # shaped like google.genai's ClientError, which carries the HTTP status as .code
        code = 429

    class Refusing:
        class models:
            @staticmethod
            def generate_content(**kwargs):
                raise SpendingCap("429 RESOURCE_EXHAUSTED: spending cap")
    monkeypatch.setattr(config, "GEMINI_API_KEY", "test-key")
    monkeypatch.setattr(scanner.genai, "Client", lambda **kwargs: Refusing())
    # The mobile tests stub the bill reader; send this scan through the real call to Google instead.
    monkeypatch.setattr(scanner, "process_bill_with_verification", lambda *a, **k: scanner._run_vision_extraction(jpeg(), "image/jpeg", "read"))
    _, headers = new_device()
    response = client.post("/api/m/scan", files=[("pages", ("bill.jpg", jpeg(), "image/jpeg"))], data={"zip_code": "33021"}, headers=headers)
    assert response.status_code == 503 and "try again later" in response.json()["detail"].lower()


def test_each_appeal_in_the_list_says_when_its_current_step_is_due(device):
    _, headers = device
    data = scan_denial(headers)
    row = client.get("/api/m/appeals", headers=headers).json()["data"]["appeals"][0]
    assert row["step_title"] == "Send your appeal" and row["step_due"] == data["deadline"]["date"]
    event(headers, data["id"], kind="sent", channel="fax")
    row = client.get("/api/m/appeals", headers=headers).json()["data"]["appeals"][0]
    assert row["step_due"] and row["step_due"] != data["deadline"]["date"]  # now the decision's due date
