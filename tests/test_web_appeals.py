"""Appeals on the website (/appeals/): the free check, the two plans, the included mailing or fax, and reminder emails."""

import re
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient

import config
import device_appeals
import email_service
import fax_client
import feature_flags
import lob_client
import mail_orders
import main
import mobile_mail_routes
import payment
import web_appeals
from db import get_db
from tests.test_appeals import AppealLob, appeals_on, denial, jpeg  # noqa: F401
from tests.test_appeals_next import FakeSinch
from tests.test_mail_orders import FakeStripe
from tests.test_mobile_routes import mobile_setup  # noqa: F401  (SLIM_LAUNCH on, like production)

SENDER = {"name": "Alex Rivera", "line1": "12 Oak St", "line2": "", "city": "Austin", "state": "TX", "zip": "78701"}
INSURER = {"name": "Appeals Unit", "line1": "PO Box 10341", "line2": "", "city": "Van Nuys", "state": "CA", "zip": "91410"}


class WebStripe(FakeStripe):
    def payment_checkout(self, product_name, amount_cents, email, metadata, success_url, cancel_url, cards_only=False):
        session = {"id": f"cs_web_{len(self.sessions)}", "url": "https://checkout.stripe.com/web", "payment_status": "unpaid",
                   "currency": "usd", "amount_total": amount_cents, "payment_intent": f"pi_web_{len(self.sessions)}",
                   "metadata": {key: str(value) for key, value in metadata.items()}, "customer_details": {"email": "alex@example.com"},
                   "success_url": success_url}
        self.sessions[session["id"]] = session
        return session


@pytest.fixture
def web(monkeypatch, appeals_on):
    stripe, lob = WebStripe(), AppealLob()
    monkeypatch.setattr(payment, "create_payment_checkout", stripe.payment_checkout)
    monkeypatch.setattr(payment, "create_mail_checkout", stripe.checkout)
    monkeypatch.setattr(payment, "get_session", lambda session_id: stripe.sessions[session_id])
    monkeypatch.setattr(payment, "issue_refund_for_checkout_session", stripe.refund)
    for name in ("create_letter", "find_letter", "get_letter", "cancel_letter", "verify_address"):
        monkeypatch.setattr(lob_client, name, getattr(lob, name))
    mobile_mail_routes._checked.clear()
    for key, value in {"STRIPE_SECRET_KEY": "sk_test_x", "STRIPE_WEBHOOK_SECRET": "", "DEBUG": True, "MAIL_LETTERS_ENABLED": True,
                       "LOB_API_KEY": "test_x", "ALLOW_TEST_PURCHASES": True}.items():
        monkeypatch.setattr(config, key, value)
    return {"stripe": stripe, "lob": lob}


def browser() -> TestClient:
    return TestClient(main.app, base_url="http://testserver")


def upload(page: TestClient) -> int:
    response = page.post("/appeals/start", files=[("pages", ("letter.jpg", jpeg(), "image/jpeg"))], follow_redirects=False)
    assert response.status_code == 303, response.text
    return int(response.headers["location"].rsplit("/", 1)[1])


def pay(stripe: WebStripe, appeal_id: int, plan: str, **changes) -> dict:
    session = next(s for s in stripe.sessions.values() if s["metadata"].get("appeal_id") == str(appeal_id)
                   and s["metadata"].get("plan") == plan)
    session.update({"payment_status": "paid", **changes})
    main_client = TestClient(main.app)
    assert main_client.post("/api/stripe/webhook", json={"type": "checkout.session.completed", "data": {"object": session}}).status_code == 200
    return session


def buy(page: TestClient, stripe: WebStripe, appeal_id: int, plan: str) -> dict:
    response = page.post(f"/appeals/case/{appeal_id}/checkout", data={"plan": plan}, follow_redirects=False)
    assert response.status_code == 303 and response.headers["location"].startswith("https://checkout.stripe.com/"), response.text
    return pay(stripe, appeal_id, plan)


def case(appeal_id: int) -> dict:
    with get_db() as db:
        return dict(db.execute("SELECT * FROM device_appeals WHERE id = ?", (appeal_id,)).fetchone())


# ── The free check ──

def test_the_landing_page_is_public_and_not_hidden_by_slim_launch(web):
    page = browser().get("/appeals/")
    assert page.status_code == 200 and 'action="/appeals/start"' in page.text
    assert "FAQPage" in page.text and "Appeal it tonight" in page.text
    assert browser().get("/appeals", follow_redirects=False).status_code == 301


def test_with_appeals_off_the_page_says_soon_and_reads_nothing(web, monkeypatch):
    monkeypatch.setattr(config, "APP_APPEALS_ENABLED", False)
    feature_flags.set_mode("appeals", "off")
    page = browser()
    assert "open soon" in page.get("/appeals/").text
    assert page.post("/appeals/start", files=[("pages", ("l.jpg", jpeg(), "image/jpeg"))]).status_code == 503


def test_uploading_a_denial_shows_the_free_result_to_this_browser_only(web):
    page = browser()
    appeal_id = upload(page)
    result = page.get(f"/appeals/case/{appeal_id}")
    assert result.status_code == 200
    assert "Your appeal letter" in result.text and "Done for you" in result.text and "$49" in result.text
    assert "googletagmanager" not in result.text  # a page about one person's denial sends nothing to Google
    assert browser().get(f"/appeals/case/{appeal_id}").status_code == 404
    assert case(appeal_id)["source"] == "web" and case(appeal_id)["device_id"].startswith("web_")


def test_the_name_and_ids_are_not_stored_but_fill_in_the_letter(web):
    page = browser()
    appeal_id = upload(page)
    row = case(appeal_id)
    assert "Alex Rivera" not in str(row.values()) and "U12345678901" not in str(row.values())
    buy(page, web["stripe"], appeal_id, "letter")
    letter = page.get(f"/appeals/case/{appeal_id}/letter")
    assert letter.status_code == 200 and 'value="Alex Rivera"' in letter.text


def test_a_cookie_from_another_browser_opens_nothing(web):
    appeal_id = upload(browser())
    stranger = browser()
    stranger.cookies.set(config.WEB_APPEAL_COOKIE, web_appeals.new_browser_key(), path="/appeals")
    assert stranger.get(f"/appeals/case/{appeal_id}").status_code == 404
    assert stranger.post(f"/appeals/case/{appeal_id}/checkout", data={"plan": "letter"}).status_code == 404


# ── Buying ──

def test_the_letter_plan_unlocks_the_letter_and_pdf(web):
    page = browser()
    appeal_id = upload(page)
    assert page.get(f"/appeals/case/{appeal_id}/letter", follow_redirects=False).status_code == 303  # not yet
    session = buy(page, web["stripe"], appeal_id, "letter")
    assert session["amount_total"] == config.WEB_APPEAL_LETTER_CENTS
    row = case(appeal_id)
    assert row["unlocked_at"] and row["web_plan"] == "letter" and row["web_email"] == "alex@example.com"
    written = page.post(f"/appeals/case/{appeal_id}/letter", data={"name": "Alex Rivera", "member_id": "U1", "claim_number": "C1"})
    assert written.status_code == 200 and "Alex Rivera" in written.text and "Download the PDF" in written.text
    assert "Mail it certified" not in written.text  # sending is in the other plan
    text = re.search(r'<textarea[^>]*>(.*?)</textarea>', written.text, re.S).group(1)
    import html
    pdf = page.post(f"/appeals/case/{appeal_id}/pdf", data={"letter_text": html.unescape(text)})
    assert pdf.status_code == 200 and pdf.content.startswith(b"%PDF")


def test_paying_less_than_the_price_unlocks_nothing(web):
    page = browser()
    appeal_id = upload(page)
    page.post(f"/appeals/case/{appeal_id}/checkout", data={"plan": "all_in"}, follow_redirects=False)
    pay(web["stripe"], appeal_id, "all_in", amount_total=100)
    assert not case(appeal_id)["unlocked_at"]


def test_the_return_page_unlocks_even_before_the_webhook(web):
    page = browser()
    appeal_id = upload(page)
    page.post(f"/appeals/case/{appeal_id}/checkout", data={"plan": "letter"}, follow_redirects=False)
    session = next(iter(web["stripe"].sessions.values()))
    session["payment_status"] = "paid"
    assert page.get(f"/appeals/case/{appeal_id}/paid?session_id={session['id']}", follow_redirects=False).status_code == 303
    assert case(appeal_id)["web_plan"] == "letter"


def test_a_refund_locks_the_appeal_again(web, monkeypatch):
    monkeypatch.setattr(payment, "_stripe_get", lambda path: {"data": []})  # no bill report was bought with this payment
    page = browser()
    appeal_id = upload(page)
    session = buy(page, web["stripe"], appeal_id, "letter")
    charge = {"payment_intent": session["payment_intent"], "refunded": True}
    assert TestClient(main.app).post("/api/stripe/webhook", json={"type": "charge.refunded", "data": {"object": charge}}).status_code == 200
    assert not case(appeal_id)["unlocked_at"]


# ── Done for you ──

def write(page, appeal_id) -> str:
    import html
    written = page.post(f"/appeals/case/{appeal_id}/letter", data={"name": "Alex Rivera", "member_id": "U1", "claim_number": "C1"})
    return html.unescape(re.search(r'<textarea[^>]*>(.*?)</textarea>', written.text, re.S).group(1))


def address_fields() -> dict:
    fields = {f"sender_{key}": value for key, value in SENDER.items()}
    fields.update({f"recipient_{key}": value for key, value in INSURER.items()})
    return fields


def test_all_in_mails_the_letter_once_with_its_own_payment(web):
    page = browser()
    appeal_id = upload(page)
    session = buy(page, web["stripe"], appeal_id, "all_in")
    assert session["amount_total"] == config.WEB_APPEAL_ALL_IN_CENTS
    text = write(page, appeal_id)
    files = [item["id"] for item in device_appeals.files(appeal_id)]
    sent = page.post(f"/appeals/case/{appeal_id}/send", data={"letter_text": text, "channel": "mail", "consent": "yes",
                                                              "attachments": files, **address_fields()}, follow_redirects=False)
    assert sent.status_code == 303 and sent.headers["location"].endswith("done=mailed"), sent.text
    order = web_appeals.prepaid_order(case(appeal_id))
    assert order["prepaid"] == 1 and order["stripe_session_id"] == session["id"] and len(web["lob"].pdfs) == 1
    assert len(web["stripe"].sessions) == 1  # no second checkout
    again = page.post(f"/appeals/case/{appeal_id}/send", data={"letter_text": text, "channel": "mail", "consent": "yes",
                                                               **address_fields()})
    assert again.status_code == 409 and len(web["lob"].pdfs) == 1


def test_a_failed_included_mailing_refunds_only_its_part(web):
    page = browser()
    appeal_id = upload(page)
    session = buy(page, web["stripe"], appeal_id, "all_in")
    order_id = web_appeals.send_included(case(appeal_id), "Dear Appeals Unit,\n\nPlease review.\n\nAlex Rivera", SENDER, INSURER, [], 1, "mail")
    order = mail_orders._by_id(order_id)
    mail_orders.move(order, ("paid",), "refund_pending")
    mail_orders.refund(order_id)
    assert web["stripe"].partial == [(session["id"], config.MAIL_LETTER_PRICE_CENTS)]
    assert case(appeal_id)["unlocked_at"]  # the letter is still theirs


def test_all_in_can_fax_when_fax_is_on(web, monkeypatch):
    sinch = FakeSinch()
    monkeypatch.setattr(fax_client, "send", sinch.send)
    monkeypatch.setattr(fax_client, "get", sinch.get)
    for key in ("SINCH_PROJECT_ID", "SINCH_KEY_ID", "SINCH_KEY_SECRET"):
        monkeypatch.setattr(config, key, "x")
    feature_flags.set_mode("appeal_fax", "on")
    page = browser()
    appeal_id = upload(page)
    buy(page, web["stripe"], appeal_id, "all_in")
    text = write(page, appeal_id)
    assert page.post(f"/appeals/case/{appeal_id}/send", data={"letter_text": text, "channel": "fax", "consent": "yes",
                                                              "fax": "555-0142"}).status_code == 400
    sent = page.post(f"/appeals/case/{appeal_id}/send", data={"letter_text": text, "channel": "fax", "consent": "yes",
                                                              "fax": "1-866-555-0142"}, follow_redirects=False)
    assert sent.status_code == 303 and sinch.sent[0]["to"] == "+18665550142"


def test_sending_needs_consent_and_the_all_in_plan(web):
    page = browser()
    appeal_id = upload(page)
    buy(page, web["stripe"], appeal_id, "letter")
    text = write(page, appeal_id)
    assert page.post(f"/appeals/case/{appeal_id}/send", data={"letter_text": text, "channel": "mail", "consent": "yes",
                                                              **address_fields()}).status_code == 402
    assert web["lob"].pdfs == {}


def test_the_hold_note_comes_with_all_in_and_the_call_script_is_free(web):
    page = browser()
    appeal_id = upload(page)
    assert page.get(f"/appeals/case/{appeal_id}/text/billing_hold", follow_redirects=False).status_code == 303
    assert "72 hours" in page.get(f"/appeals/case/{appeal_id}/text/urgent_call").text
    buy(page, web["stripe"], appeal_id, "all_in")
    note = page.get(f"/appeals/case/{appeal_id}/text/billing_hold")
    assert note.status_code == 200 and "collections" in note.text and "Alex Rivera" in note.text


def test_marking_it_sent_deletes_our_copy_of_the_denial(web):
    page = browser()
    appeal_id = upload(page)
    buy(page, web["stripe"], appeal_id, "letter")
    assert device_appeals.files(appeal_id)
    page.post(f"/appeals/case/{appeal_id}/event", data={"kind": "sent", "channel": "portal"})
    assert case(appeal_id)["sent_on"] and not [f for f in device_appeals.files(appeal_id) if f["role"] == "denial"]


# ── Emails ──

def test_an_email_gets_one_nudge_and_deadline_reminders_without_naming_the_insurer(web, monkeypatch):
    sent = []
    monkeypatch.setattr(email_service, "send_email", lambda to, subject, html, text="": sent.append((to, subject, html + text)) or True)
    page = browser()
    appeal_id = upload(page)
    assert page.post(f"/appeals/case/{appeal_id}/email", data={"email": "nope"}).status_code == 400
    assert page.post(f"/appeals/case/{appeal_id}/email", data={"email": "alex@example.com"}, follow_redirects=False).status_code == 303
    created = date.fromisoformat(str(case(appeal_id)["created_at"])[:10])
    assert web_appeals.send_due_emails(created) == 0  # not on the first day
    assert web_appeals.send_due_emails(created + timedelta(days=2)) == 1
    assert web_appeals.send_due_emails(created + timedelta(days=3)) == 0  # one nudge only
    by, _ = device_appeals.deadline(case(appeal_id))
    assert web_appeals.send_due_emails(by - timedelta(days=10)) == 1
    assert web_appeals.send_due_emails(by - timedelta(days=2)) == 1
    assert web_appeals.send_due_emails(by - timedelta(days=1)) == 0
    for _, subject, body in sent:
        assert "Ambetter" not in subject + body and "2,840" not in subject + body
    token = case(appeal_id)["web_email_token"]
    assert page.get(f"/appeals/unsubscribe/{token}").status_code == 200
    assert case(appeal_id)["web_email"] is None


def test_no_emails_once_it_is_sent(web, monkeypatch):
    monkeypatch.setattr(email_service, "send_email", lambda *a, **k: True)
    page = browser()
    appeal_id = upload(page)
    page.post(f"/appeals/case/{appeal_id}/email", data={"email": "alex@example.com"})
    device_appeals.update(appeal_id, {"sent_on": date.today().isoformat()})
    assert web_appeals.due_emails(date.today() + timedelta(days=5)) == []


def test_the_sitemap_and_nav_show_appeals_while_they_are_open(web):
    page = browser()
    assert "/appeals/" in page.get("/sitemap-core.xml").text or "/appeals/" in page.get("/sitemap.xml").text
    assert 'href="/appeals/"' in page.get("/").text


def test_deleting_a_web_appeal_removes_it(web):
    page = browser()
    appeal_id = upload(page)
    assert page.post(f"/appeals/case/{appeal_id}/delete", follow_redirects=False).status_code == 303
    assert page.get(f"/appeals/case/{appeal_id}").status_code == 404


def test_ops_sales_counts_web_appeals_and_needs_sign_in(web, monkeypatch):
    import sales
    page = browser()
    appeal_id = upload(page)
    buy(page, web["stripe"], appeal_id, "all_in")
    totals = sales.since(date.today() - timedelta(days=1))
    row = next(r for r in totals["rows"] if r["product"] == "Appeal done for you, web")
    assert row == {"product": "Appeal done for you, web", "count": 1, "cents": config.WEB_APPEAL_ALL_IN_CENTS}
    assert totals["web_appeal_funnel"]["bought"] == 1
    monkeypatch.setattr(config, "ADMIN_API_TOKEN", "ops-secret")
    assert browser().get("/ops/sales").status_code == 403
    shown = browser().get("/ops/sales", headers={"x-admin-token": "ops-secret"})
    assert shown.status_code == 200 and "Appeal done for you, web" in shown.text


# ── Found in QA: paying twice, upgrading, getting back from another device ──

@pytest.fixture
def mails(monkeypatch):
    sent = []
    monkeypatch.setattr(email_service, "send_email", lambda to, subject, html, text="": sent.append((to, subject, html, text)) or True)
    return sent


def webhook(session: dict) -> None:
    assert TestClient(main.app).post("/api/stripe/webhook", json={"type": "checkout.session.completed",
                                                                  "data": {"object": session}}).status_code == 200


def events(appeal_id: int, kind: str) -> int:
    return len([e for e in device_appeals.events(appeal_id) if e["kind"] == kind])


def test_the_webhook_twice_and_the_return_page_record_one_payment(web, mails):
    page = browser()
    appeal_id = upload(page)
    session = buy(page, web["stripe"], appeal_id, "letter")
    webhook(session)
    page.get(f"/appeals/case/{appeal_id}/paid?session_id={session['id']}")
    assert events(appeal_id, "unlocked") == 1 and len(mails) == 1 and web["stripe"].refunds == []


def test_a_second_payment_for_a_bought_appeal_is_refunded(web, mails):
    page = browser()
    appeal_id = upload(page)
    first = buy(page, web["stripe"], appeal_id, "letter")
    second = {**first, "id": "cs_other_tab", "payment_intent": "pi_other_tab"}  # the same plan, paid in another tab
    webhook(second)
    row = case(appeal_id)
    assert web["stripe"].refunds == ["cs_other_tab"] and row["web_session_id"] == first["id"] and row["web_plan"] == "letter"


def test_a_letter_buyer_can_switch_to_done_for_you_and_the_letter_payment_is_refunded(web, mails):
    page = browser()
    appeal_id = upload(page)
    letter = buy(page, web["stripe"], appeal_id, "letter")
    assert "Switch to done for you" in page.get(f"/appeals/case/{appeal_id}").text
    response = page.post(f"/appeals/case/{appeal_id}/checkout", data={"plan": "all_in"}, follow_redirects=False)
    assert response.headers["location"].startswith("https://checkout.stripe.com/")
    all_in = next(s for s in web["stripe"].sessions.values() if s["metadata"]["plan"] == "all_in")
    all_in["payment_status"] = "paid"
    page.get(f"/appeals/case/{appeal_id}/paid?session_id={all_in['id']}")  # the return page alone is enough
    row = case(appeal_id)
    assert row["web_plan"] == "all_in" and row["web_session_id"] == all_in["id"] and web["stripe"].refunds == [letter["id"]]
    webhook(all_in)
    webhook(letter)  # Stripe retrying the old one changes nothing
    assert case(appeal_id)["web_plan"] == "all_in" and set(web["stripe"].refunds) == {letter["id"]}
    assert "Switch to done for you" not in page.get(f"/appeals/case/{appeal_id}").text


def link_from(mails) -> str:
    return re.search(r"(http://testserver/appeals/open/\S+)", mails[-1][3]).group(1).replace("http://testserver", "")


def test_the_paid_email_has_a_link_that_opens_the_appeal_on_another_device(web, mails, monkeypatch):
    monkeypatch.setattr(config, "APP_URL", "http://testserver")
    page = browser()
    appeal_id = upload(page)
    buy(page, web["stripe"], appeal_id, "letter")
    to, subject, html_body, text = mails[-1]
    assert to == "alex@example.com" and "Ambetter" not in html_body + text and "2,840" not in html_body + text
    link = link_from(mails)
    assert case(appeal_id)["web_link"] is None  # the key isn't kept once the email is out
    phone = browser()
    shown = phone.get(link)
    assert shown.status_code == 200 and "Open my appeal" in shown.text and "set-cookie" not in shown.headers  # a visit alone opens nothing
    opened = phone.post(link, follow_redirects=False)
    assert opened.status_code == 303 and phone.get(f"/appeals/case/{appeal_id}").status_code == 200
    assert browser().get(link[:-4] + "AAAA").status_code == 410
    busy = browser()
    upload(busy)  # this browser has its own appeal: the link won't hide it
    assert busy.post(link).status_code == 409
    monkeypatch.setattr(config, "WEB_APPEAL_LINK_DAYS", 0)
    import time
    time.sleep(1.1)
    assert browser().get(link).status_code == 410


def test_without_an_email_from_stripe_the_page_asks_for_one_and_sends_the_link(web, mails):
    page = browser()
    appeal_id = upload(page)
    page.post(f"/appeals/case/{appeal_id}/checkout", data={"plan": "letter"}, follow_redirects=False)
    pay(web["stripe"], appeal_id, "letter", customer_details={})
    assert mails == [] and case(appeal_id)["web_email"] is None
    shown = page.get(f"/appeals/case/{appeal_id}").text
    assert "Email me a link to this appeal" in shown
    saved = page.post(f"/appeals/case/{appeal_id}/email", data={"email": "alex@example.com"}, follow_redirects=False)
    assert saved.headers["location"].endswith("done=linked") and "/appeals/open/" in mails[-1][3]


def test_done_for_you_is_not_offered_anywhere_when_nothing_can_be_sent(web, monkeypatch):
    monkeypatch.setattr(config, "MAIL_LETTERS_ENABLED", False)
    page = browser()
    assert "Done for you" not in page.get("/appeals/").text
    appeal_id = upload(page)
    assert "Do it for me" not in page.get(f"/appeals/case/{appeal_id}").text
    assert page.post(f"/appeals/case/{appeal_id}/checkout", data={"plan": "all_in"}).status_code == 409


def test_a_refunded_included_mailing_says_so_and_lets_them_mark_it_sent(web, mails):
    page = browser()
    appeal_id = upload(page)
    buy(page, web["stripe"], appeal_id, "all_in")
    order_id = web_appeals.send_included(case(appeal_id), "Dear Appeals Unit,\n\nPlease review.\n\nAlex Rivera", SENDER, INSURER, [], 1, "mail")
    shown = page.get(f"/appeals/case/{appeal_id}").text
    assert "Being printed and mailed" in shown and "I sent it" not in shown
    mail_orders.move(mail_orders._by_id(order_id), ("paid",), "refund_pending")
    mail_orders.refund(order_id)
    shown = page.get(f"/appeals/case/{appeal_id}").text
    assert "Being printed and mailed" not in shown and "We couldn't mail your letter" in shown
    assert "$14.99 of your payment was refunded" in shown and "I sent it" in shown


def test_a_form_from_another_site_cant_replace_this_browsers_appeals(web):
    page = browser()
    appeal_id = upload(page)
    refused = page.post("/appeals/start", files=[("pages", ("l.jpg", jpeg(), "image/jpeg"))],
                        headers={"Origin": "https://elsewhere.example"}, follow_redirects=False)
    assert refused.status_code == 403 and "set-cookie" not in refused.headers
    assert page.get(f"/appeals/case/{appeal_id}").status_code == 200


def test_an_empty_upload_and_the_daily_limit_get_plain_answers(web, monkeypatch):
    page = browser()
    empty = page.post("/appeals/start", files=[("pages", ("", b"", "application/octet-stream"))])
    assert empty.status_code == 400 and "Choose between 1 and" in empty.text
    monkeypatch.setattr(config, "WEB_APPEAL_SCANS_PER_IP_PER_DAY", 0)
    limited = page.post("/appeals/start", files=[("pages", ("l.jpg", jpeg(), "image/jpeg"))])
    assert limited.status_code == 429 and "bill checks" not in limited.text and "come back tomorrow" in limited.text


def test_a_billing_problem_still_offers_the_letter_if_the_provider_wont_fix_it(web, appeals_on):
    appeals_on["value"] = denial(denial_codes=["CO-16"], denial_reason_text="Missing information.")
    page = browser()
    appeal_id = upload(page)
    shown = page.get(f"/appeals/case/{appeal_id}").text
    assert "to fix" in shown and "If they won't fix it, appeal" in shown and "Get my letter" in shown


def test_care_not_had_yet_can_ask_for_the_fast_decision(web, appeals_on):
    appeals_on["value"] = denial(is_prior_authorization=True, service_date=None)
    page = browser()
    appeal_id = upload(page)
    assert "I need it soon" in page.get(f"/appeals/case/{appeal_id}").text
    urgent = page.post(f"/appeals/case/{appeal_id}/timing", data={"timing": "urgent"}, follow_redirects=True)
    assert "They have 72 hours" in urgent.text and case(appeal_id)["timing"] == "urgent"
    page.post(f"/appeals/case/{appeal_id}/timing", data={"timing": "pre_service"})
    assert case(appeal_id)["timing"] == "pre_service"
    appeals_on["value"] = denial()
    after = browser()
    other = upload(after)  # care already had: no fast appeal
    assert after.post(f"/appeals/case/{other}/timing", data={"timing": "urgent"}).status_code == 400


def test_pages_about_one_persons_appeal_are_not_cached_and_escape_what_they_typed(web, mails):
    page = browser()
    appeal_id = upload(page)
    assert "no-store" in page.get(f"/appeals/case/{appeal_id}").headers["cache-control"]
    buy(page, web["stripe"], appeal_id, "all_in")
    written = page.post(f"/appeals/case/{appeal_id}/letter", data={"name": "</textarea><script>alert(1)</script>", "member_id": '"><b>x'})
    assert "no-store" in written.headers["cache-control"]
    assert "<script>alert(1)" not in written.text and '"><b>x' not in written.text
    empty = page.post(f"/appeals/case/{appeal_id}/send", data={"letter_text": " ", "channel": "mail", "consent": "yes", **address_fields()})
    assert empty.status_code == 400 and "Your letter is empty" in empty.text


# ── Steps the app has: picking the reason, and dating what happened ──

def test_an_unclear_reason_can_be_picked_and_the_letter_follows_it(web):
    page = browser()
    appeal_id = upload(page)
    device_appeals.update(appeal_id, {"category": "other", "category_confidence": 0.4})
    shown = page.get(f"/appeals/case/{appeal_id}").text
    assert "Which one fits best?" in shown and 'value="prior_auth"' in shown
    assert page.post(f"/appeals/case/{appeal_id}/reason", data={"category": "made_up"}).status_code == 400
    assert page.post(f"/appeals/case/{appeal_id}/reason", data={"category": "prior_auth"}, follow_redirects=False).status_code == 303
    row = case(appeal_id)
    assert row["category"] == "prior_auth" and row["category_chosen_by_person"] == 1
    assert "Which one fits best?" not in page.get(f"/appeals/case/{appeal_id}").text
    assert browser().post(f"/appeals/case/{appeal_id}/reason", data={"category": "necessity"}).status_code == 404  # another browser


def test_a_clear_reason_isnt_questioned(web):
    page = browser()
    appeal_id = upload(page)  # CO-50: medically necessary, read with confidence
    assert "Which one fits best?" not in page.get(f"/appeals/case/{appeal_id}").text


def test_i_sent_it_and_their_answer_keep_the_date_given(web):
    page = browser()
    appeal_id = upload(page)
    buy(page, web["stripe"], appeal_id, "letter")
    shown = page.get(f"/appeals/case/{appeal_id}").text
    assert 'type="date"' in shown and f'max="{device_appeals._today().isoformat()}"' in shown
    future = (device_appeals._today() + timedelta(days=5)).isoformat()
    assert page.post(f"/appeals/case/{appeal_id}/event", data={"kind": "sent", "channel": "fax", "on": future}).status_code == 400
    sent = (device_appeals._today() - timedelta(days=3)).isoformat()
    page.post(f"/appeals/case/{appeal_id}/event", data={"kind": "sent", "channel": "fax", "on": sent})
    assert str(case(appeal_id)["sent_on"])[:10] == sent
    answered = (device_appeals._today() - timedelta(days=1)).isoformat()
    page.post(f"/appeals/case/{appeal_id}/event", data={"kind": "decision", "decision": "paid", "on": answered})
    row = case(appeal_id)
    assert row["decision"] == "paid" and str(row["decision_on"])[:10] == answered


def test_the_prior_auth_guide_doesnt_credit_the_no_surprises_act_with_deadlines():
    from guides import get_guide
    body = get_guide("insurance-prior-authorization-denied")["body"]
    assert "doesn't set prior authorization deadlines" in body and "CMS-0057-F" in body
    assert "Under the No Surprises Act, standard" not in body and "No Surprises Act rules" not in body
