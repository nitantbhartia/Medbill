"""One visitor can't tie up the shared scan slots or send a stream of emails."""

import os
import sys
from unittest.mock import MagicMock

sys.modules.setdefault("google", MagicMock())
sys.modules.setdefault("google.genai", MagicMock())
sys.modules.setdefault("google.genai.types", MagicMock())
os.environ["DB_PATH"] = ":memory:"

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

import access_control  # noqa: E402
import api as api_module  # noqa: E402
import line_confirmation  # noqa: E402
import web_appeal_routes  # noqa: E402
from db import get_db  # noqa: E402
from main import app  # noqa: E402


@pytest.fixture(autouse=True)
def _clear():
    api_module._reanalyze_rate_buckets.clear()
    web_appeal_routes._email_saves.clear()
    yield
    api_module._reanalyze_rate_buckets.clear()
    web_appeal_routes._email_saves.clear()


def _bill_client():
    with get_db() as db:
        bill = db.execute("INSERT INTO bills (provider_name, zip_code, total_charged, status) VALUES ('P','33021',1,'scanned')").lastrowid
    client = TestClient(app)
    session = "h" * 31 + str(bill % 10)
    client.cookies.set(access_control.SESSION_COOKIE_NAME, session)
    access_control.grant_bill_access(session, bill)
    return client, bill


def test_a_recheck_with_more_lines_than_any_bill_is_refused():
    client, bill = _bill_client()
    items = [{"cpt_code": "99285", "description": "ER visit", "billed_amount": 50.0}] * (line_confirmation.MAX_WEB_LINES + 1)
    assert client.post(f"/api/analyze/{bill}", json={"line_items": items}).status_code == 400


def test_confirm_items_refuses_more_lines_than_any_bill():
    client, bill = _bill_client()
    import json
    items = json.dumps([{"cpt_code": "99285"}] * (line_confirmation.MAX_WEB_LINES + 1))
    assert client.post("/api/confirm-items", data={"bill_id": bill, "confirmed_items": items}).status_code == 400


def test_rechecks_of_one_bill_are_rate_limited(monkeypatch):
    client, bill = _bill_client()
    calls = []
    monkeypatch.setattr(line_confirmation, "apply_web_edits", lambda *a: calls.append(a))
    codes = [client.post(f"/api/analyze/{bill}", json={"line_items": [{"cpt_code": "99285"}]}).status_code for _ in range(25)]
    assert codes[:20] == [200] * 20 and set(codes[20:]) == {429}
    assert len(calls) == 20


def test_saving_an_appeal_email_is_capped_per_day():
    for _ in range(web_appeal_routes.EMAIL_SAVES_PER_DAY):
        assert web_appeal_routes._email_save_allowed(7)
    assert not web_appeal_routes._email_save_allowed(7)
    assert web_appeal_routes._email_save_allowed(8)


def test_advisor_escapes_the_reply_before_formatting():
    page = open(os.path.join(os.path.dirname(__file__), "..", "templates", "advisor.html")).read()
    assert "var html = esc(text)" in page
