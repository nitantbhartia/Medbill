"""Where members of each insurer on /insurance-denials/ send an appeal: mailing address, fax, phone and appeal page.

Display only. Nothing here is ever used to mail or fax an appeal: the app sends only to the address or fax printed on the
person's own denial letter. Every value was read on the insurer's own site (or its parent company's) on the date in
"checked", and each entry names the page it came from. data/published/insurer_appeal_contacts_README.md says what was
left out and why.
"""

from __future__ import annotations

import json
from datetime import date
from functools import lru_cache
from pathlib import Path

DATA = Path(__file__).parent / "data" / "published" / "insurer_appeal_contacts.json"


@lru_cache(maxsize=1)
def _insurers() -> dict[str, dict]:
    return json.loads(DATA.read_text())["insurers"]


def all_slugs() -> list[str]:
    return sorted(_insurers())


def for_slug(slug: str) -> dict | None:
    """{"note", "note_source", "contacts": [...]} for this insurer page, or None when we have nothing checked."""
    entry = _insurers().get(slug)
    if not entry:
        return None
    contacts = [{**item, "checked_label": _label(item["checked"])} for item in entry.get("contacts", [])]
    return {**entry, "contacts": contacts}


def single_mail(entry: dict | None) -> dict | None:
    """The one contact to quote in a short answer, when every listed mailing address is the same; else None."""
    with_mail = [item for item in (entry or {}).get("contacts", []) if item.get("mail")]
    if not with_mail or len({item["mail"] for item in with_mail}) > 1:
        return None
    return with_mail[0]


def _label(checked: str) -> str:
    day = date.fromisoformat(checked)
    return f"{day:%B} {day.day}, {day.year}"
