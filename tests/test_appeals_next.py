"""Appeals 1.1: what happens around the letter. Next-level requests, holding the bill, urgent calls, helpers,
denials that arrive by email, the insurer's own coverage rules, and faxing."""

import pytest

import appeal_reader
import config
import device_appeals
import fax_client
import inbound_bills
import insurer_policies
import mail_orders
import mail_tracking
import reply_reader
import scan_pipeline
from db import get_db
from tests.test_appeals import (add_pages, appeals_on, denial, device, event, jpeg, mailing, scan_denial, unlock,  # noqa: F401
                                write)
from tests.test_mail_orders import pay
from tests.test_mobile_routes import client, mobile_setup, new_device  # noqa: F401


def text(headers, appeal_id, kind, **payload):
    return client.post(f"/api/m/appeals/{appeal_id}/texts/{kind}", json=payload, headers=headers)


# ---------------------------------------------------------------- texts

def test_the_next_level_request_comes_after_a_second_no(device):
    _, headers = device
    appeal = scan_denial(headers)
    assert text(headers, appeal["id"], "next_level").status_code == 409
    event(headers, appeal["id"], kind="sent", channel="portal")
    event(headers, appeal["id"], kind="decision", decision="no")
    letter = text(headers, appeal["id"], "next_level", name="Alex Rivera").json()["data"]["text"]
    assert "Request for external review" in letter and "independent review organization" in letter and "Alex Rivera" in letter


@pytest.mark.parametrize("plan, words", [("medicaid", "State fair hearing"), ("medicare", "CMS-20033"),
                                         ("medicare_advantage", "Independent Review Entity")])
def test_the_next_level_follows_the_plan_type(device, plan, words):
    _, headers = device
    appeal = scan_denial(headers)
    client.patch(f"/api/m/appeals/{appeal['id']}", json={"plan_type": plan}, headers=headers)
    event(headers, appeal["id"], kind="sent", channel="portal")
    event(headers, appeal["id"], kind="decision", decision="no")
    assert words in text(headers, appeal["id"], "next_level").json()["data"]["text"]


def test_the_billing_office_is_asked_to_hold_the_bill(device):
    _, headers = device
    appeal = scan_denial(headers)
    letter = text(headers, appeal["id"], "billing_hold", name="Alex Rivera").json()["data"]["text"]
    assert "Harbor View Imaging" in letter and "collections" in letter and "$2,840" in letter
    case = event(headers, appeal["id"], kind="billing_hold_asked").json()["data"]
    assert case["billing_hold_asked_on"] == device_appeals._today().isoformat()


def test_the_urgent_call_script_asks_for_72_hours(device):
    _, headers = device
    appeal = scan_denial(headers)
    script = text(headers, appeal["id"], "urgent_call").json()["data"]["text"]
    assert "expedited appeal" in script and "72 hours" in script and "reference number" in script


def test_a_representative_letter_names_the_helper(device):
    _, headers = device
    appeal = scan_denial(headers)
    letter = text(headers, appeal["id"], "representative", name="Alex Rivera", helper_name="Sam Rivera",
                  relationship="daughter").json()["data"]["text"]
    assert "Sam Rivera, my daughter," in letter and "authorized representative" in letter


def test_names_given_for_a_text_are_not_kept(device):
    _, headers = device
    appeal = scan_denial(headers)
    text(headers, appeal["id"], "billing_hold", name="Alex Rivera", claim_number="CLM-2026-88812")
    with get_db() as db:
        row = dict(db.execute("SELECT * FROM device_appeals WHERE id = ?", (appeal["id"],)).fetchone())
    assert "Alex Rivera" not in str(row.values()) and "CLM-2026-88812" not in str(row.values())


def test_an_unknown_text_is_not_found(device):
    _, headers = device
    appeal = scan_denial(headers)
    assert text(headers, appeal["id"], "anything").status_code == 404


# ---------------------------------------------------------------- the insurer's own rules

def test_the_case_links_to_the_insurers_coverage_policies(device):
    _, headers = device
    appeal = scan_denial(headers)  # Ambetter in Texas
    assert appeal["coverage_policy"]["url"] == insurer_policies.AMBETTER.format(state="tx")


@pytest.mark.parametrize("name, plan, expected", [
    ("UnitedHealthcare of Texas", "employer", "uhcprovider.com"),
    ("Medica", "employer", None),  # not "medicare"
    ("Humana Gold Plus HMO", "medicare_advantage", "humana.com"),
    ("Some Small Plan", "medicare_advantage", "cms.gov"),
    ("Some Small Plan", "employer", None),
])
def test_policy_pages_match_whole_names(name, plan, expected):
    found = insurer_policies.page_for(name, plan)
    assert (found and expected in found["url"]) if expected else found is None


def test_an_attached_coverage_policy_goes_into_the_letter(device):
    _, headers = device
    appeal = scan_denial(headers)
    unlock(headers, appeal["id"])
    file_id = add_pages(headers, appeal["id"], role="coverage_policy").json()["data"]["files"][-1]["id"]
    letter = write(headers, appeal["id"], attachments=[file_id])["letter_text"]
    assert "Your own published coverage policy for this service is attached" in letter
    assert "which of its criteria" in letter


# ---------------------------------------------------------------- helpers

def test_a_helper_joins_with_a_one_time_code_and_can_work_on_the_appeal(device):
    _, owner = device
    appeal = scan_denial(owner)
    invite = client.post(f"/api/m/appeals/{appeal['id']}/invite", headers=owner).json()["data"]
    _, helper = new_device()
    joined = client.post("/api/m/appeals/join", json={"code": invite["code"].lower()}, headers=helper)
    assert joined.status_code == 200 and joined.json()["data"]["is_owner"] is False
    assert [a["id"] for a in client.get("/api/m/appeals", headers=helper).json()["data"]["appeals"]] == [appeal["id"]]
    assert event(helper, appeal["id"], kind="doctor_asked").status_code == 200
    _, third = new_device()
    assert client.post("/api/m/appeals/join", json={"code": invite["code"]}, headers=third).status_code == 404  # one use


def test_a_helper_cannot_invite_or_delete_the_appeal(device):
    _, owner = device
    appeal = scan_denial(owner)
    code = client.post(f"/api/m/appeals/{appeal['id']}/invite", headers=owner).json()["data"]["code"]
    _, helper = new_device()
    client.post("/api/m/appeals/join", json={"code": code}, headers=helper)
    assert client.post(f"/api/m/appeals/{appeal['id']}/invite", headers=helper).status_code == 403
    assert client.delete(f"/api/m/appeals/{appeal['id']}", headers=helper).status_code == 200  # leaves it
    assert client.get(f"/api/m/appeals/{appeal['id']}", headers=helper).status_code == 404
    assert client.get(f"/api/m/appeals/{appeal['id']}", headers=owner).status_code == 200  # still the owner's


def test_the_owner_can_stop_sharing(device):
    _, owner = device
    appeal = scan_denial(owner)
    code = client.post(f"/api/m/appeals/{appeal['id']}/invite", headers=owner).json()["data"]["code"]
    _, helper = new_device()
    client.post("/api/m/appeals/join", json={"code": code}, headers=helper)
    assert client.delete(f"/api/m/appeals/{appeal['id']}/helpers", headers=owner).json()["data"]["helpers"] == 0
    assert client.get(f"/api/m/appeals/{appeal['id']}", headers=helper).status_code == 404


def test_an_expired_or_wrong_code_does_nothing(device):
    _, owner = device
    appeal = scan_denial(owner)
    code = client.post(f"/api/m/appeals/{appeal['id']}/invite", headers=owner).json()["data"]["code"]
    with get_db() as db:
        db.execute("UPDATE appeal_invites SET expires_at = datetime('now', '-1 minute')")
    _, helper = new_device()
    assert client.post("/api/m/appeals/join", json={"code": code}, headers=helper).status_code == 404
    assert client.post("/api/m/appeals/join", json={"code": "ABCD-EFGH"}, headers=helper).status_code == 404


def test_an_appeal_has_at_most_three_helpers(device):
    _, owner = device
    appeal = scan_denial(owner)
    for _ in range(device_appeals.MAX_HELPERS):
        code = client.post(f"/api/m/appeals/{appeal['id']}/invite", headers=owner).json()["data"]["code"]
        client.post("/api/m/appeals/join", json={"code": code}, headers=new_device()[1])
    assert client.post(f"/api/m/appeals/{appeal['id']}/invite", headers=owner).status_code == 409


def test_deleting_the_owners_data_removes_helpers_and_a_helpers_data_leaves_the_appeal(device):
    owner_id, owner = device
    appeal = scan_denial(owner)
    code = client.post(f"/api/m/appeals/{appeal['id']}/invite", headers=owner).json()["data"]["code"]
    helper_id, helper = new_device()
    client.post("/api/m/appeals/join", json={"code": code}, headers=helper)
    device_appeals.delete_for_device(helper_id)
    assert device_appeals.get(owner_id, appeal["id"])
    device_appeals.delete_for_device(owner_id)
    with get_db() as db:
        assert db.execute("SELECT COUNT(*) FROM appeal_helpers").fetchone()[0] == 0


# ---------------------------------------------------------------- denials by email

@pytest.fixture
def inbox(monkeypatch, appeals_on):
    device_id, headers = new_device()
    token = inbound_bills.address_for(device_id).split("+")[1].split("@")[0]
    mail = {"subject": "Your claim was denied", "body": "Explanation of benefits attached", "attachments": [{"id": "a1", "content_type": "image/jpeg"}]}
    monkeypatch.setattr(reply_reader, "fetch_inbound_email", lambda email_id: mail)
    monkeypatch.setattr(reply_reader, "fetch_attachment", lambda email_id, attachment_id: jpeg())
    bills = []
    monkeypatch.setattr(scan_pipeline, "run_scan", lambda *a, **k: bills.append(1) or (999, None, None))
    monkeypatch.setattr(inbound_bills, "grant_bill_access", lambda *a: None)
    monkeypatch.setattr(inbound_bills.mobile_accounts, "share_bill_with_account", lambda *a: None)
    return {"device": device_id, "headers": headers, "to": [f"bills+{token}@x"], "mail": mail, "bills": bills}


def test_a_forwarded_denial_becomes_an_appeal(inbox):
    assert inbound_bills.process("e1", inbox["to"]) == "appeal_created"
    appeals = client.get("/api/m/appeals", headers=inbox["headers"]).json()["data"]["appeals"]
    assert len(appeals) == 1 and appeals[0]["source"] == "email" and inbox["bills"] == []
    assert [(n["reason"], n["appeal_id"]) for n in inbound_bills.notes_for(inbox["device"])] == [("in_appeals", appeals[0]["id"])]  # it isn't in My bills, so the app says where it is


def test_a_forwarded_bill_is_still_a_bill(inbox):
    inbox["mail"].update(subject="Your statement from Harbor View", body="Amount due")
    assert inbound_bills.process("e2", inbox["to"]) == "created" and inbox["bills"] == [1]


def test_with_appeals_off_a_denial_is_read_as_a_bill(inbox, monkeypatch):
    monkeypatch.setattr(config, "APP_APPEALS_ENABLED", False)
    assert inbound_bills.process("e3", inbox["to"]) == "created"


def test_a_denial_email_with_a_bill_in_it_falls_back_to_the_bill(inbox, appeals_on):
    appeals_on["value"] = denial(document_kind="not_insurance")
    assert inbound_bills.process("e4", inbox["to"]) == "created"


# ---------------------------------------------------------------- fax

class FakeSinch:
    def __init__(self):
        self.sent, self.status, self.fail_send = [], "IN_PROGRESS", None

    def send(self, pdf, to, callback_url=None, header=""):
        if self.fail_send:
            raise self.fail_send
        self.sent.append({"to": to, "callback": callback_url, "pdf": pdf})
        return {"id": f"fax_{len(self.sent)}", "status": "QUEUED"}

    def get(self, fax_id):
        return {"id": fax_id, "status": self.status, "errorType": "FAX_ERROR"}


@pytest.fixture
def faxing(mailing, monkeypatch):
    sinch = FakeSinch()
    monkeypatch.setattr(fax_client, "send", sinch.send)
    monkeypatch.setattr(fax_client, "get", sinch.get)
    for key, value in {"SINCH_PROJECT_ID": "p", "SINCH_KEY_ID": "k", "SINCH_KEY_SECRET": "s"}.items():
        monkeypatch.setattr(config, key, value)
    from feature_flags import set_mode
    set_mode("appeal_fax", "on")
    return {**mailing, "sinch": sinch}


def fax_order(m, **changes):
    letter = write(m["headers"], m["appeal"]["id"])["letter_text"]
    body = {"letter_text": letter, "fax": "(866) 555-0142", "attachments": [], "consent_version": config.MAIL_CONSENT_VERSION,
            "price_cents": config.FAX_PRICE_CENTS, **changes}
    return client.post(f"/api/m/appeals/{m['appeal']['id']}/fax-orders", json=body, headers=m["headers"])


def test_fax_is_off_until_switched_on(mailing):
    options = client.get(f"/api/m/appeals/{mailing['appeal']['id']}/fax-options", headers=mailing["headers"]).json()["data"]
    assert options["enabled"] is False and options["fax"] == "1-866-555-0142"
    assert fax_order(mailing).status_code == 503


def test_a_paid_fax_is_sent_and_marks_the_appeal_sent_once_delivered(faxing):
    created = fax_order(faxing)
    assert created.status_code == 200, created.text
    order_id = created.json()["data"]["order_id"]
    assert faxing["sinch"].sent == []  # nothing is sent before payment
    pay(faxing["stripe"], order_id, amount_total=config.FAX_PRICE_CENTS)
    sent = faxing["sinch"].sent
    assert len(sent) == 1 and sent[0]["to"] == "+18665550142" and sent[0]["pdf"].startswith(b"%PDF")
    case = client.get(f"/api/m/appeals/{faxing['appeal']['id']}", headers=faxing["headers"]).json()["data"]
    assert case["mail_order"]["status"] == "faxing" and case["mail_order"]["channel"] == "fax" and not case["sent_on"]
    faxing["sinch"].status = "COMPLETED"
    callback = sent[0]["callback"].split("/api/fax/status/")[1]
    assert client.post(f"/api/fax/status/{callback}").status_code == 200
    case = client.get(f"/api/m/appeals/{faxing['appeal']['id']}", headers=faxing["headers"]).json()["data"]
    assert case["sent_channel"] == "fax" and case["sent_on"]


def test_a_failed_fax_is_refunded(faxing):
    order_id = fax_order(faxing).json()["data"]["order_id"]
    pay(faxing["stripe"], order_id, amount_total=config.FAX_PRICE_CENTS)
    faxing["sinch"].status = "FAILURE"
    mail_orders.check_fax(mail_orders.get_order(order_id))
    assert mail_orders.get_order(order_id)["status"] == "refunded" and faxing["stripe"].refunds


def test_a_rejected_number_is_refunded_and_an_outage_is_not_sent_twice(faxing):
    faxing["sinch"].fail_send = fax_client.FaxRejected("sinch_422")
    order_id = fax_order(faxing).json()["data"]["order_id"]
    pay(faxing["stripe"], order_id, amount_total=config.FAX_PRICE_CENTS)
    assert mail_orders.get_order(order_id)["status"] == "refunded"
    faxing["sinch"].fail_send = fax_client.FaxUnavailable("network")
    second = fax_order(faxing).json()["data"]["order_id"]
    pay(faxing["stripe"], second, amount_total=config.FAX_PRICE_CENTS)
    mail_tracking.run_hourly()
    mail_tracking.run_hourly()
    assert mail_orders.get_order(second)["status"] == "submitting" and faxing["sinch"].sent == []


def test_a_callback_with_the_wrong_key_is_ignored(faxing):
    order_id = fax_order(faxing).json()["data"]["order_id"]
    assert client.post(f"/api/fax/status/{order_id}/wrong").status_code == 404


def test_fax_numbers_are_checked(faxing):
    assert fax_order(faxing, fax="555-0142").status_code == 400
    assert fax_client.to_e164("1 (866) 555-0142") == "+18665550142"
    assert fax_client.to_e164("0123456789") is None


def test_the_fax_price_is_checked(faxing):
    assert fax_order(faxing, price_cents=1).status_code == 409
