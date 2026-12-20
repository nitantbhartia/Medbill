"""The app's "Price it before you go": cash prices hospitals post, near the person's ZIP."""

import pytest
from fastapi.testclient import TestClient

import api
import mobile_price_routes
from main import app

client = TestClient(app)


def device():
    data = client.post("/api/m/device", json={"app_version": "2.0.0"}).json()["data"]
    return {"Authorization": f"Bearer {data['token']}"}


def provider(name, cash, gross, miles=5.0, phone="(619) 555-0100"):
    return {"facility_id": name.lower().replace(" ", "-"), "name": name, "city": "SAN DIEGO", "state": "CA",
            "facility_type_label": "Hospital", "distance_miles": miles, "gross_charge": gross, "cash_price": cash,
            "avg_negotiated_rate": None, "billing_grade": "C", "phone": phone}


@pytest.fixture(autouse=True)
def live_like_prices(monkeypatch):
    api._tools_rate_buckets.clear()
    seen = {}

    def shop(cpt_code, zip_code, radius_miles=50, limit=20, facility_type="all", sort_by="price"):
        seen.update(cpt=cpt_code, zip=zip_code, radius=radius_miles, limit=limit)
        if zip_code == "00000":
            return {"procedure": None, "providers": [], "savings_opportunity": None}
        return {
            "procedure": {"cpt_code": cpt_code, "name": "Mri joint upr extrem w/o dye", "medicare_rate": 205.4},
            "zip_center": {"zip": zip_code, "city": "San Diego", "state": "CA"},
            "providers": [
                provider("SCRIPPS MERCY HOSPITAL", 867.0, 3469.0, miles=0.4),
                provider("NO CASH HOSPITAL", None, 2900.0),
                provider("PARADISE VALLEY HOSPITAL", 305.0, 3622.0, miles=7.2),
                provider("CASH ABOVE LIST", 4832.0, 4000.0, phone=None),
            ],
        }

    monkeypatch.setattr(mobile_price_routes, "shop_for_procedure", shop)
    return seen


def test_catalog_lists_plain_names_by_category():
    response = client.get("/api/m/prices/procedures", headers=device())
    assert response.status_code == 200
    categories = response.json()["data"]["categories"]
    assert [c["title"] for c in categories] == ["Scans and imaging", "Lab tests", "Procedures and surgery", "Visits"]
    first = categories[0]["procedures"][0]
    assert first == {"code": "72148", "name": "MRI of the lower back", "detail": "Lumbar spine, without contrast"}
    codes = {p["code"] for c in categories for p in c["procedures"]}
    assert codes == set(mobile_price_routes.BY_CODE)
    assert not {"93000", "59400", "59510"} & codes, "no hospital price file posts these, so they are not offered"


def test_only_hospitals_with_a_posted_cash_price_cheapest_first(live_like_prices):
    response = client.get("/api/m/prices/73221", params={"zip": "92103"}, headers=device())
    assert response.status_code == 200
    data = response.json()["data"]
    assert live_like_prices == {"cpt": "73221", "zip": "92103", "radius": 50, "limit": 10_000}, "the spread covers every hospital in range"
    assert [h["name"] for h in data["hospitals"]] == ["PARADISE VALLEY HOSPITAL", "SCRIPPS MERCY HOSPITAL", "CASH ABOVE LIST"]
    assert (data["count"], data["lowest"], data["median"], data["highest"]) == (3, 305.0, 867.0, 4832.0)
    assert data["procedure"] == {"code": "73221", "name": "MRI of the shoulder, elbow or wrist",
                                 "detail": "An arm joint, without contrast", "medicare_rate": 205.4}
    assert data["area"] == {"zip": "92103", "city": "San Diego", "state": "CA"}
    lowest = data["hospitals"][0]
    assert (lowest["cash_price"], lowest["list_price"], lowest["phone"], lowest["kind"]) == (305.0, 3622.0, "(619) 555-0100", "Hospital")
    assert data["hospitals"][2]["list_price"] is None, "a list price below the cash price isn't a saving"


def test_unknown_code_zip_and_device_are_refused():
    headers = device()
    assert client.get("/api/m/prices/99999", params={"zip": "92103"}, headers=headers).status_code == 404
    assert client.get("/api/m/prices/72148", params={"zip": "9210"}, headers=headers).status_code == 400
    assert client.get("/api/m/prices/72148", params={"zip": "00000"}, headers=headers).status_code == 400
    assert client.get("/api/m/prices/72148", params={"zip": "92103"}).status_code == 401


def test_price_checks_are_rate_limited_per_device(monkeypatch):
    monkeypatch.setattr(api.config, "TOOLS_RATE_LIMIT_REQUESTS", 2)
    headers = device()
    codes = [client.get("/api/m/prices/72148", params={"zip": "92103"}, headers=headers).status_code for _ in range(3)]
    assert codes == [200, 200, 429]
    assert client.get("/api/m/prices/72148", params={"zip": "92103"}, headers=device()).status_code == 200
