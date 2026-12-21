"""Procedure names on public pages are plain English, not the hospital's billing shorthand."""

import procedure_pages


def test_known_codes_use_their_plain_name_over_the_billing_shorthand():
    assert procedure_pages._friendly_name("72148", "MR L SPINE WO CON") == "MRI lower back, no contrast"
    assert procedure_pages._friendly_name("99285", "EMERGENCY DEPT VISIT HI MDM") == "ER visit, level 5 (most serious)"


def test_unknown_codes_still_get_a_tidied_description():
    assert procedure_pages._friendly_name("00000", "SOME RARE THING") == "Some Rare Thing"


def test_compare_headers_wrap_long_names_instead_of_cutting_them_off():
    page = open("templates/compare_detail.html").read()
    assert "truncate\">{{ data.a.name }}" not in page and "truncate\">{{ data.b.name }}" not in page
