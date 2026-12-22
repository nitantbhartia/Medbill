"""Pages and API routes hidden while the site sells only the Bill Check Report (config.SLIM_LAUNCH).

Hidden pages redirect to the free page that does the nearest job, or the free scan; hidden API routes answer 404.
Nothing is deleted: set SLIM_LAUNCH=0 to bring every product back.
"""

import re

import config

ASSISTANCE_CHECK = "/tools/hospital-financial-assistance-calculator/"
ASSISTANCE_LETTER = "/tools/medical-bill-dispute-letter-generator/?dispute_type=financial_assistance"
DEBT_LETTER = "/tools/debt-validation-letter-generator/"

# Hidden page -> the free page that helps with the same thing. The first match wins; the rest go to the scan.
FREE_PAGES = (
    ("/charity-care/apply", ASSISTANCE_LETTER),
    ("/charity-care", ASSISTANCE_CHECK),
    ("/collection-notice", DEBT_LETTER),
    ("/settle-debt", "/tools/medical-bill-negotiation-script-generator/"),
)

HIDDEN_PAGE_PREFIXES = (
    "/advocacy",
    "/dispute",
    "/autopilot",
    "/advisor",
    "/appeal",
    "/household",
    "/fight-debt",
    "/collection-notice",
    "/charity-care",
    "/settle-debt",
    "/score",
)

HIDDEN_API_PREFIXES = (
    "/api/advocacy",
    "/api/dispute",
    "/api/appeal",
    "/api/appeals",
    "/api/household",
    "/api/negotiate",
    "/api/debt",
    "/api/claims",
    "/api/advisor",
    "/api/autopilot",
    "/api/collection-notice",
    "/api/charity-care/checkout",
    "/api/charity-care/application",
    "/api/settlement",
    "/api/concierge-interest",
    "/api/dispute-outcome",
    "/api/phone-script",
    "/api/message-script",
    "/api/appeal-playbook",
    "/api/appeal-template",
)

# Free API routes whose names start like a hidden prefix.
ALLOWED_API_PATHS = (
    "/api/dispute-letter/",
    "/api/dispute-phone-script/",
    "/api/dispute-packet/",
    "/api/dispute-stats",
)


def _matches(path: str, prefix: str) -> bool:
    return path == prefix or path.startswith(prefix + "/")


def hidden_kind(path: str) -> str | None:
    """'api' or 'page' when the path belongs to a hidden product, else None."""
    if any(path.startswith(allowed) for allowed in ALLOWED_API_PATHS):
        return None
    if any(_matches(path, prefix) for prefix in HIDDEN_API_PREFIXES):
        return "api"
    if any(_matches(path, prefix) for prefix in HIDDEN_PAGE_PREFIXES):
        return "page"
    return None


def free_page(path: str) -> str:
    """Where a link to this page should go: itself, or while its product is hidden, the nearest free page."""
    if not config.SLIM_LAUNCH or hidden_kind(path) != "page":
        return path
    return next((target for prefix, target in FREE_PAGES if _matches(path, prefix)), "/scan")


def free_action(action: dict) -> dict:
    """A suggested step whose page is hidden points at the free page instead, with no price."""
    url = free_page(action["url"])
    if url == action["url"]:
        return action
    return {**action, "url": url, "button": "Open the free tool", **({"price": "Free"} if "price" in action else {})}


_LINK = re.compile(r'(<a\b[^>]*\bhref=")(/[^"#?]*)("[^>]*>)(.*?)(?=</a>)', re.S)


def free_links(html: str) -> str:
    """Point an article's links to hidden products at the free page that does what the link's words promise."""
    from feature_flags import is_on

    def target(match: re.Match) -> str:
        path, words = match[2], match[4].lower()
        free = free_page(path)
        if path == "/fight-debt" and free != path:  # one hub for every kind of trouble, so go by the words
            if "validat" in words:
                free = DEBT_LETTER
            elif "debt" in words:
                free = "/guides/category/medical-debt/"
            elif re.search(r"appeal|denial|denied", words):
                free = "/appeals/" if is_on("appeals") else "/tools/insurance-denial-appeal-letter-generator/"
            elif "tools" in words or "guide" in words:
                free = "/tools/"
        return f"{match[1]}{free}{match[3]}{match[4]}"

    return _LINK.sub(target, html) if config.SLIM_LAUNCH else html
