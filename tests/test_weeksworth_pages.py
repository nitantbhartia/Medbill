"""The App Store listing for WeeksWorth links to these two pages, so they must stay up."""
from fastapi.testclient import TestClient

import main


def test_support_and_privacy_pages():
    client = TestClient(main.app)
    support, privacy = client.get("/weeksworth/"), client.get("/weeksworth/privacy/")
    assert support.status_code == privacy.status_code == 200
    assert "support@billkarma.app" in support.text and "Restore purchase" in support.text
    assert "no accounts, ads or tracking" in privacy.text
    assert client.get("/static/weeksworth/mark.png").status_code == 200
