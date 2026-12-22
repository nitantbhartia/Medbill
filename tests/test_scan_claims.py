"""A scan sent twice is one bill: read once, counted once, however the two requests overlap (scan_claims.py)."""

import threading
import time
import uuid

import pytest

import api
import config
import scan_claims
import scan_pipeline
from db import get_db
from tests.conftest import SAMPLE_BILL
from tests.test_mobile_routes import PAGE, client, new_device


@pytest.fixture(autouse=True)
def reads(monkeypatch):
    """Every read of a bill, so a test can say how many there were."""
    monkeypatch.setattr(config, "SLIM_LAUNCH", True)
    monkeypatch.setattr(config, "SCAN_JOIN_POLL_SECONDS", 0.01)
    done = []
    monkeypatch.setattr(scan_pipeline.scanner, "process_bill_with_verification", lambda *a, **k: done.append(1) or dict(SAMPLE_BILL))
    api._rate_buckets.clear()
    scan_claims._reading.clear()
    return done


def send(headers, scan_id=None):
    data = {"zip_code": "33021", **({"scan_id": scan_id} if scan_id else {})}
    return client.post("/api/m/scan", files=[PAGE], data=data, headers=headers)


def count(table, where="1=1", *args):
    with get_db() as db:
        return db.execute(f"SELECT COUNT(*) FROM {table} WHERE {where}", args).fetchone()[0]


def test_the_same_scan_sent_again_returns_the_same_bill_and_counts_once(reads):
    device_id, headers = new_device()
    scan_id = str(uuid.uuid4())
    first, second = send(headers, scan_id).json()["data"], send(headers, scan_id.upper()).json()["data"]
    assert first["bill_id"] == second["bill_id"] and second["teaser"] == first["teaser"]
    assert len(reads) == 1 and count("bills") == 1
    assert count("scan_attempts", "key = ?", f"device:{device_id}") == 1
    assert count("scan_attempts", "key = 'total'") == 1


def test_a_repeat_is_answered_after_the_daily_limit_is_used_up(monkeypatch):
    _, headers = new_device()
    scan_id = str(uuid.uuid4())
    bill_id = send(headers, scan_id).json()["data"]["bill_id"]
    monkeypatch.setattr(config, "SCAN_DAILY_LIMIT_PER_DEVICE", 1)
    assert send(headers, str(uuid.uuid4())).status_code == 429
    assert send(headers, scan_id).json()["data"]["bill_id"] == bill_id


def test_an_older_app_without_an_id_works_as_before(reads):
    _, headers = new_device()
    assert send(headers).json()["data"]["bill_id"] != send(headers).json()["data"]["bill_id"]
    assert len(reads) == 2 and count("mobile_scans") == 0


def test_ids_are_per_device(reads):
    (_, mine), (_, theirs) = new_device(), new_device()
    scan_id = str(uuid.uuid4())
    assert send(mine, scan_id).json()["data"]["bill_id"] != send(theirs, scan_id).json()["data"]["bill_id"]
    assert len(reads) == 2


def test_a_malformed_id_is_refused_before_anything_is_read(reads):
    _, headers = new_device()
    assert send(headers, "../../etc").status_code == 400
    assert not reads


def test_two_requests_at_once_read_the_bill_once(reads, monkeypatch, tmp_path):
    """Real threads and a real database file: the second request arrives while the first is still reading."""
    import db as database
    monkeypatch.setattr(config, "DB_PATH", str(tmp_path / "scans.db"))
    database.init_db()
    entered = threading.Event()

    def slow(*args, **kwargs):
        reads.append(1)
        entered.set()
        time.sleep(0.5)
        return dict(SAMPLE_BILL)

    monkeypatch.setattr(scan_pipeline.scanner, "process_bill_with_verification", slow)
    _, headers = new_device()
    scan_id, answers = str(uuid.uuid4()), []
    with client:  # one event loop for both, as on the server
        threads = [threading.Thread(target=lambda: answers.append(send(headers, scan_id))) for _ in range(3)]
        threads[0].start()
        assert entered.wait(10)
        for thread in threads[1:]:
            thread.start()
        for thread in threads:
            thread.join(20)
    assert [a.status_code for a in answers] == [200] * 3, [a.text for a in answers]
    assert len({a.json()["data"]["bill_id"] for a in answers}) == 1
    assert len(reads) == 1 and count("bills") == 1


def test_only_one_request_can_take_an_id():
    assert scan_claims._take("device", "a" * 32) is True
    assert scan_claims._take("device", "a" * 32) is False


def test_a_failure_on_our_side_lets_the_same_scan_be_tried_again(reads, monkeypatch):
    _, headers = new_device()
    scan_id = str(uuid.uuid4())
    analyze = scan_pipeline.analyzer.analyze_bill
    monkeypatch.setattr(scan_pipeline.analyzer, "analyze_bill", lambda *a: 1 / 0)
    assert send(headers, scan_id).status_code == 500
    monkeypatch.setattr(scan_pipeline.analyzer, "analyze_bill", analyze)
    assert send(headers, scan_id).status_code == 200
    assert count("bills") == 1


def test_photos_that_cant_be_read_are_not_read_again(monkeypatch):
    _, headers = new_device()
    scan_id, tries = str(uuid.uuid4()), []
    monkeypatch.setattr(scan_pipeline, "extract_pages", lambda *a, **k: tries.append(1) or {"provider_name": "A letter", "line_items": []})
    first, second = send(headers, scan_id), send(headers, scan_id)
    for response in (first, second):
        assert response.status_code == 400
        assert response.headers["x-error-code"] == "no_charges"
        assert "doesn't show any charges" in response.json()["detail"]
    assert len(tries) == 1


def test_an_unreadable_photo_says_so_in_its_code(monkeypatch):
    def blurry(*args, **kwargs):
        raise ValueError("internal words")
    monkeypatch.setattr(scan_pipeline, "extract_pages", blurry)
    _, headers = new_device()
    response = send(headers, str(uuid.uuid4()))
    assert response.headers["x-error-code"] == "unreadable" and "internal" not in response.text


def test_a_deleted_bill_is_not_scanned_back_into_the_list(reads):
    _, headers = new_device()
    scan_id = str(uuid.uuid4())
    bill_id = send(headers, scan_id).json()["data"]["bill_id"]
    assert client.delete(f"/api/m/bills/{bill_id}", headers=headers).status_code == 200
    assert send(headers, scan_id).status_code == 410
    assert len(reads) == 1


def test_a_read_cut_off_by_a_restart_is_taken_over(reads):
    device_id, headers = new_device()
    scan_id = str(uuid.uuid4())
    with get_db() as db:
        db.execute("INSERT INTO mobile_scans (device_id, scan_id, process, started_at) VALUES (?, ?, 'stopped', datetime('now', '-20 minutes'))",
                   (device_id, scan_id))
    assert send(headers, scan_id).status_code == 200
    assert len(reads) == 1


def test_another_servers_running_read_is_waited_for_not_repeated(reads, monkeypatch):
    monkeypatch.setattr(config, "SCAN_JOIN_SECONDS", 0.05)
    device_id, headers = new_device()
    scan_id = str(uuid.uuid4())
    with get_db() as db:
        db.execute("INSERT INTO mobile_scans (device_id, scan_id, process) VALUES (?, ?, 'other')", (device_id, scan_id))
    assert send(headers, scan_id).status_code == 503  # the app keeps the bill and asks again
    assert not reads


def test_scan_ids_go_with_the_device():
    device_id, headers = new_device()
    send(headers, str(uuid.uuid4()))
    assert client.delete("/api/m/device", headers=headers).status_code == 200
    assert count("mobile_scans", "device_id = ?", device_id) == 0
