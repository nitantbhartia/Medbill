from access_control import SESSION_COOKIE_NAME, grant_bill_access
from tests.test_mobile_routes import client, mobile_setup  # noqa: F401
from tests.test_review_fixes import line, save


def test_my_bills_opens_for_someone_with_a_bill():
    """It asked for a column that doesn't exist, so it failed for everyone who had scanned a bill."""
    bill_id = save([line("99285", 4500.0)], owed=1200.0)
    grant_bill_access("a" * 32, bill_id)
    client.cookies.set(SESSION_COOKIE_NAME, "a" * 32)
    try:
        response = client.get("/my-bills")
    finally:
        client.cookies.clear()
    assert response.status_code == 200 and f"/results/{bill_id}" in response.text
