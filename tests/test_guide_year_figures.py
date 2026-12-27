"""Yearly federal figures in the guides must match the year they name.

Each January, add the new year's column. Sources: CMS Part A and B fact sheets, Medicare.gov (Part D),
IRS revenue procedures (HSA, HDHP, FSA) and HealthCare.gov (out-of-pocket maximum).
"""
import re

import pytest

from guides import GUIDES
from tests.test_guide_claims import guide_text

YEARS = (2024, 2025, 2026, 2027)
# (words that must be near the amount, the amount for each year in YEARS)
FIGURES = [
    (r"part a|inpatient deductible|benefit period", ("1,632", "1,676", "1,736", "1,776")),
    (r"coinsurance|copay", ("408", "419", "434", "444")),
    (r"reserve", ("816", "838", "868", "888")),
    (r"skilled|snf|21(?:&ndash;|–|-| through | to )(?:100|90)", ("204", "209.50", "217", "222")),
    (r"part b", ("174.70", "185", "202.90", "209.40")),
    (r"part b|annual deductible", ("240", "257", "283", "292")),
    (r"part d|drug", (None, "2,000", "2,100", "2,400")),
    (r"hsa|health savings", ("4,150", "4,300", "4,400", "4,500")),
    (r"hsa|health savings", ("8,300", "8,550", "8,750", "9,000")),
    (r"hdhp|high.deductible", ("1,600", "1,650", "1,700", "1,750")),
    (r"hdhp|high.deductible", ("3,200", "3,300", "3,400", "3,500")),
    (r"fsa", ("3,200", "3,300", "3,400", "3,500")),
    (r"aca|marketplace|federal limit", ("9,450", "9,200", "10,600", "12,000")),
    (r"aca|marketplace|federal limit", ("18,900", "18,400", "21,200", "24,000")),
]


def wrong_years(text: str) -> list[str]:
    """Amounts paired with another year ("$1,632 in 2026"), and old amounts given with no year."""
    wrong = []
    for topic, amounts in FIGURES:
        for year, amount in zip(YEARS, amounts):
            if amount is None:
                continue
            for match in re.finditer(rf"\${re.escape(amount)}(?![\d,]|\.\d)", text):
                before, after = text[max(0, match.start() - 150):match.start()], text[match.end():match.end() + 60]
                if not re.search(rf"\b(?:{topic})", before + after, re.IGNORECASE):
                    continue
                # The year after the amount, past a family amount if there is one ("$12,000 and $24,000 in 2027").
                named = re.match(r"[^$.;<]{0,25}?(?:\$[\d,]+\)?)?[^$.;<]{0,20}?(?:\b(?:in|for) |\()(20\d\d)\b", after)
                # Otherwise the year before it, except in "up from $3,400".
                named = named or re.search(r"\b(20\d\d)\b[^$.;<\d]{0,60}(?<!from )$", before)
                # An old amount with no year reads as today's. $2,000 is too common to judge without one.
                undated = not named and year < 2026 and amount != "2,000"
                if undated or (named and int(named[1]) != year):
                    wrong.append(f"${amount} is the {year} figure, not {named[1] if named else 'current'}: ...{before[-60:]}{match[0]}{after}")
    return wrong


@pytest.mark.parametrize("slug", sorted(GUIDES))
def test_yearly_figures_match_the_year_they_name(slug):
    assert not wrong_years(guide_text(GUIDES[slug]))


@pytest.mark.parametrize("text", [
    "the Medicare Part A deductible ($1,632 in 2026)",
    "a daily coinsurance of $204 for 2026 in a skilled nursing facility",
    "In 2026, the ACA cap is $9,450 for individuals",
    "The HSA limit for 2027 is $4,400",
    "Medicare has a $1,632 Part A deductible per benefit period",
])
def test_a_wrong_year_is_caught(text):
    assert wrong_years(text)


def test_a_right_year_passes():
    assert not wrong_years("The Part A deductible is $1,736 in 2026, $1,776 in 2027. It was $1,632 in 2024.")
