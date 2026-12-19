"""Where flagged charges sit on the person's own pages, so the app can highlight their photo."""

import copy

import analyzer
import scan_pipeline
from tests.conftest import SAMPLE_BILL
from tests.test_mobile_routes import client, mobile_setup, new_device, scan  # noqa: F401


def bill_with_boxes():
    bill = copy.deepcopy(SAMPLE_BILL)
    for number, item in enumerate(bill["line_items"]):
        item["page"] = 1
        item["box"] = [100 + number * 40, 50, 130 + number * 40, 950]
    return bill


def test_flagged_lines_come_back_with_where_they_are_on_the_page(monkeypatch):
    monkeypatch.setattr(scan_pipeline.scanner, "process_bill_with_verification", lambda *a: bill_with_boxes())
    _, headers = new_device()
    view = scan(headers)
    assert view["locked"] and view["teaser"]["charge_count"] > 0
    assert view["marks"], "a flagged line with a box should be marked"
    for mark in view["marks"]:
        assert mark["page"] == 1 and len(mark["box"]) == 4
        assert set(mark) == {"page", "box"}  # positions only, nothing about why
    assert len(view["marks"]) == len({tuple(m["box"]) for m in view["marks"]})


def test_no_boxes_means_no_marks():
    _, headers = new_device()
    assert scan(headers)["marks"] == []


def test_bad_boxes_are_dropped():
    assert analyzer._line_box([10, 20, 30, 40]) == "[10, 20, 30, 40]"
    for bad in (None, [1, 2, 3], [30, 20, 10, 40], [0, 0, 0, 1200], ["a", 1, 2, 3], "box"):
        assert analyzer._line_box(bad) is None
    assert analyzer._page_number("2") == 2 and analyzer._page_number(0) is None and analyzer._page_number("x") is None
