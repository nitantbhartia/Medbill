"""Billing contact extraction rules: parse a hospital page and find its billing phone, address and links.

Rules are strict on purpose: a wrong billing number is worse than none. A phone or address is
returned only when exactly one distinct candidate on the page qualifies.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse

import config

BILLING_PATHS = (
    "/billing",
    "/pay-your-bill",
    "/pay-bill",
    "/patients/billing",
    "/patients-visitors/billing",
    "/patient-financial-services",
    "/financial-assistance",
)
NAV_LINK_RE = re.compile(r"bill|pay|financial assistance", re.I)
FINANCIAL_LINK_RE = re.compile(r"financial assistance|charity care|financial (aid|help)\b|financial services ?/ ?assistance", re.I)
PAYMENT_LINK_RE = re.compile(
    r"pay (your |my |a )?(hospital )?bill( online)?|pay online|online bill pay(ment)?|bill pay|make a payment|pay now|"
    r"pay as (a )?guest|guest pay(ment)?|online pay(ment)? portal|pay with \w+.{0,40}",
    re.I,
)
BILLING_KEYWORD_RE = re.compile(
    r"billing|patient financial services|business office|pay(ing)? your bill|account questions|patient accounts?|"
    r"questions about (your|a|my) bill|(on|about) your bills?|financial questions",
    re.I,
)
CALL_CUE_RE = re.compile(r"\b(call|phone|telephone|dial|tel|contact)\b", re.I)
# A number labelled only for paying, payment plans, card payments or faxes isn't the line for billing questions.
PAYMENT_ONLY_RE = re.compile(r"(pay(ments?)? by phone|phone payments?|payment plans?|pay by card|card payments?|fax|automated)\W*$", re.I)
# Two numbers for the same office: "270-745-1100 or 1-800-786-1581", "Local 208-367-2130 Toll-Free 1-866-626-7272".
ALTERNATE_RE = re.compile(r"^\W*(or|toll[- ]?free|local|\(?toll[- ]?free\)?)\W*(toll[- ]?free|local)?\W*(1[-.\s]?)?$", re.I)
PLACEHOLDER_HREFS = frozenset({"", "#", "undefined", "null", "none"})
LABEL_COLON_RE = re.compile(r"^[A-Za-z ]{0,25}:\s*$")  # "Patient account questions: (405) 779-2267"
FAX_AFTER_RE = re.compile(r"^\W{0,3}fax\b", re.I)  # "(270) 745-1417 Fax"
QUESTION_PROMPT_RE = re.compile(r"\b(questions\?|call us|for questions|here to help)", re.I)
# A number whose own label names another line: "Contact Us Hospital 775-751-7500", "Main line:", "Emergency".
OTHER_LINE_RE = re.compile(
    r"\b(hospital|main( line| number)?|emergency|operator|switchboard|directory|appointments?|scheduling|careers|"
    r"tty|nurse line|general information)\W{0,3}$",
    re.I,
)
DOCUMENT_RE = re.compile(r"\.(pdf|docx?)(\?|$)", re.I)
MAIL_CUE_RE = re.compile(r"\b(mail|mailed|mailing|send|remit|payable)\b", re.I)
SENTENCE_BREAK_RE = re.compile(r"[.!?]\s+[A-Z]")
PHONE_RE = re.compile(r"(?<!\d)(?:\+?1[-.\s]?)?\(?([2-9]\d{2})\)?[-.\s]?([2-9]\d{2})[-.\s]?(\d{4})(?!\d)")
STREET_SUFFIX = (
    r"Street|St|Avenue|Ave|Road|Rd|Boulevard|Blvd|Drive|Dr|Way|Parkway|Pkwy|Lane|Ln|"
    r"Highway|Hwy|Place|Pl|Court|Ct"
)
ADDRESS_RE = re.compile(
    rf"(?:(?i:P\.?\s?O\.?\s?Box)\s+\d+|\d{{1,6}}\s+(?:[A-Za-z0-9'\-]+\.?\s+){{0,4}}?(?:{STREET_SUFFIX})\.?)"
    r"\s*,?\s*[A-Za-z .'-]{2,40}?,?\s+[A-Z]{2}\s+\d{5}(?:-\d{4})?"
)
PO_BOX_RE = re.compile(r"P\.?\s?O\.?\s?Box", re.I)
# Hosts that serve files for many organizations; a domain from them says nothing about one hospital.
SHARED_HOST_SUFFIXES = (
    "cms.gov", "medicare.gov", "irs.gov", "amazonaws.com", "cloudfront.net", "googleapis.com",
    "github.com", "githubusercontent.com", "dropbox.com", "box.com", "sharepoint.com",
    "windows.net", "dolthub.com",
)
GENERIC_NAME_WORDS = frozenset({
    "hospital", "hospitals", "medical", "center", "centre", "health", "healthcare", "regional",
    "general", "system", "community", "university", "clinic", "campus", "services",
})


@dataclass
class Page:
    text: str
    links: list[tuple[str, str]]


@dataclass
class BillingContact:
    source_url: str
    billing_phone: str | None = None
    billing_address: str | None = None
    financial_assistance_url: str | None = None
    payment_url: str | None = None

    def has_data(self) -> bool:
        return any((self.billing_phone, self.billing_address, self.financial_assistance_url, self.payment_url))


class _PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.text_parts: list[str] = []
        self.links: list[tuple[str, str]] = []
        self._hidden_depth = 0
        self._href: str | None = None
        self._anchor_parts: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self._hidden_depth += 1
        elif tag == "a":
            self._href = (dict(attrs).get("href") or "").strip()
            self._anchor_parts = []

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self._hidden_depth = max(0, self._hidden_depth - 1)
        elif tag == "a" and self._href is not None:
            self.links.append((self._href, " ".join(self._anchor_parts)))
            self._href = None

    def handle_data(self, data):
        if self._hidden_depth:
            return
        self.text_parts.append(data)
        if self._href is not None:
            self._anchor_parts.append(data)


def parse_page(html_text: str) -> Page:
    parser = _PageParser()
    parser.feed(html_text)
    parser.close()
    text = re.sub(r"\s+", " ", " ".join(parser.text_parts)).strip()
    return Page(text=text, links=parser.links)


def _format_phone(digits: str) -> str:
    return f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"


def _keyword_spans(text: str) -> list[tuple[int, int]]:
    return [m.span() for m in BILLING_KEYWORD_RE.finditer(text)]


def _nearest_keyword_before(start: int, keywords: list[tuple[int, int]]) -> tuple[int, int] | None:
    before = [span for span in keywords if span[1] <= start]
    return max(before, key=lambda span: span[1], default=None)


def _is_billing_phone(text: str, start: int, keywords: list[tuple[int, int]]) -> bool:
    if OTHER_LINE_RE.search(text[max(0, start - 30):start]):
        return False
    nearest = _nearest_keyword_before(start, keywords)
    if nearest is None:
        return False
    keyword_start, keyword_end = nearest
    if start - keyword_end > config.BILLING_CONTACT_KEYWORD_WINDOW_CHARS:
        return False
    between = text[keyword_end:start]
    if SENTENCE_BREAK_RE.search(between):
        # A billing heading followed by "Questions? Call us." is one thought; any other new sentence isn't.
        last = list(SENTENCE_BREAK_RE.finditer(between))[-1]
        if not (len(between) <= config.BILLING_CONTACT_PROMPT_CHARS and QUESTION_PROMPT_RE.search(between)):
            return False
        if CALL_CUE_RE.search(between[last.start():]) is None:
            return False
    if LABEL_COLON_RE.match(between):
        return True
    cue_zone = text[max(0, keyword_start - config.BILLING_CONTACT_CALL_CUE_CHARS):start]
    return CALL_CUE_RE.search(cue_zone) is not None


def find_billing_phone(page: Page) -> str | None:
    """The one billing number on the page. Lines only for payments or faxes drop out when another remains, and a
    number given with its own toll-free or local twin counts once. Anything else ambiguous returns None."""
    text = page.text
    keywords = _keyword_spans(text)
    found = [m for m in PHONE_RE.finditer(text) if _is_billing_phone(text, m.start(), keywords)]
    found = [m for m in found if not FAX_AFTER_RE.match(text[m.end():m.end() + 8])]
    general = [m for m in found if not PAYMENT_ONLY_RE.search(text[max(0, m.start() - 40):m.start()])]
    found = general or found
    numbers: list[str] = []
    twins: set[str] = set()  # the other number of a "local or toll-free" pair: the same office
    previous = None
    for match in found:
        number = "".join(match.groups())
        if previous is not None and ALTERNATE_RE.match(text[previous.end():match.start()]):
            twins.add(number)
        elif number not in numbers and number not in twins:
            numbers.append(number)
        previous = match
    return _format_phone(numbers[0]) if len(numbers) == 1 else None


def _is_mailing_address(text: str, match: re.Match, keywords: list[tuple[int, int]]) -> bool:
    start, end = match.span()
    window = config.BILLING_CONTACT_KEYWORD_WINDOW_CHARS
    if not any(max(0, k_start - end, start - k_end) <= window for k_start, k_end in keywords):
        return False
    if PO_BOX_RE.match(match.group(0)):
        return True
    cue_zone = text[max(0, start - config.BILLING_CONTACT_MAIL_CUE_CHARS):start]
    return MAIL_CUE_RE.search(cue_zone) is not None


def find_billing_address(page: Page) -> str | None:
    keywords = _keyword_spans(page.text)
    addresses = {
        match.group(0)
        for match in ADDRESS_RE.finditer(page.text)
        if _is_mailing_address(page.text, match, keywords)
    }
    return addresses.pop() if len(addresses) == 1 else None


def find_link(page: Page, pattern: re.Pattern, page_url: str, whole_text: bool = False) -> str | None:
    """First link to a different page whose wording matches, a web page before a PDF or Word file.
    A link back to this page says nothing useful."""
    documents = []
    for href, anchor_text in page.links:
        if href.lower() in PLACEHOLDER_HREFS or href.lower().startswith(("javascript:", "mailto:", "tel:")):
            continue  # a script fills these in; there's no real page behind them
        text = " ".join(anchor_text.split())  # link text often spans lines in the page source
        matched = pattern.fullmatch(text) if whole_text else pattern.search(text)
        if not matched:
            continue
        absolute = urljoin(page_url, href).split("#")[0]
        if urlparse(absolute).scheme in ("http", "https") and absolute != page_url.split("#")[0]:
            if not DOCUMENT_RE.search(absolute):
                return absolute
            documents.append(absolute)
    return documents[0] if documents else None


def extract_contact(page: Page, page_url: str) -> BillingContact:
    return BillingContact(
        source_url=page_url,
        billing_phone=find_billing_phone(page),
        billing_address=find_billing_address(page),
        financial_assistance_url=find_link(page, FINANCIAL_LINK_RE, page_url),
        payment_url=find_link(page, PAYMENT_LINK_RE, page_url, whole_text=True),
    )


def _is_shared_host(host: str) -> bool:
    return any(host == suffix or host.endswith("." + suffix) for suffix in SHARED_HOST_SUFFIXES)


def site_root(url: str) -> str:
    parsed = urlparse(url)
    return f"{parsed.scheme}://{parsed.netloc}/"


def root_from_stored_urls(urls: list[str | None]) -> str | None:
    for url in urls:
        parsed = urlparse(url or "")
        host = parsed.hostname or ""
        if parsed.scheme not in ("http", "https") or not host or _is_shared_host(host):
            continue
        return site_root(url)
    return None


def name_tokens(name: str) -> list[str]:
    min_chars = config.BILLING_CONTACT_NAME_MIN_TOKEN_CHARS
    words = re.findall(r"[a-z]+", name.lower())
    return [w for w in words if len(w) >= min_chars and w not in GENERIC_NAME_WORDS]


def homepage_names_hospital(page: Page, name: str) -> bool:
    text = page.text.lower()
    return any(re.search(rf"\b{re.escape(token)}\b", text) for token in name_tokens(name))


def candidate_urls(root: str, home: Page) -> list[str]:
    host = urlparse(root).netloc
    nav_urls = []
    for href, anchor_text in home.links:
        absolute = urljoin(root, href)
        parsed = urlparse(absolute)
        if NAV_LINK_RE.search(anchor_text) and parsed.netloc == host and parsed.scheme in ("http", "https"):
            nav_urls.append(absolute)
    # Shallowest first: a general billing page beats a single clinic's payment page reached from the same nav.
    nav_urls.sort(key=lambda url: urlparse(url).path.count("/"))
    fixed_urls = [urljoin(root, path) for path in BILLING_PATHS]
    urls = list(dict.fromkeys(nav_urls[: config.BILLING_CONTACT_MAX_NAV_LINKS] + fixed_urls))
    return [url for url in urls if url != root]
