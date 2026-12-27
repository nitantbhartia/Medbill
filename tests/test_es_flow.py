"""The bill check in Spanish: same pages, same rules, same price, Spanish words."""

import re
from html.parser import HTMLParser
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

import config
import es_messages
import payment
import report
from analyzer import analyze_bill, save_bill_and_findings
from charge_summary import REASON_LABELS
from es_flow_text import TEXT
from main import app
from tests.conftest import SAMPLE_BILL

client = TestClient(app, follow_redirects=False)
PASTED = ("Date Description Code Qty Amount\n11/03/2026 ER VISIT LEVEL 5 99285 1 $4,500.00\n11/03/2026 CT ABD/PELVIS 74177 1 $4,699.00\n"
          "11/03/2026 CT ABD/PELVIS 74177 1 $4,699.00\nTotal charges $13,898.00\nAmount you owe $6,120.55")
SAME_IN_BOTH = {"BillKarma", "Hospital", "English", "EOB", "Total:", "CPT", "$", "/", "·", "+", "*", "×", "CMS.gov", "support@billkarma.app", "SOURCES"}


@pytest.fixture(autouse=True)
def spanish(monkeypatch):
    monkeypatch.setattr(config, "ES_PAGES_ENABLED", True)
    monkeypatch.setattr(config, "SLIM_LAUNCH", True)


@pytest.fixture
def bill():
    return save_bill_and_findings(None, SAMPLE_BILL, analyze_bill(SAMPLE_BILL, "33021"), "33021")


@pytest.fixture
def paid_bill(bill):
    report.record_pending(bill, f"cs_es_{bill}", "buyer@example.com")
    report.mark_paid(f"cs_es_{bill}")
    return bill


class _Words(HTMLParser):
    """Every piece of text a reader of this page sees or hears that isn't marked as another language."""

    VOID = {"input", "br", "meta", "link", "img", "hr", "path", "rect", "circle"}

    def __init__(self):
        super().__init__()
        self.stack, self.words = [], set()

    def _keep(self, text):
        text = " ".join((text or "").split())
        if re.search(r"[A-Za-z]{2}", text) and not any(self.stack):
            self.words.add(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        hidden = tag in ("script", "style") or "lang" in attrs
        if tag not in self.VOID:
            self.stack.append(hidden)
        if not hidden:
            for name in ("placeholder", "aria-label", "data-tip", "alt"):
                self._keep(attrs.get(name))

    def handle_startendtag(self, tag, attrs):
        pass

    def handle_endtag(self, tag):
        if tag not in self.VOID and self.stack:
            self.stack.pop()

    def handle_data(self, data):
        self._keep(data)


def words(html: str) -> set[str]:
    reader = _Words()
    reader.feed(html.split('<main class="flex-1" id="main">')[1].split("</main>")[0])
    return reader.words


def assert_no_english_left(english: str, spanish_html: str):
    from_the_bill = {str(item["description"]) for item in SAMPLE_BILL["line_items"]} | {SAMPLE_BILL["provider_name"]}
    left = {text for text in words(english) & words(spanish_html) if text not in SAME_IN_BOTH and text not in from_the_bill}
    left = {text for text in left if not re.fullmatch(r"[\W\d]*|you@example\.com|JPG.*|Jane Smith|.*99285.*|\d+% .*", text)}
    assert not left, f"English with no Spanish and no label: {left}"


def script_strings(html: str) -> set[str]:
    code = "".join(re.findall(r"<script>(.*?)</script>", html.split("</footer>")[1], re.S))
    return {text for text in re.findall(r"'([A-Z][a-z]+[^'<>]*)'", code) if text not in ("Content-Type", "Enter")}


@pytest.mark.parametrize("name", sorted(TEXT))
def test_every_english_phrase_is_still_in_its_template(name):
    source = Path("templates", name).read_text()
    missing = [english for english in TEXT[name] if english not in source]
    assert not missing, f"{name} changed: update es_flow_text.py for {missing}"


@pytest.mark.parametrize("en_path, es_path", [("/scan", "/es/escanear/"), ("/paste-bill", "/es/pegar-factura/")])
def test_public_pages_are_spanish_paired_and_linked(en_path, es_path):
    english, spanish_page = client.get(en_path).text, client.get(es_path).text
    assert '<html lang="es">' in spanish_page and '<html lang="en">' in english
    assert_no_english_left(english, spanish_page)
    assert not script_strings(english) & script_strings(spanish_page)
    base = config.APP_URL.rstrip("/")
    assert f'<link rel="canonical" href="{base}{es_path}"/>' in spanish_page and f'<link rel="canonical" href="{base}{en_path}"/>' in english
    pairs = [re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', page) for page in (english, spanish_page)]
    assert sorted(pairs[0]) == sorted(pairs[1]) and len(pairs[0]) == 3
    assert f'<a href="{es_path}" lang="es"' in english and f'<a href="{en_path}" lang="en"' in spanish_page
    assert f"<loc>{base}{es_path}</loc>" in client.get("/sitemap-es.xml").text


@pytest.mark.parametrize("page", ["confirm", "results"])
def test_private_pages_keep_the_step_and_stay_out_of_search(bill, page):
    english, spanish_page = client.get(f"/{page}/{bill}").text, client.get(f"/{page}/{bill}?lang=es").text
    assert '<html lang="es">' in spanish_page and 'content="noindex, nofollow"' in spanish_page and "hreflang=\"x-default\"" not in spanish_page
    assert f'<a href="/{page}/{bill}?lang=es" lang="es"' in english and f'<a href="/{page}/{bill}" lang="en"' in spanish_page
    assert_no_english_left(english, spanish_page)
    assert not script_strings(english) & script_strings(spanish_page)
    assert not re.search(rf'href="/(?:confirm|results)/{bill}"(?! lang="en")', spanish_page), "a link that drops the language"


def test_paid_report_is_spanish_with_an_english_letter(paid_bill):
    english, spanish_page = client.get(f"/results/{paid_bill}").text, client.get(f"/results/{paid_bill}?lang=es&unlocked=1").text
    assert_no_english_left(english, spanish_page)
    assert not script_strings(english) & script_strings(spanish_page)
    assert '<textarea id="letter-text" lang="en"' in spanish_page and '<pre id="phone-text" lang="en"' in spanish_page
    assert "Section 1557" in spanish_page and "limited-english-proficiency" in spanish_page
    assert "(En inglés)" not in spanish_page  # every finding on the sample bill has a Spanish sentence
    assert f'<a href="/results/{paid_bill}" lang="en"' in spanish_page
    letters = [client.post(f"/api/dispute-letter/{paid_bill}{query}", json={}).json()["data"]["letter"] for query in ("", "?lang=es")]
    assert letters[0] == letters[1] and "Dear " in letters[0]


def test_dispute_steps_are_spanish(paid_bill):
    assert client.post(f"/api/bills/{paid_bill}/sent?lang=es", json={"channel": "mail"}).status_code == 200
    page = client.get(f"/results/{paid_bill}?lang=es").text
    assert "Usted envió su carta por correo postal" in page and "Esperando una respuesta" in page and "(En inglés)" not in page
    assert_no_english_left(client.get(f"/results/{paid_bill}").text, page)


def test_checkout_is_the_same_apart_from_the_way_back(bill, monkeypatch):
    sent = []
    monkeypatch.setattr(payment, "_stripe_post", lambda path, params: sent.append((path, params)) or {"id": f"cs_{len(sent)}", "url": "https://stripe.test"})
    monkeypatch.setattr(payment, "get_session", lambda session_id: {})
    for query in ("", "?lang=es"):
        assert client.post(f"/report/checkout{query}", data={"bill_id": bill, "email": "a@example.com"}).headers["location"] == "https://stripe.test"
    english, spanish_checkout = sent[0][1], sent[1][1]
    assert {key for key in english if english[key] != spanish_checkout[key]} == {"success_url", "cancel_url"} and english.keys() == spanish_checkout.keys()
    assert spanish_checkout["success_url"].endswith("&lang=es") and spanish_checkout["cancel_url"].endswith("?lang=es#unlock")


def test_coming_back_from_checkout_stays_spanish(bill, monkeypatch):
    assert client.post("/report/checkout?lang=es", data={"bill_id": bill, "email": "nope"}).headers["location"] == f"/results/{bill}?lang=es&checkout_error=email#unlock"
    assert "Escriba un correo electrónico válido." in client.get(f"/results/{bill}?lang=es&checkout_error=email").text
    session_id = f"cs_back_{bill}"
    report.record_pending(bill, session_id, "a@example.com")
    monkeypatch.setattr(payment, "get_session", lambda _: {"payment_status": "unpaid"})
    waiting = client.get(f"/report/success?session_id={session_id}&lang=es").text
    assert "Confirmando su pago" in waiting and f"/results/{bill}?lang=es" in waiting
    report.mark_paid(session_id)
    assert client.get(f"/report/success?session_id={session_id}&lang=es").headers["location"] == f"/results/{bill}?lang=es&unlocked=1"
    assert client.get(f"/report/success?session_id={session_id}").headers["location"] == f"/results/{bill}?unlocked=1"


def test_errors_follow_the_page_language():
    bad = {"text": "x", "zip_code": "12"}
    assert client.post("/api/paste-bill", json=bad).json()["detail"] == "Enter the 5-digit ZIP code where you had the care."
    assert client.post("/api/paste-bill?lang=es", json=bad).json()["detail"].startswith("Escriba el código postal")
    nothing = client.post("/api/paste-bill?lang=es", json={"text": "hello", "zip_code": "33021"})
    assert nothing.status_code == 400 and nothing.json()["detail"].startswith("No encontramos cargos")
    page = client.get("/es/no-existe/", headers={"accept": "text/html"})
    assert page.status_code == 404 and '<html lang="es">' in page.text and "No encontramos esa página." in page.text


def test_pasted_bill_flow_in_spanish():
    bill_id = client.post("/api/paste-bill?lang=es", json={"text": PASTED, "zip_code": "33021"}).json()["data"]["next"].rsplit("/", 1)[1]
    assert "Revise lo que leímos" in client.get(f"/confirm/{bill_id}?lang=es").text
    page = client.get(f"/results/{bill_id}?lang=es").text
    assert "se cobró dos veces el 3 de noviembre de 2026" in page and "(En inglés)" not in page


def test_with_spanish_off_the_address_changes_nothing(bill, monkeypatch):
    monkeypatch.setattr(config, "ES_PAGES_ENABLED", False)
    assert client.get("/es/escanear/").status_code == client.get("/es/pegar-factura/").status_code == 404
    page = client.get(f"/results/{bill}?lang=es").text
    assert '<html lang="en">' in page and "bk-lang-switch" not in page and "bk-lang-switch" not in client.get("/scan").text


def test_every_reason_has_spanish():
    assert all(es_messages.say(label) for label in REASON_LABELS.values())


@pytest.mark.parametrize("english, expected", [
    ("You were charged $4,500.00 for 2 units of ER VISIT. Medicare pays $400.00 in total ($180.00 to the doctor and $220.00 to the hospital) for this in your area. That's 11.3× Medicare.",
     "Le cobraron $4,500.00 por “2 unidades de ER VISIT”. Medicare paga $400.00 en total ($180.00 al médico y $220.00 al hospital) por esto en su área. El cobro es 11.3 veces lo que paga Medicare."),
    ("You owe $90.00 for LAB, but the total charge of $1,200.00 is 9.0× what Medicare pays: $133.33. A high price can raise your share.",
     "La factura dice que usted debe $90.00 por “LAB”, pero el cargo total de $1,200.00 es 9.0 veces lo que paga Medicare: $133.33. Un precio alto puede aumentar la parte que le toca pagar a usted."),
    ("They said no. You still have options.", "Dijeron que no. Todavía tiene opciones."),
])
def test_numbers_survive_translation(english, expected):
    assert es_messages.say(english) == expected


def test_a_sentence_we_do_not_know_is_shown_in_english_and_labelled():
    import es_flow
    known = "They replied"
    assert es_messages.say("A brand new kind of finding.") is None and es_messages.say(f"{known} <b>today</b>") is None
    assert es_flow.es("A <b>new</b> finding.") == '(En inglés) <span lang="en">A &lt;b&gt;new&lt;/b&gt; finding.</span>'


@pytest.mark.parametrize("line, heading", [
    ("11/03/2026 OFFICE VISIT 99213 1 $95.00", "No encontramos nada raro en su factura"),
    ("11/03/2026 PHARMACY $950.00", "No pudimos revisar los precios de esta factura"),
])
def test_bills_with_nothing_to_sell_are_spanish_too(line, heading):
    bill_id = client.post("/api/paste-bill", json={"text": line, "zip_code": "33021"}).json()["data"]["next"].rsplit("/", 1)[1]
    client.post(f"/api/analyze/{bill_id}?lang=es", json={})
    assert heading in client.get(f"/results/{bill_id}?lang=es").text
    for page in ("confirm", "results"):
        english, spanish_page = (client.get(f"/{page}/{bill_id}{query}").text for query in ("", "?lang=es"))
        left = words(english) & words(spanish_page) - SAME_IN_BOTH - {"OFFICE VISIT", "PHARMACY"}
        assert not {text for text in left if re.search(r"[a-z]{3}", text)}


@pytest.mark.parametrize("over", [1, 2])
def test_the_cash_price_card_is_spanish_with_an_english_letter(paid_bill, monkeypatch, over):
    import ask_number
    import own_price
    monkeypatch.setattr(ask_number, "build", lambda bill_id: None)
    line = {"code": "99285", "description": "ER VISIT", "asked": 900.0, "cash_price": 300.0, "gap": 600.0}
    monkeypatch.setattr(own_price, "compare", lambda *a, **k: {
        "hospital": "Example Hospital", "lines": [line] * over, "over": over, "hidden": 0, "asked_total": 900.0 * over, "cash_total": 300.0 * over,
        "gap": 600.0 * over, "source_url": "https://example.org/prices.csv", "source_updated_on": "2026-04-01"})
    monkeypatch.setattr(own_price, "letter", lambda found: "Dear Billing Department,")
    page = client.get(f"/results/{paid_bill}?lang=es").text
    card = page[page.index('id="cash-price"'):]
    card = card[:card.index("Abrir la lista de precios del hospital")]
    reader = _Words()
    reader.feed("<div " + card)
    english = {w for w in reader.words if re.search(r"\b(the|you|your|hospital's|cash|price|letter|charge)\b", w, re.I)}
    assert not english, english
    assert "Este hospital publica precios más bajos al contado" in card and "Dear Billing Department," in card


@pytest.mark.parametrize("local", [True, False])
@pytest.mark.parametrize("hospital", [220.0, 0.0])
def test_local_and_national_rates_read_in_spanish(local, hospital):
    from validators import pricing
    paid = pricing._medicare_pays(180.0, hospital, local, "94110")
    said = es_messages.say(f"You were charged $4,500.00 for ER VISIT. Medicare pays {paid}. That's 11.3\u00d7 Medicare.")
    assert said and "Medicare paga" in said and not re.search(r"\b(the|for this|national|doctor)\b", said), said
