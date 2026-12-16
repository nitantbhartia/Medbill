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
