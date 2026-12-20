"""A photo with no charges on it (a logo, a letter, a blank page) is refused, not reported as "nothing looks wrong"."""

import pytest

import scan_pipeline
from db import get_db


def bills_saved():
    with get_db() as db:
        return db.execute("SELECT COUNT(*) FROM bills").fetchone()[0]


def test_a_read_with_no_charges_is_refused_and_nothing_is_saved(monkeypatch):
    monkeypatch.setattr(scan_pipeline, "extract_pages", lambda *a, **k: {"provider_name": "AtlantiCare", "line_items": []})
    before = bills_saved()
    with pytest.raises(ValueError, match="doesn't show any charges"):
        scan_pipeline.run_scan([(b"png", "image/png")], "08401", None, None)
    assert bills_saved() == before


@pytest.mark.parametrize("extracted", [
    {"line_items": [{"description": "ER visit", "code": "99285", "charge": 2400}]},
    {"line_items": [], "total_patient_owes": 812.5},
    {"line_items": [], "total_charged": 5700},
])
def test_a_bill_with_charges_or_a_total_is_read(extracted):
    scan_pipeline.require_charges(extracted)


def test_the_app_shows_why(monkeypatch):
    from tests.test_mobile_routes import client, new_device
    monkeypatch.setattr(scan_pipeline, "extract_pages", lambda *a, **k: {"provider_name": "AtlantiCare", "line_items": []})
    _, headers = new_device()
    response = client.post("/api/m/scan", headers=headers, files={"pages": ("p.png", b"\x89PNG\r\n\x1a\n" + b"0" * 64, "image/png")},
                           data={"zip_code": "08401"})
    assert response.status_code == 400
    assert "doesn't show any charges" in response.json()["detail"]

