"""A chunked upload with no Content-Length is still stopped at the size limit."""

import config
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_a_chunked_body_past_the_limit_is_refused(monkeypatch):
    limit = config.SCAN_MAX_REQUEST_MB * 1024 * 1024

    def chunks():
        yield b'--x\r\nContent-Disposition: form-data; name="pages"; filename="a.jpg"\r\nContent-Type: image/jpeg\r\n\r\n'
        sent = 0
        while sent <= limit:
            yield b"x" * (1024 * 1024)
            sent += 1024 * 1024

    token = client.post("/api/m/device", json={"app_version": "1.0.0"}).json()["data"]["token"]
    response = client.post("/api/m/scan", content=chunks(),
                           headers={"content-type": "multipart/form-data; boundary=x", "Authorization": f"Bearer {token}"})
    assert response.status_code == 413


def test_ordinary_requests_still_work():
    assert client.get("/").status_code == 200
