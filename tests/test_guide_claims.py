"""Guides must not cite BillKarma statistics we can't reproduce, or link to nothing."""
import re
from pathlib import Path

import pytest

from guides import GUIDES

UNSOURCED_CLAIM = re.compile(
    r"BillKarma(?:&rsquo;s|['\u2019]s)?\s+(?:own\s+|internal\s+|automated\s+)?"
    r"(?:data|analysis|review of|survey|finding|found|stat)\b(?!</a>)"
    r"|reviewed by BillKarma",
    re.IGNORECASE,
)


def guide_text(guide: dict) -> str:
    return " ".join([guide["title"], guide["meta_description"], str(guide.get("faqs", "")), guide["body"]])


@pytest.mark.parametrize("slug", sorted(GUIDES))
def test_guide_has_no_unsourced_billkarma_statistic(slug):
    assert not UNSOURCED_CLAIM.search(guide_text(GUIDES[slug]))


@pytest.mark.parametrize("slug", sorted(GUIDES))
def test_guide_has_no_dead_links(slug):
    assert 'href="#"' not in GUIDES[slug]["body"]


@pytest.mark.parametrize("slug", sorted(GUIDES))
def test_guide_does_not_cite_untraceable_sources(slug):
    """These were cited for error rates and markups, but the articles don't exist or don't say it."""
    text = guide_text(GUIDES[slug])
    assert "Medical Billing Advocates of America" not in text
    assert "healthaffairs.org/doi/10.1377/hlthaff" not in text


# Pages that no longer exist, and statutes or bills that are about something else.
DEAD_OR_WRONG = [
    "cms.gov/nosurprises/ending-surprise",
    "poverty-economic-mobility/hhs-poverty-guidelines",
    "consumerfinance.gov/consumer-tools/medical-debt/",
    "consumerfinance.gov/consumer-tools/medical-billing/",
    "dol.gov/agencies/ebsa/laws-and-regulations/laws/mental-health-parity\"",
    "qioprogram.org",
    "codes.alabama.gov",
    "codes.arkansas.gov",
    "22-21-8 ",  # Alabama: accreditation confidentiality, not charity care
    "20-9-1501",  # Arkansas: unrelated to charity care
    "Nevada SB 375",
    "Maryland HB 1122",
    "SB22-189",  # Colorado: failed geriatric training bill
    # State citations that turned out to be about something else, or not to exist.
    "LB 1105", "33-22-2001", "SB 1419", "20-3102", "HB 372", "24-14A", "26.1-36-09.16",
    "131E-214.16", "135.71", "311.372", "46:446.1", "LD 1472", "SB 125 ", "Charitable Health Care Act",
    "HEALTH-002", "44-7-3410", "SB 1072", "26B-2-224", "4089h", "33-25A-8", "SB 5526", "SB 1164",
    "743B.524", "3702.30", "Act 169",
    "482.13",  # Medicare patient rights rule: says nothing about bills
]


@pytest.mark.parametrize("slug", sorted(GUIDES))
def test_guide_does_not_cite_dead_or_wrong_pages(slug):
    text = guide_text(GUIDES[slug])
    assert [s for s in DEAD_OR_WRONG if s in text] == []


@pytest.mark.parametrize("slug", sorted(GUIDES))
def test_guide_explains_the_cfpb_rule_was_vacated(slug):
    """The January 2025 medical debt rule was vacated on July 11, 2025."""
    text = guide_text(GUIDES[slug])
    if re.search(r"January 2025 CFPB rule", text):
        assert re.search(r"vacated|struck down|threw (?:it )?out|court", text)


# States that had not adopted the Medicaid expansion as of December 2026 (KFF tracker).
NOT_EXPANDED = ["Alabama", "Florida", "Georgia", "Kansas", "Mississippi", "South Carolina",
                "Tennessee", "Texas", "Wisconsin", "Wyoming"]


@pytest.mark.parametrize("slug", sorted(GUIDES))
def test_guide_does_not_say_these_states_expanded_medicaid(slug):
    states = "|".join(NOT_EXPANDED)
    assert not re.search(rf"(?<!Has )(?:{states}) (?:has )?(?:fully )?expanded Medicaid", guide_text(GUIDES[slug]))


@pytest.mark.parametrize("slug", sorted(GUIDES))
def test_medicaid_look_back_mentions_the_2027_change(slug):
    """Federal law cuts the three-month look-back for applications from January 1, 2027."""
    text = guide_text(GUIDES[slug])
    if re.search(r"Medicaid[^.]{0,120}(?:up to|back) (?:<strong>)?(?:3|three) months", text):
        assert "2027" in text


# Made-up patient stories were once published as results. Only labelled examples are allowed.
PATIENT_STORY = re.compile(
    r"case stud(?:y|ies)\b|testimonial|success stor"
    r"|\b(?:BillKarma|our) (?:user|customer)s? (?:uploaded|saved|found|got|won|recovered)"
    r"|real dollar example|not verified patient cases",
    re.IGNORECASE,
)
EXAMPLE_BOX = re.compile(r'<div class="(case-study|bill-example)"[^>]*>(.*?)(?=<div class="(?:case-study|bill-example)"|<h2|\Z)', re.DOTALL)
DOCUMENT_TEMPLATE = re.compile(r"template|script|letter|\[|application|agreement", re.IGNORECASE)


@pytest.mark.parametrize("slug", sorted(GUIDES))
def test_guide_has_no_patient_stories(slug):
    assert not PATIENT_STORY.search(guide_text(GUIDES[slug]))


@pytest.mark.parametrize("slug", sorted(GUIDES))
def test_example_boxes_say_they_are_made_up(slug):
    for kind, box in EXAMPLE_BOX.findall(GUIDES[slug]["body"]):
        if "Made-up" in box or "made-up" in box:
            continue
        assert kind == "bill-example", box[:200]
        assert "Itemized Statement" not in box and "Explanation of Benefits &mdash;" not in box, box[:200]
        assert re.search(r"example|sample", box, re.IGNORECASE) or DOCUMENT_TEMPLATE.search(box), box[:200]


def test_made_up_label_is_styled():
    css = (Path(__file__).parent.parent / "static/css/site.css").read_text()
    assert ".article-body .example-label {" in css


# Figures repeated all over the web that no study we could open supports.
FOLKLORE = re.compile(
    r"\b\d{2}\s?(?:%|percent)\s+of\s+(?:all\s+)?(?:medical|hospital)\s+bills\s+(?:contain|have|include)"
    r"|medical (?:bills|debt) (?:are|is) the (?:leading|number one|#1) cause of (?:personal )?bankruptcy", re.IGNORECASE)


@pytest.mark.parametrize("slug", sorted(GUIDES))
def test_guide_does_not_repeat_figures_nobody_can_source(slug):
    text = guide_text(GUIDES[slug])
    for found in FOLKLORE.finditer(text):
        # Naming the figure to say nobody can source it is fine, as long as the page says so right there.
        nearby = text[max(0, found.start() - 300):found.end() + 300]
        assert re.search(r"could not find (?:a|one|any)\b", nearby), found[0]
