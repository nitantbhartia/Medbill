"""Letters we mail for a fee: one payment mails at most one letter, and anything we can't mail is refunded."""

import hashlib
import hmac
import json
import time
from datetime import datetime, timezone

import pytest

import config
import dispute_timeline
import lob_client
import mail_letter
import mail_orders
import mail_tracking
import mobile_mail_routes
import payment
from db import get_db
from tests.test_mobile_routes import client, mobile_setup, new_device, scan  # noqa: F401

SENDER = {"name": "Jordan Lee", "line1": "88 Palm Ave", "line2": "Apt 4", "city": "San Diego", "state": "CA", "zip": "92103"}
HOSPITAL = {"name": "Memorial Regional Hospital", "line1": "1200 Harbor Dr", "line2": "Suite 300", "city": "San Diego", "state": "CA", "zip": "92101"}


class FakeLob:
    """Stands in for Lob at the HTTP layer's edge. `fail` is raised by the next calls to create."""

    def __init__(self):
        self.created, self.canceled, self.fail, self.deliverability, self.scans = {}, [], None, "deliverable", []
        self.sent_addresses = []

    def create_letter(self, pdf, sender, recipient, order_id, description=None):
        assert pdf.startswith(b"%PDF")
        self.sent_addresses.append((sender, recipient))
        if self.fail:
            raise self.fail
        assert order_id not in self.created, "the same order was mailed twice"
        self.created[order_id] = {"id": f"ltr_{order_id}", "tracking_number": "9407100000000000000000", "expected_delivery_date": "2026-12-22"}
        return self.created[order_id]

    def find_letter(self, order_id):
        return self.created.get(order_id)

    def get_letter(self, lob_id):
        return {"id": lob_id, "tracking_events": self.scans}

    def cancel_letter(self, lob_id):
        self.canceled.append(lob_id)

    def verify_address(self, address):
        return {"deliverability": self.deliverability, "normalized": address}


class FakeStripe:
    def __init__(self):
        self.sessions, self.refunds, self.down = {}, [], False

    def checkout(self, order_id, amount_cents=None, product=None):
        session = {"id": f"cs_{len(self.sessions)}", "url": "https://checkout.stripe.com/x", "payment_status": "unpaid", "currency": "usd",
                   "amount_total": amount_cents or config.MAIL_LETTER_PRICE_CENTS, "payment_intent": f"pi_{len(self.sessions)}",
                   "metadata": {"payment_purpose": config.MAIL_PAYMENT_PURPOSE, "mail_order_id": order_id}}
        self.sessions[session["id"]] = session
        return session

    def refund(self, session_id, amount_cents=None):
        if self.down:
            raise RuntimeError("Stripe error 500")
        self.refunds.append(session_id)
        self.partial = getattr(self, "partial", []) + ([(session_id, amount_cents)] if amount_cents is not None else [])
        return True


@pytest.fixture
def lob(monkeypatch):
    fake = FakeLob()
    for name in ("create_letter", "find_letter", "get_letter", "cancel_letter", "verify_address"):
        monkeypatch.setattr(lob_client, name, getattr(fake, name))
    mobile_mail_routes._checked.clear()
    monkeypatch.setattr(config, "MAIL_LETTERS_ENABLED", True)
    monkeypatch.setattr(config, "LOB_API_KEY", "test_x")
    monkeypatch.setattr(config, "STRIPE_SECRET_KEY", "sk_test_x")
    monkeypatch.setattr(config, "LOB_WEBHOOK_SECRET", "lob-secret")
    monkeypatch.setattr(config, "STRIPE_WEBHOOK_SECRET", "")
    monkeypatch.setattr(config, "DEBUG", True)
    return fake


@pytest.fixture
def stripe(monkeypatch):
    monkeypatch.setattr(payment, "_stripe_get", lambda path: {"data": []})  # the payment was for a letter, so no report was bought with it
    fake = FakeStripe()
    monkeypatch.setattr(payment, "create_mail_checkout", fake.checkout)
    monkeypatch.setattr(payment, "get_session", lambda session_id: fake.sessions[session_id])
    monkeypatch.setattr(payment, "issue_refund_for_checkout_session", fake.refund)
    return fake


@pytest.fixture
def bill(monkeypatch, lob, stripe):
    _, headers = new_device()
    bill_id = scan(headers)["bill_id"]
    monkeypatch.setattr("report.is_unlocked", lambda _: True)
    return bill_id, headers


def preview(bill, **changes):
    letter = client.post(f"/api/m/bills/{bill[0]}/letter", json={"requestor_name": "Jordan Lee", "account_number": "40921"}, headers=bill[1]).json()["data"]
    payload = {"letter_text": letter["letter"], "sender": SENDER, "recipient": HOSPITAL, **changes}
    response = client.post(f"/api/m/bills/{bill[0]}/mail-preview", json=payload, headers=bill[1])
    assert response.status_code == 200, response.text
    return response.json()["data"]


def order_payload(bill, **changes):
    return {"kind": "dispute", "letter_text": preview(bill)["letter_text"], "sender": SENDER, "recipient": HOSPITAL,
            "consent_version": config.MAIL_CONSENT_VERSION, "disputed": 912.0, **changes}


def place(bill, **changes):
    return client.post(f"/api/m/bills/{bill[0]}/mail-orders", json=order_payload(bill, **changes), headers=bill[1])


def new_order(bill):
    response = place(bill)
    assert response.status_code == 200, response.text
    return response.json()["data"]["order_id"]


def pay(stripe, order_id, **changes):
    """Mark the checkout paid and deliver Stripe's webhook."""
    session = next(s for s in stripe.sessions.values() if s["metadata"]["mail_order_id"] == order_id)
    session.update({"payment_status": "paid", **changes})
    event = {"type": "checkout.session.completed", "data": {"object": session}}
    assert client.post("/stripe/webhook", json=event).status_code == 200 or client.post("/api/stripe/webhook", json=event).status_code == 200


def status(bill, order_id):
    return client.get(f"/api/m/mail-orders/{order_id}", headers=bill[1]).json()["data"]


def lob_event(order_id, name, when="2026-12-18T18:00:00.000Z", signed=True, sent_at=None):
    body = json.dumps({"id": "evt_1", "event_type": {"id": name}, "reference_id": f"ltr_{order_id}", "date_created": when}).encode()
    stamp = str(int(sent_at or time.time()))
    signature = hmac.new(b"lob-secret", f"{stamp}.".encode() + body, hashlib.sha256).hexdigest() if signed else "nope"
    return client.post("/api/lob/webhook", content=body, headers={"Lob-Signature": signature, "Lob-Signature-Timestamp": stamp})


def _lob_notice(stamp, secret=b"lob-secret"):
    signature = hmac.new(secret, f"{stamp}.".encode() + b"{}", hashlib.sha256).hexdigest()
    return lob_client.webhook_is_authentic(b"{}", signature, stamp)


@pytest.mark.parametrize("written", [
    lambda t: str(int(t)), lambda t: str(int(t * 1000)),
    lambda t: datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z"),
    lambda t: datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%dT%H:%M:%S"),
])
def test_lobs_signing_time_is_read_however_it_is_written(monkeypatch, written):
    monkeypatch.setattr(config, "LOB_WEBHOOK_SECRET", "lob-secret")
    assert _lob_notice(written(time.time()))
    assert not _lob_notice(written(time.time() - 3600))  # an old notice sent again
    assert not _lob_notice(written(time.time()), secret=b"wrong")


@pytest.mark.parametrize("stamp, secret, reason", [
    ("soon", b"lob-secret", "unreadable timestamp"), ("", b"lob-secret", "unreadable timestamp"),
    ("1700000000", b"lob-secret", "seconds ago"), (None, b"wrong", "doesn't match"),
])
def test_a_refused_lob_notice_says_why_without_the_secret(monkeypatch, caplog, stamp, secret, reason):
    monkeypatch.setattr(config, "LOB_WEBHOOK_SECRET", "lob-secret")
    assert not _lob_notice(str(int(time.time())) if stamp is None else stamp, secret)
    assert reason in caplog.text and "lob-secret" not in caplog.text


# ── The letter on paper ────────────────────────────────────────────────────────

def test_preview_fills_the_addresses_and_drops_what_isnt_true_on_paper(bill):
    data = preview(bill)
    text = data["letter_text"]
    assert data["blanks"] == [] and data["pages"] >= 1
    assert "88 Palm Ave\nApt 4\nSan Diego, CA 92103" in text and "Suite 300" in text
    assert "Enclosures" not in text and "respond in writing to my address above" in text


def test_a_blank_the_person_left_is_reported_and_refused_before_payment(bill, stripe):
    text = preview(bill)["letter_text"].replace("40921", "[Account Number]")
    assert preview(bill, letter_text=text)["blanks"] == ["[Account Number]"]
    assert place(bill, letter_text=text).status_code == 400
    assert stripe.sessions == {}


def test_a_long_letter_is_refused(bill):
    assert place(bill, letter_text=preview(bill)["letter_text"] + "\nMore detail." * 500).status_code == 400


def test_the_pdf_has_the_pages_we_counted():
    from io import BytesIO
    from pypdf import PdfReader
    text = "\n".join(["Dear Billing, " + "please review this charge " * 8] * 40) + "\nhttps://example.com/" + "a" * 200
    pages = PdfReader(BytesIO(mail_letter.make_pdf(text))).pages
    assert len(pages) == mail_letter.page_count(text) > 1
    assert (round(pages[0].mediabox.width), round(pages[0].mediabox.height)) == (612, 792)


# ── Addresses ──────────────────────────────────────────────────────────────────

def test_address_check_needs_consent_and_reports_unit_problems(bill, lob):
    url = "/api/m/mail/check-address"
    assert client.post(url, json={"address": HOSPITAL}, headers=bill[1]).status_code == 400
    lob.deliverability = "deliverable_missing_unit"
    data = client.post(url, json={"address": HOSPITAL, "agreed_to_share": True}, headers=bill[1]).json()["data"]
    assert data["result"] == "check_unit"


def test_undeliverable_or_unconfirmed_addresses_cannot_be_paid_for(bill, lob, stripe):
    lob.deliverability = "undeliverable"
    assert place(bill).status_code == 400
    mobile_mail_routes._checked.clear()
    lob.deliverability = "deliverable_missing_unit"
    assert place(bill).status_code == 400
    assert stripe.sessions == {}
    assert place(bill, sender_unit_confirmed=True, recipient_unit_confirmed=True).status_code == 200


def test_mail_options_split_a_clean_address_and_flag_a_po_box(bill):
    def options(address):
        with get_db() as db:
            db.execute("UPDATE bills SET billing_address = ?, billing_phone = '6195550142' WHERE id = ?", (address, bill[0]))
        return client.get(f"/api/m/bills/{bill[0]}/mail-options", headers=bill[1]).json()["data"]
    clean = options("1200 Harbor Dr, Suite 300, San Diego, CA 92101")
    assert clean["recipient"] == {"line1": "1200 Harbor Dr", "line2": "Suite 300", "city": "San Diego", "state": "CA", "zip": "92101"}
    assert clean["recipient_source"] == "bill" and not clean["po_box"]
    assert options("P.O. Box 7750, Los Angeles, CA 90051-1234")["po_box"]
    assert options("Patient Accounts, 12 Main St, San Diego, CA 92101")["recipient"] is None


def test_mailing_is_hidden_when_switched_off(bill, monkeypatch):
    monkeypatch.setattr(config, "MAIL_LETTERS_ENABLED", False)
    assert client.get(f"/api/m/bills/{bill[0]}/mail-options", headers=bill[1]).json()["data"]["enabled"] is False
    assert client.post(f"/api/m/bills/{bill[0]}/mail-orders", json={}, headers=bill[1]).status_code == 503


# ── One payment, one letter ────────────────────────────────────────────────────

def test_paying_mails_the_letter_and_starts_the_timeline(bill, lob, stripe):
    order_id = new_order(bill)
    assert status(bill, order_id)["status"] == "awaiting_payment" and lob.created == {}
    pay(stripe, order_id)
    data = status(bill, order_id)
    assert data["status"] == "printing" and data["can_cancel"] and data["tracking_number"]
    sender, recipient = lob.sent_addresses[0]
    assert (sender["line2"], recipient["line2"]) == ("Apt 4", "Suite 300")
    timeline = client.get(f"/api/m/bills/{bill[0]}/timeline", headers=bill[1]).json()["data"]
    assert [(s["kind"], s["status"]) for s in timeline["steps"]] == [
        ("approved", "done"), ("printing", "now"), ("in_transit", "todo"), ("delivered", "todo"), ("reply", "todo"), ("resolved", "todo")]


def test_the_same_stripe_event_twice_mails_once(bill, lob, stripe):
    order_id = new_order(bill)
    pay(stripe, order_id)
    pay(stripe, order_id)
    mail_tracking.run_hourly()
    assert len(lob.created) == 1 and stripe.refunds == []


def test_unpaid_orders_are_never_mailed(bill, lob, stripe):
    order_id = new_order(bill)
    pay(stripe, order_id, payment_status="unpaid")
    mail_tracking.run_hourly()
    assert lob.created == {} and stripe.refunds == []


def test_the_wrong_amount_is_refunded_not_mailed(bill, lob, stripe):
    order_id = new_order(bill)
    pay(stripe, order_id, amount_total=100)
    assert lob.created == {} and len(stripe.refunds) == 1
    assert status(bill, order_id)["status"] == "refunded"


def test_a_late_webhook_is_covered_when_the_app_asks(bill, lob, stripe):
    order_id = new_order(bill)
    stripe.sessions["cs_0"]["payment_status"] = "paid"
    assert status(bill, order_id)["status"] == "paid"
    assert status(bill, order_id)["status"] == "printing"
    pay(stripe, order_id)
    assert len(lob.created) == 1


def test_paying_a_replaced_order_refunds_it(bill, lob, stripe):
    first, second = new_order(bill), new_order(bill)
    pay(stripe, second)
    pay(stripe, first)
    assert list(lob.created) == [second] and len(stripe.refunds) == 1


def test_a_second_letter_cannot_start_while_one_is_being_mailed(bill, stripe):
    pay(stripe, new_order(bill))
    assert place(bill).status_code == 409


def test_a_timeout_then_a_retry_mails_once(bill, lob, stripe):
    order_id = new_order(bill)
    lob.fail = lob_client.LobUnavailable("unreachable")
    pay(stripe, order_id)
    assert status(bill, order_id)["status"] == "paid" and stripe.refunds == []
    lob.created[order_id] = {"id": f"ltr_{order_id}", "tracking_number": "94", "expected_delivery_date": None}  # Lob made it after all
    lob.fail = None
    mail_tracking.run_hourly()
    assert status(bill, order_id)["status"] == "printing" and len(lob.sent_addresses) == 1


def test_lob_down_for_a_day_refunds_once(bill, lob, stripe):
    order_id = new_order(bill)
    lob.fail = lob_client.LobUnavailable("unreachable")
    pay(stripe, order_id)
    with get_db() as db:
        db.execute("UPDATE mail_orders SET paid_at = datetime('now', '-25 hours')")
    mail_tracking.run_hourly()
    mail_tracking.run_hourly()
    assert status(bill, order_id)["status"] == "refunded" and len(stripe.refunds) == 1


def test_a_rejected_letter_is_refunded_and_not_marked_sent(bill, lob, stripe):
    lob.fail = lob_client.LobRejected("http_422")
    order_id = new_order(bill)
    pay(stripe, order_id)
    assert status(bill, order_id)["status"] == "refunded" and len(stripe.refunds) == 1
    assert client.get("/api/m/bills", headers=bill[1]).json()["data"]["bills"][0]["sent_at"] is None


def test_a_failed_refund_is_retried(bill, lob, stripe):
    lob.fail, stripe.down = lob_client.LobRejected("http_422"), True
    order_id = new_order(bill)
    pay(stripe, order_id)
    assert status(bill, order_id)["status"] == "refund_pending"
    stripe.down = False
    mail_tracking.run_hourly()
    assert status(bill, order_id)["status"] == "refunded"


def test_a_crash_while_mailing_recovers(bill, lob, stripe):
    order_id = new_order(bill)
    lob.fail = lob_client.LobUnavailable("unreachable")
    pay(stripe, order_id)
    lob.fail = None
    with get_db() as db:
        db.execute("UPDATE mail_orders SET status = 'submitting', updated_at = datetime('now', '-1 hour')")
    mail_tracking.run_hourly()
    assert status(bill, order_id)["status"] == "printing"


# ── Cancel and track ───────────────────────────────────────────────────────────

def test_cancel_in_time_refunds_and_too_late_does_not(bill, lob, stripe):
    order_id = new_order(bill)
    pay(stripe, order_id)
    url = f"/api/m/mail-orders/{order_id}/cancel"
    with get_db() as db:
        db.execute("UPDATE mail_orders SET cancel_until = datetime('now', '-1 minute')")
    assert client.post(url, headers=bill[1]).status_code == 409 and stripe.refunds == []
    with get_db() as db:
        db.execute("UPDATE mail_orders SET cancel_until = datetime('now', '+1 hour')")
    assert client.post(url, headers=bill[1]).json()["data"]["status"] == "refunded"
    assert lob.canceled == [f"ltr_{order_id}"] and len(stripe.refunds) == 1
    assert client.get(f"/api/m/bills/{bill[0]}/timeline", headers=bill[1]).json()["data"]["state"] == "none"


def test_sending_it_yourself_after_canceling_is_the_first_letter(bill, stripe):
    order_id = new_order(bill)
    pay(stripe, order_id)
    client.post(f"/api/m/mail-orders/{order_id}/cancel", headers=bill[1])
    url = f"/api/m/bills/{bill[0]}/timeline"
    disputed = client.get(url, headers=bill[1]).json()["data"]["disputed"]
    assert disputed == order_payload(bill)["disputed"]
    client.post(f"/api/m/bills/{bill[0]}/sent", json={"channel": "email", "disputed": disputed}, headers=bill[1])
    data = client.get(url, headers=bill[1]).json()["data"]
    assert [s["kind"] for s in data["steps"]] == ["refunded", "sent", "waiting", "reply", "resolved"]
    assert data["disputed"] == disputed


def test_scans_out_of_order_still_end_delivered(bill, stripe):
    order_id = new_order(bill)
    pay(stripe, order_id)
    assert lob_event(order_id, "letter.certified.delivered").status_code == 200
    lob_event(order_id, "letter.certified.in_transit")
    lob_event(order_id, "letter.certified.delivered")
    assert status(bill, order_id)["status"] == "delivered"
    data = client.get(f"/api/m/bills/{bill[0]}/timeline", headers=bill[1]).json()["data"]
    assert (data["reply_due"], data["reply_due_basis"]) == ("2027-01-17", "delivery")
    assert [s["kind"] for s in data["steps"]].count("delivered") == 1


def test_bad_or_old_lob_signatures_are_refused(bill, stripe):
    order_id = new_order(bill)
    pay(stripe, order_id)
    assert lob_event(order_id, "letter.certified.delivered", signed=False).status_code == 400
    assert lob_event(order_id, "letter.certified.delivered", sent_at=time.time() - 900).status_code == 400
    assert status(bill, order_id)["status"] == "printing"


def test_daily_catch_up_reads_missed_scans_and_returns(bill, lob, stripe):
    order_id = new_order(bill)
    pay(stripe, order_id)
    lob.scans = [{"name": "In Transit", "time": "2026-12-17T10:00:00Z"}, {"name": "Returned to Sender", "time": "2026-12-20T10:00:00Z"}]
    mail_tracking.catch_up()
    data = client.get(f"/api/m/bills/{bill[0]}/timeline", headers=bill[1]).json()["data"]
    assert (data["state"], data["next_action"]) == ("returned", "fix_address")
    assert [o["public_id"] for o in mail_tracking.orders_needing_attention()] == [order_id]


# ── Privacy ────────────────────────────────────────────────────────────────────

def test_one_device_cannot_read_or_cancel_anothers_order(bill, stripe):
    order_id = new_order(bill)
    pay(stripe, order_id)
    _, other = new_device()
    assert client.get(f"/api/m/mail-orders/{order_id}", headers=other).status_code == 403
    assert client.post(f"/api/m/mail-orders/{order_id}/cancel", headers=other).status_code == 403


def stored_order():
    with get_db() as db:
        return dict(db.execute("SELECT * FROM mail_orders").fetchone())


def test_deleting_a_bill_cancels_refunds_and_wipes_the_letter(bill, lob, stripe):
    pay(stripe, new_order(bill))
    response = client.delete(f"/api/m/bills/{bill[0]}", headers=bill[1])
    assert response.json()["data"] == {"deleted": True, "letter_on_its_way": False}
    order = stored_order()
    assert len(stripe.refunds) == 1 and order["status"] == "refunded"
    assert [order[f] for f in ("bill_id", "device_id", "letter_text", "sender_json", "recipient_json")] == [None] * 5


def test_deleting_a_bill_after_delivery_keeps_only_the_payment_record(bill, lob, stripe):
    order_id = new_order(bill)
    pay(stripe, order_id)
    lob_event(order_id, "letter.certified.in_transit")
    assert client.delete(f"/api/m/bills/{bill[0]}", headers=bill[1]).json()["data"]["letter_on_its_way"] is True
    order = stored_order()
    assert stripe.refunds == [] and order["letter_text"] is None and order["amount_cents"] == config.MAIL_LETTER_PRICE_CENTS
    lob_event(order_id, "letter.certified.delivered")  # still arrives; must not fail on the missing bill
    assert stored_order()["status"] == "delivered"


def test_paying_after_the_bill_is_deleted_refunds(bill, lob, stripe):
    order_id = new_order(bill)
    client.delete(f"/api/m/bills/{bill[0]}", headers=bill[1])
    pay(stripe, order_id)
    assert lob.created == {} and len(stripe.refunds) == 1


def test_a_bill_with_a_website_dispute_can_be_deleted(bill):
    with get_db() as db:
        payment_id = db.execute("INSERT INTO dispute_payments (bill_id, amount_cents) VALUES (?, 4900)", (bill[0],)).lastrowid
        db.execute("INSERT INTO dispute_cases (bill_id, payment_id, patient_name, patient_email) VALUES (?, ?, 'J', 'j@example.com')", (bill[0], payment_id))
        db.execute("INSERT INTO esign_records (bill_id, patient_name, patient_email) VALUES (?, 'J', 'j@example.com')", (bill[0],))
    assert client.delete(f"/api/m/bills/{bill[0]}", headers=bill[1]).status_code == 200


def test_a_bill_with_a_recheck_notice_can_be_deleted(bill):
    with get_db() as db:
        db.execute("INSERT INTO bill_notices (bill_id, kind, message) VALUES (?, 'recheck', 'We rechecked this bill.')", (bill[0],))
    assert client.delete(f"/api/m/bills/{bill[0]}", headers=bill[1]).status_code == 200


def test_old_letters_lose_their_text_and_addresses(bill, stripe):
    order_id = new_order(bill)
    pay(stripe, order_id)
    lob_event(order_id, "letter.certified.delivered")
    mail_tracking.forget_old_letters()
    assert stored_order()["letter_text"]
    with get_db() as db:
        db.execute("UPDATE mail_orders SET updated_at = datetime('now', '-91 days')")
    mail_tracking.forget_old_letters()
    assert stored_order()["letter_text"] is None and stored_order()["sender_json"] is None


def test_errors_from_lob_never_carry_its_reply(monkeypatch, caplog):
    import io
    import urllib.error

    def refuse(*_args, **_kwargs):
        raise urllib.error.HTTPError("https://api.lob.com", 422, "bad", {}, io.BytesIO(b"Jordan Lee, 88 Palm Ave is invalid"))
    monkeypatch.setattr("urllib.request.urlopen", refuse)
    with pytest.raises(lob_client.LobRejected) as error:
        lob_client.get_letter("ltr_1")
    assert "Palm" not in str(error.value) + caplog.text


def test_lob_gets_a_key_a_use_type_and_the_suite(monkeypatch):
    sent = {}
    monkeypatch.setattr(lob_client, "_request", lambda method, path, body, headers: sent.update(body=body, headers=headers) or {"id": "ltr_1"})
    lob_client.create_letter(b"%PDF-1", SENDER, HOSPITAL, "order-1")
    assert sent["headers"]["Idempotency-Key"] == "order-1"
    for part in (b"operational", b"certified", b"Suite 300", b"Apt 4", b"%PDF-1"):
        assert part in sent["body"]


def test_mail_return_only_opens_the_app():
    response = client.get("/mail/return?result=https://evil.example")
    assert response.status_code == 302 and response.headers["location"] == "billkarma://mail-return?result=canceled"


def test_us_day_shows_an_evening_in_california_as_the_same_day():
    assert dispute_timeline.us_day("2026-12-16 03:00:00").isoformat() == "2026-12-15"


def test_letter_checkout_takes_cards_only(monkeypatch):
    """Stripe's Link button adds bank transfers and Klarna even when only cards are asked for, so it is off."""
    sent = {}
    monkeypatch.setattr(payment, "_stripe_post", lambda path, params: sent.update(params))
    payment.create_mail_checkout("order-1")
    assert (sent["payment_method_types[0]"], sent["wallet_options[link][display]"]) == ("card", "never")
    assert "payment_method_types[1]" not in sent


# ── Found in the 2.0 review ────────────────────────────────────────────────────

def timeline(bill):
    return client.get(f"/api/m/bills/{bill[0]}/timeline", headers=bill[1]).json()["data"]


def paid_order(bill, stripe):
    order_id = new_order(bill)
    pay(stripe, order_id)
    assert stored_order()["status"] == "printing"
    return order_id


def age_everything(days):
    old = mail_orders.hours_ago(24 * days)
    with get_db() as db:
        db.execute("UPDATE mail_orders SET created_at = ?, paid_at = ?, updated_at = ?", (old, old, old))
        db.execute("UPDATE dispute_events SET occurred_at = ?", (old,))


def printer_is_down(*_):
    raise lob_client.LobUnavailable("unreachable")


def follow_up_order(bill):
    letter = client.post(f"/api/m/bills/{bill[0]}/follow-up-letter", json={"requestor_name": "Jordan Lee", "account_number": "40921"},
                         headers=bill[1]).json()["data"]["letter"]
    return place(bill, kind="follow_up", letter_text=preview(bill, letter_text=letter)["letter_text"])


def test_a_lost_delivery_scan_does_not_block_the_follow_up(bill, lob, stripe):
    order_id = paid_order(bill, stripe)
    lob_event(order_id, "letter.certified.in_transit")
    assert follow_up_order(bill).status_code == 409  # still on its way
    age_everything(40)
    assert timeline(bill)["next_action"] == "follow_up"
    assert follow_up_order(bill).status_code == 200


def test_a_reply_before_the_delivery_scan_allows_a_follow_up(bill, lob, stripe):
    lob_event(paid_order(bill, stripe), "letter.certified.in_transit")
    client.post(f"/api/m/bills/{bill[0]}/reply", json={"kind": "needs_info"}, headers=bill[1])
    assert follow_up_order(bill).status_code == 200


def test_a_letter_usps_never_finished_is_wiped_too(bill, stripe):
    lob_event(paid_order(bill, stripe), "letter.certified.in_transit")
    mail_tracking.forget_old_letters()
    assert stored_order()["letter_text"]
    age_everything(91)
    mail_tracking.forget_old_letters()
    assert stored_order()["letter_text"] is None and stored_order()["recipient_json"] is None


def test_a_cancel_the_printer_did_not_answer_is_finished_for_them(bill, lob, stripe, monkeypatch):
    order_id = paid_order(bill, stripe)
    monkeypatch.setattr(lob_client, "cancel_letter", printer_is_down)
    data = client.post(f"/api/m/mail-orders/{order_id}/cancel", headers=bill[1]).json()["data"]
    assert (data["status"], data["cancel_pending"], data["can_cancel"], stripe.refunds) == ("printing", True, False, [])
    mail_tracking.retry_cancellations()
    assert stripe.refunds == []
    monkeypatch.setattr(lob_client, "cancel_letter", lob.cancel_letter)
    mail_tracking.retry_cancellations()
    mail_tracking.retry_cancellations()
    assert stored_order()["status"] == "refunded" and len(stripe.refunds) == 1


def test_a_cancel_that_worked_without_an_answer_is_refunded_at_once(bill, lob, stripe, monkeypatch):
    order_id = paid_order(bill, stripe)
    monkeypatch.setattr(lob_client, "cancel_letter", printer_is_down)
    monkeypatch.setattr(lob_client, "get_letter", lambda lob_id: {"id": lob_id, "deleted": True})
    assert client.post(f"/api/m/mail-orders/{order_id}/cancel", headers=bill[1]).json()["data"]["status"] == "refunded"


def test_a_late_cancel_the_printer_refuses_lets_the_letter_go(bill, lob, stripe, monkeypatch):
    order_id = paid_order(bill, stripe)
    monkeypatch.setattr(lob_client, "cancel_letter", printer_is_down)
    client.post(f"/api/m/mail-orders/{order_id}/cancel", headers=bill[1])

    def too_late(_):
        raise lob_client.LobRejected("http_422")
    monkeypatch.setattr(lob_client, "cancel_letter", too_late)
    mail_tracking.retry_cancellations()
    assert status(bill, order_id)["cancel_pending"] is False and stripe.refunds == []


@pytest.mark.parametrize("how", ["webhook", "daily job"])
def test_a_letter_deleted_at_lob_is_refunded(bill, lob, stripe, monkeypatch, how):
    order_id = paid_order(bill, stripe)
    if how == "webhook":
        lob_event(order_id, "letter.deleted")
    else:
        monkeypatch.setattr(lob_client, "get_letter", lambda lob_id: {"id": lob_id, "deleted": True})
        mail_tracking.catch_up()
    assert stored_order()["status"] == "refunded" and len(stripe.refunds) == 1


def test_deleting_the_bill_while_the_printer_is_down_still_cancels_later(bill, lob, stripe, monkeypatch):
    paid_order(bill, stripe)
    monkeypatch.setattr(lob_client, "cancel_letter", printer_is_down)
    client.delete(f"/api/m/bills/{bill[0]}", headers=bill[1])
    monkeypatch.setattr(lob_client, "cancel_letter", lob.cancel_letter)
    mail_tracking.retry_cancellations()
    assert stored_order()["status"] == "refunded" and len(stripe.refunds) == 1


def test_the_font_knows_which_characters_it_has():
    assert mail_letter.unprintable("José Núñez", "Łukasz Şahin Đặng", "Жанна – “$1,200” •\n" + "─" * 40) == []
    assert mail_letter.unprintable("李 小龙", "김", "अ", "ع", "ok 😀") == ["李", "小", "龙", "김", "अ", "ع", "😀"]


def test_characters_we_cannot_print_are_refused_before_payment(bill, stripe):
    sender = {**SENDER, "name": "李小龙 Lee"}
    shown = preview(bill, sender=sender)
    assert shown["unprintable"] == ["李", "小", "龙"]
    response = place(bill, sender=sender, letter_text=shown["letter_text"])
    assert response.status_code == 400 and "李" in response.json()["detail"] and stripe.sessions == {}


def test_accents_typed_as_separate_marks_are_joined(bill):
    assert "José" in mail_letter.prepare_text("José​", SENDER, HOSPITAL)


def test_the_team_gets_one_email_for_each_problem(bill, stripe, monkeypatch):
    sent = []
    monkeypatch.setattr(config, "OPS_NOTIFY_EMAIL", "ops@example.test")
    monkeypatch.setattr("email_service.send_email", lambda to, subject, body: sent.append((to, body)) or True)
    order_id = paid_order(bill, stripe)
    mail_tracking.run_hourly()
    assert sent == []
    lob_event(order_id, "letter.certified.returned_to_sender")
    mail_tracking.run_hourly()
    mail_tracking.run_hourly()
    assert len(sent) == 1 and sent[0][0] == "ops@example.test" and order_id in sent[0][1] and "Jordan" not in sent[0][1]


def test_an_alert_that_fails_to_send_is_tried_again(bill, stripe, monkeypatch):
    monkeypatch.setattr(config, "OPS_NOTIFY_EMAIL", "ops@example.test")
    lob_event(paid_order(bill, stripe), "letter.certified.returned_to_sender")
    monkeypatch.setattr("email_service.send_email", lambda *_: False)
    mail_tracking.run_hourly()
    sent = []
    monkeypatch.setattr("email_service.send_email", lambda *args: sent.append(args) or True)
    mail_tracking.run_hourly()
    assert len(sent) == 1


def refunded_in_stripe(full=True):
    event = {"type": "charge.refunded", "data": {"object": {"payment_intent": stored_order()["stripe_payment_intent_id"], "refunded": full}}}
    assert client.post("/stripe/webhook", json=event).status_code == 200 or client.post("/api/stripe/webhook", json=event).status_code == 200


def test_a_refund_made_in_stripe_stops_the_letter(bill, lob, stripe):
    order_id = paid_order(bill, stripe)
    refunded_in_stripe(full=False)
    assert stored_order()["status"] == "printing"
    refunded_in_stripe()
    assert stored_order()["status"] == "refunded" and lob.canceled == [f"ltr_{order_id}"]


def test_a_refund_in_stripe_after_mailing_shows_on_the_timeline(bill, lob, stripe):
    lob_event(paid_order(bill, stripe), "letter.certified.in_transit")
    refunded_in_stripe()
    refunded_in_stripe()
    data = timeline(bill)
    assert data["state"] == "in_transit" and [s["kind"] for s in data["steps"]].count("money_back") == 1


def dispute_in_stripe(event, status):
    data = {"payment_intent": stored_order()["stripe_payment_intent_id"], "status": status}
    assert client.post("/api/stripe/webhook", json={"type": f"charge.dispute.{event}", "data": {"object": data}}).status_code == 200


def test_a_chargeback_stops_the_letter_without_paying_twice(bill, lob, stripe):
    order_id = paid_order(bill, stripe)
    dispute_in_stripe("created", "needs_response")
    assert stored_order()["status"] == "refunded" and lob.canceled == [f"ltr_{order_id}"] and stripe.refunds == []
    dispute_in_stripe("closed", "lost")
    assert stripe.refunds == []


def test_a_won_chargeback_for_a_stopped_letter_is_refunded(bill, lob, stripe):
    paid_order(bill, stripe)
    dispute_in_stripe("created", "needs_response")
    dispute_in_stripe("closed", "won")
    dispute_in_stripe("closed", "won")
    assert stored_order()["status"] == "refunded" and len(stripe.refunds) == 1


def test_a_question_from_the_bank_gets_a_normal_refund(bill, lob, stripe):
    paid_order(bill, stripe)
    dispute_in_stripe("created", "warning_needs_response")
    assert stored_order()["status"] == "refunded" and len(stripe.refunds) == 1


def test_a_chargeback_after_mailing_changes_nothing(bill, lob, stripe):
    lob_event(paid_order(bill, stripe), "letter.certified.in_transit")
    dispute_in_stripe("created", "needs_response")
    dispute_in_stripe("closed", "won")
    assert stored_order()["status"] == "in_transit" and stripe.refunds == []


def test_a_letter_lob_could_not_print_is_refunded_within_the_hour(bill, lob, stripe, monkeypatch):
    paid_order(bill, stripe)
    mail_tracking.run_hourly()
    assert stored_order()["status"] == "printing"
    monkeypatch.setattr(lob_client, "get_letter", lambda _: {"status": "failed"})
    mail_tracking.run_hourly()
    assert stored_order()["status"] == "refunded" and len(stripe.refunds) == 1


def test_printing_shows_once_after_a_refund_that_came_too_late(bill, lob, stripe):
    paid_order(bill, stripe)
    with get_db() as db:
        db.execute("UPDATE mail_orders SET cancel_until = datetime('now', '-1 minute')")
    refunded_in_stripe()
    assert [s["kind"] for s in timeline(bill)["steps"]][:3] == ["approved", "money_back", "printing"]


def test_the_cancel_time_comes_from_lob(bill, lob, stripe):
    order_id = new_order(bill)
    lob.fail = lob_client.LobUnavailable("unreachable")
    pay(stripe, order_id)
    lob.created[order_id] = {"id": f"ltr_{order_id}", "send_date": "2030-01-01T12:00:00.000Z"}
    mail_tracking.run_hourly()
    assert status(bill, order_id)["cancel_until"] == "2030-01-01 11:45:00"


def test_a_slow_printer_does_not_hold_up_other_pages(bill, lob, stripe, monkeypatch):
    import asyncio

    import httpx

    import main
    paid_order(bill, stripe)
    monkeypatch.setattr(lob_client, "cancel_letter", lambda _: time.sleep(1.5))

    async def both():
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=main.app), base_url="http://test") as http:
            deleting = asyncio.create_task(http.delete(f"/api/m/bills/{bill[0]}", headers=bill[1]))
            await asyncio.sleep(0.2)
            await http.get("/mail/return")
            assert not deleting.done()
            assert (await deleting).json()["data"]["letter_on_its_way"] is False
    asyncio.run(both())


def lost_letter(bill, lob, stripe):
    """Lob made the letter, but its answer never reached us."""
    order_id = new_order(bill)
    lob.fail = lob_client.LobUnavailable("unreachable")
    pay(stripe, order_id)
    lob.created[order_id] = {"id": f"ltr_{order_id}", "tracking_number": "94", "send_date": "2030-01-01T12:00:00Z"}
    lob.fail = None
    return order_id


def test_canceling_after_a_lost_answer_stops_the_letter_lob_made(bill, lob, stripe):
    order_id = lost_letter(bill, lob, stripe)
    assert client.post(f"/api/m/mail-orders/{order_id}/cancel", headers=bill[1]).status_code == 200
    assert stored_order()["status"] == "refunded" and lob.canceled == [f"ltr_{order_id}"] and len(stripe.refunds) == 1


def test_no_refund_until_lob_says_whether_it_made_the_letter(bill, lob, stripe, monkeypatch):
    order_id = lost_letter(bill, lob, stripe)
    with get_db() as db:
        db.execute("UPDATE mail_orders SET paid_at = datetime('now', '-25 hours')")
    with monkeypatch.context() as patch:
        patch.setattr(lob_client, "find_letter", lambda _: (_ for _ in ()).throw(lob_client.LobUnavailable("unreachable")))
        mail_tracking.run_hourly()
        assert client.post(f"/api/m/mail-orders/{order_id}/cancel", headers=bill[1]).json()["data"]["cancel_pending"] is True
        assert stripe.refunds == []
    mail_tracking.retry_cancellations()
    assert stored_order()["status"] == "refunded" and lob.canceled == [f"ltr_{order_id}"] and len(stripe.refunds) == 1


def test_deleting_the_bill_after_a_lost_answer_stops_the_letter(bill, lob, stripe):
    order_id = lost_letter(bill, lob, stripe)
    assert client.delete(f"/api/m/bills/{bill[0]}", headers=bill[1]).json()["data"]["letter_on_its_way"] is False
    assert stored_order()["status"] == "refunded" and lob.canceled == [f"ltr_{order_id}"]


def test_a_stripe_refund_while_the_letter_is_being_handed_over_stops_it(bill, lob, stripe):
    order_id = new_order(bill)
    create = lob.create_letter

    def refunded_meanwhile(*args):
        refunded_in_stripe()
        return create(*args)

    lob_client.create_letter = refunded_meanwhile  # the lob fixture puts the real one back
    pay(stripe, order_id)
    assert stored_order()["status"] == "refunded" and lob.canceled == [f"ltr_{order_id}"]


def test_a_partial_refund_is_topped_up_to_the_full_amount(monkeypatch):
    monkeypatch.setattr(payment, "get_session", lambda _: {"payment_intent": "pi_1", "amount_total": 1499})
    refunds = [{"amount": 500, "status": "succeeded"}, {"amount": 999, "status": "failed"}]
    monkeypatch.setattr(payment, "_stripe_get", lambda _: {"data": refunds})
    posted = []
    monkeypatch.setattr(payment, "_stripe_post", lambda path, fields: posted.append(fields["amount"]))
    payment.issue_refund_for_checkout_session("cs_1")
    refunds.append({"amount": 999, "status": "pending"})
    payment.issue_refund_for_checkout_session("cs_1")
    assert posted == ["999"]


def test_nothing_is_printed_under_lobs_address_box():
    from io import BytesIO
    from pypdf import PdfReader
    pages = PdfReader(BytesIO(mail_letter.make_pdf("\n".join(["December 16, 2026", "Jordan Lee"] * 60)))).pages
    top = [page.images[0].image.convert("L").crop((0, 0, mail_letter.PAGE[0], 3 * mail_letter.DPI)).getextrema() for page in pages[:2]]
    assert top[0][0] == top[0][1] and top[1][0] != top[1][1]  # one flat color on page 1, text on page 2
