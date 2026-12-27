import json
import re
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient

import price_game
from db import get_db
from main import app
from procedure_names import GROUP_OF, NAMES

client = TestClient(app, follow_redirects=False)
DAY = date(2026, 12, 26)
CODES = ("99284", "70450", "70551", "71046", "93005", "80053")  # six groups
TYPICAL = 1000


def add_hospital(db, number, prices, gross_high=None, updated_on="2026-06-01", city=None, name=None, file=None):
    facility_id = f"{number:06d}"
    db.execute("INSERT INTO hospitals (facility_id, name, city, state, state_slug, city_slug, slug) VALUES (?, ?, ?, 'FL', 'fl', 'tampa', ?)",
               (facility_id, name or f"Hospital {number}", city or f"City {number}", f"h-{number}"))
    db.execute("INSERT INTO price_list_files VALUES (?, ?, ?)", (facility_id, file or f"https://example.org/{number}.csv", updated_on))
    db.executemany("INSERT INTO price_list (facility_id, cpt_code, gross, gross_high) VALUES (?, ?, ?, ?)",
                   [(facility_id, code, gross, gross_high) for code, gross in prices.items()])
    return facility_id


@pytest.fixture(autouse=True)
def prices():
    """Twenty hospitals listing six services at $500 to $2,400."""
    price_game._puzzles.clear()
    with get_db() as db:
        for table in ("price_list", "price_list_files", "price_typical"):
            db.execute(f"DELETE FROM {table}")
        db.executemany("INSERT INTO price_typical VALUES ('US', ?, 300, 500, ?, 2000, NULL)", [(c, TYPICAL) for c in CODES])
        for n in range(20):
            add_hospital(db, 990000 + n, {c: 500 + 100 * n for c in CODES})
    yield
    price_game._puzzles.clear()


@pytest.fixture
def today(monkeypatch):
    class Clock(price_game.datetime):
        @classmethod
        def now(cls, tz=None):
            return cls(2026, 12, 26, 12, tzinfo=tz)
    monkeypatch.setattr(price_game, "datetime", Clock)


def test_everyone_gets_the_same_puzzle_and_the_next_day_differs():
    puzzle = price_game.build_puzzle(DAY)
    assert puzzle == price_game.build_puzzle(DAY)
    assert puzzle["rounds"] != price_game.build_puzzle(DAY + timedelta(days=1))["rounds"]
    assert (puzzle["day"], puzzle["yesterday"], puzzle["date"]) == ("2026-12-26", "2026-12-25", "Dec 26")


def test_rounds_are_varied_and_the_answer_is_the_higher_price():
    code_of = {name: code for code, name in NAMES.items()}
    for days in range(30):
        rounds = price_game.build_puzzle(DAY + timedelta(days=days))["rounds"]
        assert len(rounds) == len({GROUP_OF[code_of[r["service"]]] for r in rounds}) == 5
        assert len({h["url"] for r in rounds for h in r["hospitals"]}) == 10
        for r in rounds:
            amounts = [float(h["price"].strip("$").replace(",", "")) for h in r["hospitals"]]
            assert amounts[r["higher"]] == max(amounts)
            assert max(amounts) / min(amounts) >= price_game.MIN_TIMES_APART
            assert r["times"] == f"{max(amounts) / min(amounts):.1f}"


def test_only_current_believable_prices_are_used():
    with get_db() as db:
        before = {p["facility_id"] for p in price_game._usable_prices("99284", DAY)}
        good = {add_hospital(db, 980001, {"99284": 1000}, gross_high=1250), add_hospital(db, 980002, {"99284": 200}),
                add_hospital(db, 980003, {"99284": 6000}), add_hospital(db, 980004, {"99284": 1000}, updated_on=DAY.isoformat())}
        add_hospital(db, 980011, {"99284": 1000}, gross_high=1251)
        add_hospital(db, 980012, {"99284": 199})
        add_hospital(db, 980013, {"99284": 6001})
        add_hospital(db, 980014, {"99284": 1000}, updated_on="2026-12-27")
        add_hospital(db, 980015, {"99284": 1000}, updated_on="2025-12-24")
        surgeon_fee = add_hospital(db, 980016, {"99284": 1000})
        db.execute("INSERT INTO hospital_prices (facility_id, cpt_code, data_year, set_aside_gross) VALUES (?, '99284', 2026, 1000)", (surgeon_fee,))
        add_hospital(db, 980017, {"99284": 1000}, file="https://example.org/980001.csv")  # the same hospital listed twice
    assert {p["facility_id"] for p in price_game._usable_prices("99284", DAY)} == before | good
    with get_db() as db:
        db.execute("UPDATE price_typical SET hospitals = 299 WHERE cpt_code = '99284'")
    assert price_game._usable_prices("99284", DAY) == []


def test_a_pair_is_in_different_places_and_clearly_apart():
    rng = price_game.random.Random(1)
    here = {"city": "TAMPA", "state": "FL", "gross": 100}
    assert price_game._pick_pair([here, {**here, "gross": 300}], rng) is None
    assert price_game._pick_pair([here, {**here, "city": "MIAMI", "gross": 149}], rng) is None
    assert price_game._pick_pair([here, {**here, "state": "GA", "gross": 150}], rng)


def test_page_renders_the_puzzle_and_keeps_it_for_the_day(today):
    with get_db() as db:
        db.execute("UPDATE hospitals SET name = 'St </script><script>alert(1)</script> Mary' WHERE facility_id LIKE '9900%'")
    html = client.get("/price-game/").text
    assert "<script>alert(1)" not in html
    data = json.loads(re.search(r'id="game-data">(.*?)</script>', html, re.S).group(1))
    assert data["puzzle"]["rounds"][0]["hospitals"][0]["name"].lower().startswith("st </script>")
    assert data["share_url"].endswith("/price-game/?utm_source=share&utm_medium=game")
    assert 'href="/scan?utm_source=price_game"' in html and "What you pay can be different." in html
    assert '/price-game/"/>' in html and 'name="description"' in html and "Which Hospital Charges More?" in html
    with get_db() as db:
        db.execute("DELETE FROM price_list")
    assert 'id="game-data"' in client.get("/price-game/").text


def test_too_few_prices_shows_a_friendly_page_until_there_are_enough(today):
    with get_db() as db:
        db.execute("UPDATE price_typical SET hospitals = 10 WHERE cpt_code IN ('99284', '70450')")
    response = client.get("/price-game/")
    assert response.status_code == 200
    assert "no game today" in response.text and 'href="/prices/" class="bk-btn"' in response.text
    assert 'id="game-data"' not in response.text and "noindex" in response.text
    with get_db() as db:
        db.execute("UPDATE price_typical SET hospitals = 300")
    assert 'id="game-data"' in client.get("/price-game/").text


def test_linked_from_prices_and_listed_in_the_sitemap():
    assert 'href="/price-game/"' in client.get("/prices/").text
    assert "/price-game/</loc>" in client.get("/sitemap-core.xml").text
