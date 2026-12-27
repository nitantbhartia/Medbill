"""The invented regional prices are gone: from new checks, saved reports, tools and the public calculator."""
import pytest

import seed_data
from analyzer import analyze_bill
from data_freshness import get_data_freshness
from db import get_db
from rule_sources import basis_for
from tests.sample_benchmarks import clear_sample_benchmarks, load_sample_benchmarks

ER = {"cpt_code": "99285", "description": "ER visit, level 5", "quantity": 1, "charged_amount": 9000.0}


@pytest.fixture
def not_yet_removed():
    with get_db() as db:
        db.execute("DELETE FROM data_refresh_log WHERE source = ?", (seed_data.SAMPLE_BENCHMARKS_REMOVED,))
    load_sample_benchmarks()
    yield
    clear_sample_benchmarks()


def add_bill(findings, total):
    with get_db() as db:
        bill_id = db.execute("INSERT INTO bills (provider_name, total_findings, total_potential_savings) VALUES ('Test', ?, ?)", (len(findings), total)).lastrowid
        for kind, severity, amount in findings:
            db.execute("INSERT INTO findings (bill_id, finding_type, severity, potential_savings, message, details) VALUES (?, ?, ?, ?, 'm', '{}')", (bill_id, kind, severity, amount))
    return bill_id


def saved(bill_id):
    with get_db() as db:
        bill = db.execute("SELECT total_findings, total_potential_savings FROM bills WHERE id = ?", (bill_id,)).fetchone()
        kinds = [r["finding_type"] for r in db.execute("SELECT finding_type FROM findings WHERE bill_id = ?", (bill_id,))]
    return bill["total_findings"], bill["total_potential_savings"], kinds


def test_an_empty_database_is_not_given_invented_prices():
    clear_sample_benchmarks()
    seed_data.seed_if_empty()
    with get_db() as db:
        assert db.execute("SELECT COUNT(*) AS n FROM procedure_benchmarks").fetchone()["n"] == 0


def test_a_new_check_never_quotes_a_number_of_bills():
    result = analyze_bill({"total_charged": 9000.0, "line_items": [dict(ER)]}, "92103")
    assert result["findings"] and all(f["type"] != "benchmark_outlier" and "bills)" not in f["message"] for f in result["findings"])


def test_saved_reports_lose_only_the_invented_finding(not_yet_removed):
    medium = add_bill([("price_markup", "high", 2000.0), ("benchmark_outlier", "medium", 1600.0)], 3600.0)
    low = add_bill([("duplicate_charge", "high", 500.0), ("benchmark_outlier", "low", 300.0)], 800.0)
    capped = add_bill([("benchmark_outlier", "medium", 900.0)], 100.0)
    untouched = add_bill([("price_markup", "high", 700.0)], 700.0)
    assert seed_data.remove_sample_benchmarks_once() is True
    assert saved(medium) == (1, 2000.0, ["price_markup"])
    assert saved(low) == (1, 500.0, ["duplicate_charge"])
    assert saved(capped) == (0, 0.0, [])
    assert saved(untouched) == (1, 700.0, ["price_markup"])


def test_it_runs_once_so_real_data_loaded_later_stays(not_yet_removed):
    assert seed_data.remove_sample_benchmarks_once() is True
    load_sample_benchmarks()
    assert seed_data.remove_sample_benchmarks_once() is False
    with get_db() as db:
        assert db.execute("SELECT COUNT(*) AS n FROM procedure_benchmarks").fetchone()["n"] > 0


def test_having_no_regional_prices_is_not_a_data_warning():
    clear_sample_benchmarks()
    assert get_data_freshness()["procedure_benchmarks"]["warning"] is None


def test_the_medicare_reason_says_which_part_is_counted():
    details = {"line_item": dict(ER, charged_amount=4500.0), "medicare_rate": 779.78, "markup_multiple": 5.8, "potential_savings": 2160.66}
    assert basis_for("RULE_MARKUP_VS_MEDICARE", details)["explanation"].endswith("which is 5.8× that. We count only the part above 3× Medicare: $2,160.66.")
    owed = dict(details, potential_savings=400.0, gross_potential_savings=2160.66)
    assert "We count" not in basis_for("RULE_MARKUP_VS_MEDICARE", owed)["explanation"]
