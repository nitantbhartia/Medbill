import json
from pathlib import Path

import pytest

import appeal_reader
import config
import denial_benchmark

LETTERS = [json.loads(line) for line in (Path(config.DENIAL_BENCHMARK_DIR) / "expected.jsonl").read_text().splitlines()]


def as_read(letter: dict, **changes) -> dict:
    return appeal_reader.clean({"claim_number": letter["claim_number"], "letter_date": letter["letter_date"], "plan_type_hint": letter["plan_type"],
                                "printed_appeal_deadline": letter["printed_deadline"], "denial_reason_text": letter["reason_says"], **changes})


@pytest.fixture
def reads(monkeypatch):
    """The reader answers with whatever each letter is given here."""
    by_page = {(Path(config.DENIAL_BENCHMARK_DIR) / letter["file"]).read_bytes(): letter for letter in LETTERS}
    codes = {"necessity": "CO-50", "prior_auth": "CO-197", "not_covered": "CO-96", "out_of_network": "CO-242"}
    changes = {}
    monkeypatch.setattr(config, "GEMINI_API_KEY", "test")
    monkeypatch.setattr(appeal_reader, "read", lambda pages: as_read(
        letter := by_page[pages[0][0]], denial_codes=[codes[letter["category"]]], **changes.get(letter["file"], {})))
    return changes


def test_letters_read_correctly_pass(reads):
    assert len(LETTERS) == 5 and denial_benchmark.gate() == []


@pytest.mark.parametrize("change,says", [
    ({"claim_number": "BH26-0412870"}, "claim_number"), ({"printed_appeal_deadline": "2026-08-21"}, "printed_deadline"),
    ({"plan_type_hint": "medicaid"}, "plan_type"), ({"denial_reason_text": "It was denied."}, "lost the insurer's reason")])
def test_one_wrong_answer_fails_the_gate(reads, change, says):
    reads["employer_medical_necessity.png"] = change
    failures = denial_benchmark.gate()
    assert len(failures) == 1 and says in failures[0]


def test_an_unreadable_letter_fails_the_gate(monkeypatch):
    monkeypatch.setattr(config, "GEMINI_API_KEY", "test")
    monkeypatch.setattr(appeal_reader, "read", lambda pages: 1 / 0)
    assert len(denial_benchmark.gate()) == 5


def test_without_a_key_it_says_it_was_skipped(monkeypatch, capsys):
    monkeypatch.setattr(config, "GEMINI_API_KEY", "")
    assert denial_benchmark.gate() == [] and "skipped" in capsys.readouterr().out
