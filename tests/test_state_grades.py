"""State grades must follow from the facts and the published tiers, nothing else."""
import re
from itertools import product
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

import main
import state_grades as sg
from debt_limits import STATE_NAMES
from state_rights import BALANCE_BILLING_LAWS, CHARITY_CARE_LAWS, get_map_facts

ROOT = Path(main.__file__).parent
GRADES = sg.all_grades()
GRADED = [code for code in STATE_NAMES if code not in sg.NOT_GRADED]


def test_every_state_is_graded_or_explained():
    assert set(GRADES) == set(STATE_NAMES)
    for code, result in GRADES.items():
        assert (result["grade"] is None) == bool(result["reason"]) == (code in sg.NOT_GRADED)


def test_identical_facts_give_identical_scores():
    by_facts = {}
    for code in GRADED:
        by_facts.setdefault(tuple(sg.state_tiers(code).items()), set()).add((GRADES[code]["score"], GRADES[code]["grade"]))
    assert all(len(results) == 1 for results in by_facts.values())


def test_weights_add_up_and_tiers_stay_inside_them():
    assert sum(weight for _, weight, _ in sg.CATEGORIES.values()) == 100
    for _, weight, tiers in sg.CATEGORIES.values():
        points = [p for _, p, _ in tiers]
        assert points[0] == weight and points[-1] == 0
        assert points == sorted(points, reverse=True) and len(set(points)) == len(points)


def test_better_protection_never_lowers_a_charity_or_time_score():
    order = [key for key, _, _ in sg.TIME_TIERS]
    tiers = [order.index(sg.time_tier(years)) for years in range(1, 15)]
    assert tiers == sorted(tiers)

    charity_points = {key: points for key, points, _ in sg.CHARITY_TIERS}
    levels = [0, 100, 150, 200, 250, 300, 400]

    def points(free_to, discount_to):
        sg.CHARITY_LEVELS["ZZ"] = (free_to, discount_to)
        return charity_points[sg.charity_tier("ZZ")]

    try:
        for (free, disc), (more_free, more_disc) in product(product(levels, levels), repeat=2):
            if more_free >= free and more_disc >= disc:
                assert points(more_free, more_disc) >= points(free, disc)
    finally:
        del sg.CHARITY_LEVELS["ZZ"]


def test_letters_rise_with_scores():
    letters = [sg.letter(score) for score in range(101)]
    assert letters == sorted(letters, reverse=True)
    assert [sg.letter(s) for s in (85, 84, 70, 55, 40, 39)] == ["A", "B", "B", "C", "D", "F"]


def test_ranks_are_shared_by_equal_scores():
    ranks = {}
    for code in GRADED:
        ranks.setdefault(GRADES[code]["score"], set()).add(GRADES[code]["rank"])
    assert all(len(r) == 1 for r in ranks.values())


@pytest.mark.parametrize("code", GRADED)
def test_points_match_the_facts_shown_to_readers(code):
    """A state that scores for a law must show that law, and one that shows a law must score."""
    tiers = sg.state_tiers(code)
    assert (tiers["surprise"] != "none") == (code in BALANCE_BILLING_LAWS)
    assert (tiers["charity"] != "none") == (code in CHARITY_CARE_LAWS)


def test_no_scores_or_letters_are_typed_in_by_state():
    typed = re.compile(r'"(?:AL|WY)": ?\(?\{?[^}\n]{0,40}"(?:score|grade|[A-F][+-]?)"')
    assert [p.name for p in ROOT.glob("*.py") if typed.search(p.read_text())] == []


def test_map_page_publishes_the_method():
    page = TestClient(main.app).get("/map/").text  # templates/state_map.html
    for _, _, tiers in sg.CATEGORIES.values():
        for _, points, test in tiers:
            assert f"<strong>{points}:</strong> {test}" in page
    assert "not an official rating or legal advice" in page
    assert sg.CHECKED_ON_TEXT in page and "is not graded yet" in page


def test_a_missing_law_is_described_as_not_found():
    """A zero means we looked and found nothing, never that no law exists."""
    iowa, alabama = get_map_facts()["IA"], get_map_facts()["AL"]
    assert "We found no state law" in iowa["surprise"] and sg.CHECKED_ON_TEXT in iowa["surprise"]
    assert "We found no state law" in alabama["charity"] and sg.CHECKED_ON_TEXT in alabama["charity"]


@pytest.mark.parametrize("code", ["ID", "MO", "UT"])
def test_states_ungraded_over_an_aid_law_show_that_law(code):
    assert "We found no state law" not in get_map_facts()[code]["charity"]
