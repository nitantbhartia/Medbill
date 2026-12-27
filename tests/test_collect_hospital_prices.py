import csv
import gzip
import io
import json
import urllib.error
from email.message import Message

import pytest

from scripts import collect_hospital_prices as collect

LIMIT = {c: {"low": 10, "high": 90000, "typical": 1000, "paid_low": 1, "ranged": c == "85025"} for c in ("85025", "99284", "70551", "80053", "71046", "99285")}
TOP = [["hospital_name", "last_updated_on", "version", "location_name", "hospital_address", "type_2_npi"],
       ["Example Health", "7/1/2026", "3.0.0", "Example General Hospital|Example Clinic", "100 North Main Street, Springfield, IL 62701|9 Oak Ave, Springfield, IL 62701", "1234567893"]]
TALL = ["description", "code | 1", "code|1|type", "code|[ii]", "code|[ii]|type", "modifiers", "setting", "billing_class", "standard_charge | gross",
        "standard_charge|discounted_cash", "payer_name", "plan_name", "standard_charge|negotiated_dollar", "standard_charge|min", "standard_charge|max"]


def read(path, rows=None, text=None):
    out = io.StringIO(newline="")
    csv.writer(out).writerows(rows or [])
    path.write_text(text or out.getvalue(), encoding="utf-8-sig")
    reader = collect.read_file(str(path))
    return next(reader), collect.prices(reader, LIMIT)


def test_tall_csv_keeps_outpatient_hospital_charges_only(tmp_path):
    def row(code, gross, cash="", modifier="", setting="outpatient", kind="facility", text="CBC", payer="Aetna", low="15", high="45"):
        return [text, "123", "CDM", code, "CPT", modifier, setting, kind, gross, cash, payer, "PPO", "20" if payer else "", low, high]
    facts, found = read(tmp_path / "a.csv", TOP + [
        TALL, row("85025", "$40.00", "20"), row("85025", "60", "20"), row("85025", "900", setting="inpatient"), row("85025", "900", kind="professional"),
        row("85025", "900", modifier="26"), row("85025", "900", text="CBC PROF FEE"),
        row("80053", "300", payer="", low="", high=""), row("80053", "", low="20", high="250"),
        row("99284", "1,000"), row("99284", "1500"), row("99285", "2000"), row("99285", "900", modifier="25"), row("71046", "2"), row("70551", "1000", "2000", payer="CDM Default")])
    assert facts["updated"] == "2026-07-01" and facts["locations"][0] == "Example General Hospital"
    assert (found["85025"]["gross"], found["85025"]["gross_high"], found["85025"]["cash"]) == (40, 60, 20)
    assert (found["85025"]["insurer_low"], found["85025"]["insurer_high"]) == (15, 45)
    assert "99284" not in found and "99285" not in found  # two different ER prices
    assert (found["80053"]["insurer_low"], found["80053"]["insurer_high"]) == (20, 250)  # rates on a row of their own
    assert "71046" not in found  # below anything a hospital lists
    assert found["70551"]["cash"] is None and found["70551"]["insurer_low"] is None  # cash above list; the only payer is a stand-in


def test_wide_csv_and_json_give_the_same_prices(tmp_path):
    _, wide = read(tmp_path / "w.csv", TOP + [
        ["description", "code|1", "code|1|type", "setting", "standard_charge|gross", "standard_charge|discounted_cash",
         "standard_charge|Aetna|PPO|negotiated_dollar", "standard_charge|Cigna|HMO|negotiated_dollar"],
        ["MRI", "70551", "CPT", "both", "3000", "1500", "800", "1200"]])
    pytest.importorskip("ijson")
    charge = {"setting": "both", "gross_charge": 3000, "discounted_cash": 1500, "payers_information": [
        {"payer_name": "Aetna", "plan_name": "PPO", "standard_charge_dollar": 800}, {"payer_name": "Cigna", "plan_name": "HMO", "standard_charge_dollar": 1200}]}
    facts, from_json = read(tmp_path / "j.json", text=json.dumps({
        "hospital_name": "Example Health", "last_updated_on": "2026-07-01", "location_name": ["Example General Hospital"], "hospital_address": ["100 N Main St"],
        "standard_charge_information": [{"description": "MRI", "code_information": [{"code": "70551", "type": "CPT"}], "standard_charges": [charge]}]}))
    assert facts["updated"] == "2026-07-01"
    assert wide == from_json and (wide["70551"]["insurer_low"], wide["70551"]["insurer_high"]) == (800, 1200)


def test_a_file_counts_only_for_the_hospital_at_its_address(tmp_path):
    facts, _ = read(tmp_path / "a.csv", TOP + [TALL])
    ours = {"hospital": "x", "name": "Example General Hospital", "address": "100 N. Main St", "city": "Springfield", "state": "IL", "zip": "62701", "npi": ""}
    assert collect.belongs(ours, facts)
    assert not collect.belongs({**ours, "address": "200 N. Main St"}, facts)
    assert not collect.belongs({**ours, "name": "Riverside Hospital"}, facts)
    assert not collect.belongs({**ours, "name": "Example Children's Hospital"}, facts)
    assert not collect.belongs({**ours, "zip": "10001", "city": "New York"}, facts)
    assert not collect.belongs({**ours, "address": "9 Oak Ave", "name": "Riverside Hospital"}, facts)


def test_a_file_in_the_wrong_units_is_held_back():
    codes = [str(n) for n in range(30)]
    limit = {c: {"typical": 100} for c in codes}
    assert collect.why_not({c: {"gross": 100 + n} for n, c in enumerate(codes)}, limit) == ""
    assert "times the typical" in collect.why_not({c: {"gross": 1 + n / 100} for n, c in enumerate(codes)}, limit)
    assert "too few different" in collect.why_not({c: {"gross": 100} for c in codes}, limit)
    assert "only 5" in collect.why_not({c: {"gross": 100} for c in codes[:5]}, limit)


def test_publishing_replaces_only_that_hospital(tmp_path):
    def write(name, rows):
        with gzip.open(tmp_path / name, "wt", newline="") as f:
            out = csv.DictWriter(f, list(rows[0]))
            out.writeheader()
            out.writerows(rows)
    source = {"source_url": "https://example.org/old.csv", "updated_on": "2025-01-02"}
    price = {"cpt_code": "85025", "gross": "5", "gross_high": "", "cash": "", "insurer_low": "", "insurer_high": ""}
    write("price_lists.csv.gz", [{"hospital": h, **price} for h in ("a", "b")])
    write("price_list_files.csv.gz", [{"hospital": h, **source} for h in ("a", "b")])
    write("hospital_prices.csv.gz", [{"hospital": "b", "cpt_code": "85025", "description": "", "gross_charge": "5.0", "cash_price": "",
                                      "min_negotiated_rate": "", "max_negotiated_rate": "", **source}])
    new = {"gross": 40.0, "gross_high": None, "cash": 20.5, "insurer_low": None, "insurer_high": None, "text": "CBC"}
    collect.publish({"a": {"url": "https://example.org/new.csv", "updated": "2026-07-01", "prices": {"85025": new}}}, str(tmp_path))
    lists = collect.read_published("price_lists.csv.gz", str(tmp_path))
    assert [(r["hospital"], r["gross"], r["cash"]) for r in lists] == [("a", "40", "20.5"), ("b", "5", "")]
    assert [r["updated_on"] for r in collect.read_published("price_list_files.csv.gz", str(tmp_path))] == ["2026-07-01", "2025-01-02"]
    assert [r["hospital"] for r in collect.read_published("hospital_prices.csv.gz", str(tmp_path))] == ["b"]  # one procedure isn't enough for a grade
    collect.publish({"b": {"url": "https://example.org/new.csv", "updated": "2026-07-01", "prices": {"85025": new}}}, str(tmp_path))
    assert [r["gross_charge"] for r in collect.read_published("hospital_prices.csv.gz", str(tmp_path))] == ["40"]  # but one that counted stays


def test_a_site_that_refuses_is_never_asked_again(monkeypatch):
    asked, waits = [], []

    def urlopen(request, timeout):
        asked.append(request.full_url)
        raise urllib.error.HTTPError(request.full_url, 403 if "closed" in request.full_url else 404, "no", Message(), None)
    monkeypatch.setattr(collect.urllib.request, "urlopen", urlopen)
    monkeypatch.setattr(collect.time, "sleep", waits.append)
    monkeypatch.setattr(collect, "refused", {})
    monkeypatch.setattr(collect, "_last", {})
    assert collect.listed_files("closed.example") == []
    with pytest.raises(collect.Refused):
        collect.first_facts("https://closed.example/prices.csv")
    assert len(asked) == 1 and collect.refused["closed.example"]["reason"] == "403"
    assert collect.listed_files("open.example") == [] and len(asked) == 3  # with www. and without
    assert waits[-1] > 2.9  # the second request to one site waits


def test_bump_changes_every_version(tmp_path):
    (tmp_path / "price_list.py").write_text('SOURCE = "a"\nREAD_THROUGH = "2026-01-01"  # note\n')
    (tmp_path / "published_data.py").write_text('PRICES_SOURCE = "a"  # old note\n')
    (tmp_path / "config.py").write_text('HOSPITAL_DATA_UPDATED = "2026-01-01"\n')
    collect.bump(str(tmp_path))
    text = "".join((tmp_path / n).read_text() for n in ("price_list.py", "published_data.py", "config.py"))
    assert '"a"' not in text and "2026-01-01" not in text and text.count("# note") == 1


def test_a_file_dated_in_the_future_waits():
    assert "hasn't come yet" in collect.wrong_date("2027-01-01", "2026-04-01", "2026-12-27")
    assert collect.wrong_date("2026-12-27", "2026-04-01", "2026-12-27") == ""
    assert collect.wrong_date("2026-04-01", "2026-04-01", "2026-12-27") == "no newer than what we have"


def test_a_cash_price_that_cannot_be_the_whole_price_is_left_out():
    from procedure_names import GROUP_OF, NAMES
    row = lambda hospital, code, gross, cash: {"hospital": hospital, "cpt_code": code, "gross": str(gross), "cash": str(cash)}
    first_of_group = list({group: code for code, group in GROUP_OF.items()}.values())
    mixed = first_of_group + [c for c in NAMES if c not in first_of_group][:10]
    lists = [row(f"h{i}", "74177", 6000, 2500 + i) for i in range(60)]
    lists += [row("part-price", "74177", 6000, 64.76), row("low-but-real", "74177", 6000, 342.69)]
    lists += [row("flat", code, 50 + 100 * i, 24.67) for i, code in enumerate(mixed)]
    graded = [{"hospital": "part-price", "cpt_code": "74177", "cash_price": "64.76"}]
    assert collect.drop_doubtful_cash(lists, graded) == len(mixed) + 2
    kept = {r["hospital"] for r in lists if r["cash"]}
    assert "low-but-real" in kept and not kept & {"part-price", "flat"} and graded[0]["cash_price"] == ""
