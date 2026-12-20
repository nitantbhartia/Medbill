"""Hospital search finds what people call a hospital, and names read the way the hospital writes them."""

import pytest

from db import get_db
from hospital_seo import _display_name
from tests.test_mobile_routes import client, mobile_setup, new_device  # noqa: F401

HOSPITALS = [("990001", "MASSACHUSETTS GENERAL HOSPITAL", "BOSTON", "MA"),
             ("990002", "SAINT JOSEPH MEDICAL CENTER", "BURBANK", "CA"),
             ("990003", "WEST VALLEY HOSPITAL", "GOODYEAR", "AZ"),
             ("990004", "JACKSON HEALTH SYSTEM", "MIAMI", "FL"),
             ("990005", "UC SAN DIEGO HEALTH HILLCREST", "SAN DIEGO", "CA"),
             ("990006", "RADY CHILDREN'S HOSPITAL - SAN DIEGO", "SAN DIEGO", "CA")]


@pytest.fixture
def listed(monkeypatch):
    with get_db() as db:
        for fid, name, city, state in HOSPITALS:
            db.execute("INSERT OR IGNORE INTO hospitals (facility_id, name, city, state, zip, slug, state_slug, city_slug) "
                       "VALUES (?, ?, ?, ?, '00000', ?, ?, ?)", (fid, name, city, state, f"h{fid}", state.lower(), city.lower()))
        view = db.execute("SELECT sql FROM sqlite_master WHERE name = 'listed_hospitals'").fetchone()
    return view


def search(q):
    _, headers = new_device()
    return [h["name"] for h in client.get("/api/m/hospitals/search", params={"q": q}, headers=headers).json()["data"]["hospitals"]]


@pytest.mark.parametrize("typed, found", [
    ("Mass General", "Massachusetts General Hospital"),
    ("MGH", "Massachusetts General Hospital"),
    ("St Joseph Med Ctr", "Saint Joseph Medical Center"),
    ("Jackson Memorial", "Jackson Health System"),
    ("UCSD", "UC San Diego Health Hillcrest"),
    ("rady childrens", "Rady Children's Hospital - San Diego"),
    ("Rady Children’s", "Rady Children's Hospital - San Diego"),
])
def test_what_people_type_finds_the_hospital(listed, typed, found):
    if not listed:
        pytest.skip("no listed_hospitals view in this schema")
    assert found in search(typed)


def test_a_short_word_must_start_a_word(listed):
    if not listed:
        pytest.skip("no listed_hospitals view in this schema")
    assert "West Valley Hospital" not in search("st joseph")


@pytest.mark.parametrize("filed, shown", [
    ("RADY CHILDREN'S HOSPITAL - SAN DIEGO", "Rady Children's Hospital - San Diego"),
    ("Children'S Hospital Of Orange County", "Children's Hospital of Orange County"),
    ("UC SAN DIEGO HEALTH", "UC San Diego Health"),
    ("NYU LANGONE HOSPITALS", "NYU Langone Hospitals"),
    ("O'CONNOR HOSPITAL", "O'Connor Hospital"),
    ("THE QUEENS MEDICAL CENTER", "The Queens Medical Center"),
    ("HOSPITAL OF THE UNIVERSITY OF PENNSYLVANIA", "Hospital of the University of Pennsylvania"),
    ("Scripps Mercy Hospital", "Scripps Mercy Hospital"),
])
def test_names_read_the_way_hospitals_write_them(filed, shown):
    assert _display_name(filed) == shown
