"""Guides must not cite BillKarma statistics we can't reproduce, or link to nothing."""
import re

import pytest

from guides import GUIDES

UNSOURCED_CLAIM = re.compile(
    r"BillKarma(?:&rsquo;s|['\u2019]s)?\s+(?:own\s+|internal\s+|automated\s+)?"
    r"(?:data|analysis|review of|survey|finding|found|stat)\b(?!</a>)",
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
