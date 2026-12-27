"""One check for whether text looks like an email address."""

import re

_SHAPE = re.compile(r"[^@\s]+@[^@\s]+\.[^@\s]+")
MAX_CHARS = 254  # the longest a real address can be; without a limit, a huge one takes the pattern minutes and freezes the site


def valid_email(text: str) -> bool:
    text = (text or "").strip()
    return len(text) <= MAX_CHARS and bool(_SHAPE.fullmatch(text))
