"""Guides must not cite BillKarma statistics we can't reproduce, or link to nothing."""
import re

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
