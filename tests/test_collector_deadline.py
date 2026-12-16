"""The 30 days in 15 U.S.C. 1692g are the consumer's time to dispute, not a deadline for the collector."""
import html
import re
from pathlib import Path

from fastapi.testclient import TestClient

import main
from debt_fighter import LETTER_TYPES

ROOT = Path(main.__file__).parent
PAGES = [*ROOT.glob("*.py"), *ROOT.glob("templates/**/*.html")]
FALSE_CLAIMS = re.compile(
    r"(collector|agency|they) (has|have|is legally required|are legally required|must respond)[^.]{0,40}30 days[^.]{0,40}(respond|validat|verif)"
    r"|(collector|agency)[^.]{0,40}required[^.]{0,20}respond within 30 days"
    r"|(collector|agency|they) (don.t|doesn.t|fails? to) (respond|provide|validate)[^.]{0,40}30 days"
    r"|pauses collection for 30 days"
    r"|(cobrador|agencia de cobro)[^.]{0,30}tiene 30 d[ií]as para (responder|validar|verificar)",
    re.I,
)


def test_no_page_gives_the_collector_a_30_day_deadline():
    found = []
    for path in PAGES:
        text = html.unescape(re.sub(r"<[^>]+>", "", path.read_text()))
        found += [f"{path.name}: {m.group(0)}" for m in FALSE_CLAIMS.finditer(text)]
    assert found == []


def test_validation_letter_explains_the_real_rule():
    letter = LETTER_TYPES["debt_validation"]
    text = " ".join(letter["what_happens"] + [step["event"] for step in letter["timeline"]])
    assert "within 30 days of getting their notice" in text
    assert "no deadline" in text
    assert "does not cancel the debt" in text


def test_collection_notice_page_states_the_pause_rule():
    page = TestClient(main.app).get("/collection-notice").text
    assert "It has no deadline to answer." in page


def test_page_after_mailing_a_letter_states_the_pause_rule():
    assert (ROOT / "templates/collection_notice_send_success.html").exists()
    page = TestClient(main.app).get("/collection-notice/send-success")
    assert page.status_code == 200
    assert "The collector has no deadline to answer." in page.text
    assert "must stop collecting until it sends you verification" in page.text
