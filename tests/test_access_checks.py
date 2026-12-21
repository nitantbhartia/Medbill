"""One person can't read or change another's records by guessing or counting ids."""

import hashlib
import os
import sys
from unittest.mock import MagicMock

sys.modules.setdefault("google", MagicMock())
sys.modules.setdefault("google.genai", MagicMock())
sys.modules.setdefault("google.genai.types", MagicMock())
os.environ["DB_PATH"] = ":memory:"

from fastapi.testclient import TestClient  # noqa: E402

import api as api_module  # noqa: E402
import config  # noqa: E402
from db import get_db  # noqa: E402
from main import app  # noqa: E402
from tests.conftest import SAMPLE_BILL  # noqa: E402


def _register(c, email):
    r = c.post("/api/advocacy/auth/register", json={"email": email, "password": "testpass123", "name": email})
    assert r.status_code == 200, r.text
    c.cookies.set("bk_auth", r.cookies.get("bk_auth"))


def _org(c, name):
    r = c.post("/api/advocacy/orgs", json={"name": name, "contact_email": "o@x.org", "org_type": "nonprofit"})
    assert r.status_code == 200, r.text
    return r.json()["data"]["id"]


def _bill():
    from analyzer import save_bill_and_findings
    return save_bill_and_findings(None, SAMPLE_BILL, {"findings": [], "total_findings": 0, "total_potential_savings": 0})


def test_another_org_cannot_read_a_cases_overrides():
    a, b = TestClient(app), TestClient(app)
    _register(a, "a@access-a.org")
    org_a = _org(a, "Org A")
    case = a.post(f"/api/advocacy/orgs/{org_a}/cases", json={"patient_label": "Jane Doe", "patient_consent": True}).json()["data"]
    a.post(f"/api/advocacy/orgs/{org_a}/cases/{case['id']}/overrides", json={"field_name": "patient_name", "field_value": "Jane Q. Secret"})
    assert a.get(f"/api/advocacy/orgs/{org_a}/cases/{case['id']}/overrides").json()["data"] == {"patient_name": "Jane Q. Secret"}
    _register(b, "b@access-b.org")
    org_b = _org(b, "Org B")
    r = b.get(f"/api/advocacy/orgs/{org_b}/cases/{case['id']}/overrides")
    assert r.status_code == 404
    assert "Jane Q. Secret" not in r.text


def _sent_letter():
    with get_db() as db:
        return db.execute(
            "INSERT INTO debt_letters (letter_type, user_name, collector_name, account_number, amount, letter_text, status, "
            "lob_id, tracking_number, owner_token_hash) VALUES ('charity_care','Pat','Collector','A1','100','t','sent',"
            "'ltr_123','9400100000000000000000',?)", (api_module._token_hash("right-token"),)).lastrowid


def test_letter_status_needs_the_owners_token():
    letter = _sent_letter()
    client = TestClient(app)
    assert client.get(f"/api/collection-notice/status/{letter}").status_code == 404
    assert client.get(f"/api/collection-notice/status/{letter}?letter_token=wrong").status_code == 404
    r = client.get(f"/api/collection-notice/status/{letter}?letter_token=right-token")
    assert r.status_code == 200 and r.json()["data"]["tracking_number"]


def test_a_stranger_cannot_trigger_a_letters_send():
    letter = _sent_letter()
    r = TestClient(app).post("/api/collection-notice/send", json={"debt_letter_id": letter, "letter_text": "x"},
                             headers={"cf-connecting-ip": "198.51.100.77"})
    assert r.status_code == 404


def test_a_letter_already_being_sent_is_not_sent_again(monkeypatch):
    with get_db() as db:
        letter = db.execute(
            "INSERT INTO debt_letters (letter_type, user_name, collector_name, account_number, amount, letter_text, status, "
            "stripe_payment_id, last_send_attempt_at) VALUES ('debt_validation','Pat','C','A1','100','t','sending','cs_1',"
            "CURRENT_TIMESTAMP)").lastrowid
    calls = []
    monkeypatch.setattr(api_module.debt_fighter, "send_via_lob", lambda *a, **k: calls.append(a) or {})
    monkeypatch.setattr(config, "LOB_API_KEY", "test_key")
    with get_db() as db:
        assert api_module._attempt_debt_letter_send(db, letter, "cs_1")["state"] == "in_progress"
    assert calls == []


def test_score_share_links_cannot_be_worked_out_from_the_bill_id():
    bill_id = _bill()
    old_style = hashlib.sha256(f"billkarma-score-{bill_id}".encode()).hexdigest()[:12]
    client = TestClient(app)
    assert "Memorial Regional Hospital" not in client.get(f"/score/share/{old_style}").text
    from bill_score import compute_bill_score
    token = compute_bill_score(bill_id)["share_token"]
    assert token != old_style and len(token) >= 20
    assert compute_bill_score(bill_id)["share_token"] == token  # stable once made
    assert "Memorial Regional Hospital" in client.get(f"/score/share/{token}").text


def test_consent_cannot_be_attached_to_someone_elses_bill(monkeypatch):
    bill_id = _bill()
    monkeypatch.setattr(config, "ENV", "production")
    r = TestClient(app).post("/api/consent", data={"bill_id": bill_id, "consent_type": "data_sharing", "consent_version": "v1"})
    assert r.status_code in (401, 403, 404)


def test_signing_up_with_an_invited_email_does_not_join_the_org():
    admin, attacker = TestClient(app), TestClient(app)
    _register(admin, "admin@invite-a.org")
    org = _org(admin, "Org Invite")
    admin.post(f"/api/advocacy/orgs/{org}/cases", json={"patient_label": "Jane Doe", "patient_consent": True})
    invite = admin.post(f"/api/advocacy/orgs/{org}/members", json={"email": "newhire@invite-a.org"}).json()["data"]
    assert invite["status"] == "invited" and "/advocacy/join#" in invite["invite_link"]
    _register(attacker, "newhire@invite-a.org")
    assert attacker.get(f"/api/advocacy/orgs/{org}/cases").status_code == 403


def test_an_invite_link_joins_only_the_invited_email_and_only_once():
    admin, invited, other = TestClient(app), TestClient(app), TestClient(app)
    _register(admin, "admin@invite-b.org")
    org = _org(admin, "Org Invite B")
    token = admin.post(f"/api/advocacy/orgs/{org}/members", json={"email": "hire@invite-b.org"}).json()["data"]["invite_link"].split("#", 1)[1]
    assert TestClient(app).post("/api/advocacy/invites/accept", json={"token": token}).status_code == 401
    _register(other, "someone-else@invite-b.org")
    assert other.post("/api/advocacy/invites/accept", json={"token": token}).status_code == 403
    _register(invited, "hire@invite-b.org")
    assert invited.post("/api/advocacy/invites/accept", json={"token": "wrong"}).status_code == 404
    assert invited.post("/api/advocacy/invites/accept", json={"token": token}).json()["data"]["status"] == "active"
    assert invited.get(f"/api/advocacy/orgs/{org}/cases").status_code == 200
    assert invited.post("/api/advocacy/invites/accept", json={"token": token}).status_code == 404
    assert TestClient(app).get("/advocacy/join").status_code in (200, 404)  # page exists (404 only if the launch hides it)
