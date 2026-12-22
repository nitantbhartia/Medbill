"""Structured data for guides. Search engines only allow markup for what a reader can see on the page."""

from __future__ import annotations

import html
import re
from functools import lru_cache

_TAGS = re.compile(r"<[^>]+>")
_CONTENTS = re.compile(r'<nav class="toc".*?</nav>', re.S)
_STEP_LIST = re.compile(r"<h[23][^>]*>((?:(?!</h[23]>).)*)</h[23]>((?:(?!<h[23]).)*?)<ol[^>]*>(.*?)</ol>", re.S)
_STEP_HEADING = re.compile(r"\b(how to|steps?|what to do|do this)\b", re.I)
_ANSWER_MATCH_CHARS = 60  # an answer counts as shown when its opening words are


def plain(text: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(_TAGS.sub("", text or ""))).strip()


def _letters(text: str) -> str:
    return re.sub(r"\W+", "", plain(text)).lower()


@lru_cache(maxsize=1024)
def _visible_letters(body: str) -> str:
    return _letters(body.replace("<", " <"))


def visible_faqs(guide: dict) -> list[dict]:
    """The guide's questions that the article shows with their answers, as plain text."""
    shown = _visible_letters(guide.get("body", ""))
    pairs = [(faq.get("q") or faq.get("question") or "", faq.get("a") or faq.get("answer") or "") for faq in guide.get("faqs") or []]
    return [{"q": plain(q), "a": plain(a)} for q, a in pairs if _letters(q) in shown and _letters(a)[:_ANSWER_MATCH_CHARS] in shown]


def howto(guide: dict) -> dict | None:
    """HowTo data for the longest numbered list under a heading that promises steps. The table of contents is not steps."""
    found = []
    for heading, _, items in _STEP_LIST.findall(_CONTENTS.sub("", guide.get("body", ""))):
        steps = [plain(item) for item in re.findall(r"<li[^>]*>(.*?)</li>", items, re.S)]
        if _STEP_HEADING.search(plain(heading)) and len(steps) >= 3:
            found.append((re.sub(r"^\d+\.\s*", "", plain(heading)), items, steps))
    if not found:
        return None
    name, items, steps = max(found, key=lambda f: len(f[2]))
    leads = [plain(m[1]).rstrip(".:") if (m := re.match(r"\s*<strong[^>]*>(.*?)</strong>", item, re.S)) else "" for item in re.findall(r"<li[^>]*>(.*?)</li>", items, re.S)]
    return {
        "@context": "https://schema.org",
        "@type": "HowTo",
        "name": name,
        "step": [{"@type": "HowToStep", "position": i, "name": lead or text[:80], "text": text} for i, (lead, text) in enumerate(zip(leads, steps), 1)],
    }
