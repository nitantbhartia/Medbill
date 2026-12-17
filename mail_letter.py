"""Get a dispute letter ready for paper: fill the address blanks, refuse any blank left, and make the PDF."""

from __future__ import annotations

import io
import re
import unicodedata
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BLANK = re.compile(r"\[[^\[\]\n]{1,60}\]")
ENCLOSURES = re.compile(r"\n*^Enclosures:.*$", re.MULTILINE)
RULE = re.compile("─{10,}")
FONT = Path(__file__).parent / "static" / "fonts" / "Inter-Variable.ttf"
DPI = 600  # sharp black and white; the PDF library in requirements needs system packages the server may not have
PAGE, MARGIN = (int(8.5 * DPI), 11 * DPI), DPI
MISSING = "\U0010ffff"  # never assigned, so the font draws its empty box for it
FONT_SIZE, LINE_HEIGHT = int(10.5 / 72 * DPI), int(15 / 72 * DPI)
FIRST_TOP = int(3.1 * DPI)  # Lob prints both addresses in a white box on page 1, down to 2.84 inches


def address_lines(address: dict) -> str:
    street = "\n".join(line for line in (address["line1"], address.get("line2")) if line)
    return f"{street}\n{address['city']}, {address['state']} {address['zip']}"


def prepare_text(text: str, sender: dict, recipient: dict) -> str:
    """The letter as it will be printed. Nothing is enclosed, so that line goes too."""
    sender_address = address_lines(sender)
    prepared = (text.replace("[Your Name]", sender["name"])
                .replace("[Your Address]", sender_address)
                .replace("[Hospital Address]", address_lines(recipient))
                .replace("\n[Your Email / Phone]", "")
                .replace("[Your Email / Mailing Address]", "my address above")
                .replace("\n[Your Signature]", ""))
    prepared = ENCLOSURES.sub("", prepared)
    # Accents typed as separate marks become one letter, and invisible characters go; both would print badly.
    return "".join(c for c in unicodedata.normalize("NFC", prepared) if unicodedata.category(c) != "Cf").strip()


def blanks_left(text: str) -> list[str]:
    return list(dict.fromkeys(BLANK.findall(text)))


def unprintable(*texts: str) -> list[str]:
    """Characters our font doesn't have, like Chinese, Arabic and emoji. They would print as empty boxes.
    Rules are drawn, not typed, so they are fine."""
    font = ImageFont.truetype(str(FONT), 48)
    box = bytes(font.getmask(MISSING))
    characters = dict.fromkeys(c for c in unicodedata.normalize("NFC", RULE.sub("", "\n".join(texts))) if not c.isspace() and unicodedata.category(c) != "Cf")
    return [c for c in characters if bytes(font.getmask(c)) == box]


def _wrap(line: str, font: ImageFont.FreeTypeFont, width: int) -> list[str]:
    """One line of the letter as printed lines. Wrapped text keeps the first line's indent."""
    indent = line[: len(line) - len(line.lstrip())]
    rows, current = [], indent
    for word in line.split():
        longer = f"{current} {word}" if current.strip() else current + word
        if font.getlength(longer) <= width:
            current = longer
            continue
        if current.strip():
            rows.append(current)
        current = indent + word
        while font.getlength(current) > width:  # a long web address
            cut = next(n for n in range(len(current), 0, -1) if font.getlength(current[:n]) <= width)
            rows.append(current[:cut])
            current = indent + current[cut:]
    return [*rows, current]


def _layout(text: str) -> tuple[list[list[str]], ImageFont.FreeTypeFont]:
    """The printed lines of each page."""
    font = ImageFont.truetype(str(FONT), FONT_SIZE)
    width = PAGE[0] - 2 * MARGIN
    first, per_page = ((PAGE[1] - MARGIN - top) // LINE_HEIGHT for top in (FIRST_TOP, MARGIN))
    rows = [row for line in text.splitlines() for row in ([line] if RULE.fullmatch(line.strip()) else _wrap(line.replace("\t", "    "), font, width))]
    return [rows[:first], *(rows[start:start + per_page] for start in range(first, len(rows), per_page))], font


def page_count(text: str) -> int:
    return len(_layout(text)[0])


def make_pdf(text: str) -> bytes:
    pages, font = _layout(text)
    images = []
    for page, rows in enumerate(pages):
        image = Image.new("1", PAGE, 1)
        draw = ImageDraw.Draw(image)
        for number, row in enumerate(rows):
            top = (MARGIN if page else FIRST_TOP) + number * LINE_HEIGHT
            if RULE.fullmatch(row.strip()):
                middle = top + LINE_HEIGHT // 2
                draw.line((MARGIN, middle, PAGE[0] - MARGIN, middle), fill=0, width=DPI // 120)
            else:
                draw.text((MARGIN, top), row, font=font, fill=0)
        images.append(image)
    output = io.BytesIO()
    images[0].save(output, "PDF", resolution=DPI, save_all=True, append_images=images[1:])
    return output.getvalue()
