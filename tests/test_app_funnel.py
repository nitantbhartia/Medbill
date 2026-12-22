"""Of the people who first opened the app, how many finished a scan, and how many of those paid."""

import json
from datetime import date

import pytest
from fastapi.testclient import TestClient

import app_funnel
import config
from db import get_db
from main import app

client = TestClient(app)
DAY = date(2031, 5, 1)  # far from anything other tests record


def saw(person, name, day="2031-05-02", **props):
    with get_db() as db:
        db.execute("INSERT INTO mobile_events (device_id, name, props_json, created_at) VALUES (?, ?, ?, ?)",
                   (f"funnel-{person}", name, json.dumps(props), f"{day} 10:00:00"))


@pytest.fixture(autouse=True)
def clean():
    yield
    with get_db() as db:
        db.execute("DELETE FROM mobile_events WHERE device_id LIKE 'funnel-%'")


def people(found):
    return {step["key"]: step["people"] for step in found["steps"]}


def test_each_person_counts_once_at_the_furthest_step_they_reached():
    saw("a", "onboarding_step_viewed", step="O1")
    saw("b", "onboarding_step_viewed", step="O1"); saw("b", "onboarding_step_viewed", step="O14")
    saw("c", "onboarding_step_viewed", step="O1"); saw("c", "scan_started"); saw("c", "scan_started"); saw("c", "scan_succeeded")
    saw("d", "scan_started"); saw("d", "waiting_scan_read"); saw("d", "paywall_viewed"); saw("d", "purchase_completed")
    found = app_funnel.since(DAY)
    assert people(found) == {"opened": 4, "ready": 3, "source": 2, "sent": 2, "scanned": 2, "priced": 1, "paid": 1}
    assert (found["scan_rate"], found["paid_rate"]) == (50, 50)


def test_someone_who_first_opened_it_earlier_is_not_new():
    saw("old", "onboarding_step_viewed", day="2031-04-20", step="O1"); saw("old", "scan_succeeded")
    assert app_funnel.since(DAY)["opened"] == 0
    assert app_funnel.since(DAY)["scan_rate"] is None


def test_reasons_count_only_the_people_who_were_lost_there():
    saw("a", "scan_source_opened", source="camera"); saw("a", "scan_source_left", reason="camera_denied")
    saw("b", "scan_source_opened", source="camera"); saw("b", "scan_source_left", reason="camera_closed"); saw("b", "scan_started"); saw("b", "scan_failed", error="offline")
    saw("c", "scan_succeeded"); saw("c", "paywall_viewed"); saw("c", "purchase_stopped", reason="cancelled")
    found = app_funnel.since(DAY)
    assert found["stops"] == [{"reason": "Camera access is off", "people": 1}]
    assert found["failures"] == [{"reason": "offline", "people": 1}]
    assert found["purchase_stops"] == [{"reason": "Closed Apple's payment sheet", "people": 1}]


def test_damaged_details_are_ignored():
    saw("a", "onboarding_step_viewed", step="O1")
    with get_db() as db:
        db.execute("UPDATE mobile_events SET props_json = 'not json' WHERE device_id = 'funnel-a'")
    assert app_funnel.since(DAY)["opened"] == 1


def test_the_events_it_reads_are_accepted_from_the_app():
    assert set(app_funnel.REACHED) | {"scan_source_left", "scan_failed", "purchase_stopped", "purchase_started"} <= config.MOBILE_EVENT_NAMES


def test_the_page_is_for_the_owner_only_and_shows_both_numbers(monkeypatch):
    saw("a", "scan_succeeded"); saw("a", "purchase_completed"); saw("b", "onboarding_step_viewed", step="O1"); saw("b", "scan_source_left", reason="camera_denied")
    monkeypatch.setattr(config, "ADMIN_API_TOKEN", "ops-secret")
    assert client.get("/ops/sales?start=2031-05-01").status_code == 403
    page = client.get("/ops/sales?start=2031-05-01", headers={"x-admin-token": "ops-secret"}).text
    assert "50% finished a scan" in page and "100% of those paid (1)" in page and "Camera access is off (1)" in page
    assert "Nobody has opened the app" in client.get("/ops/sales?start=2039-01-01", headers={"x-admin-token": "ops-secret"}).text
