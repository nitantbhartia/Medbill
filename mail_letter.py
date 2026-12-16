"""Get a dispute letter ready for paper: fill the address blanks, refuse any blank left, and make the PDF."""

from __future__ import annotations

import io
import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BLANK = re.compile(r"\[[^\[\]\n]{1,60}\]")
ENCLOSURES = re.compile(r"\n*^Enclosures:.*$", re.MULTILINE)
RULE = re.compile("─{10,}")
FONT = Path(__file__).parent / "static" / "fonts" / "Inter-Variable.ttf"
DPI = 600  # sharp black and white; the PDF library in requirements needs system packages the server may not have
PAGE, MARGIN = (int(8.5 * DPI), 11 * DPI), DPI
FONT_SIZE, LINE_HEIGHT = int(10.5 / 72 * DPI), int(15 / 72 * DPI)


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
    return prepared.strip()


def blanks_left(text: str) -> list[str]:
    return list(dict.fromkeys(BLANK.findall(text)))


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
    width, per_page = PAGE[0] - 2 * MARGIN, (PAGE[1] - 2 * MARGIN) // LINE_HEIGHT
    rows = [row for line in text.splitlines() for row in ([line] if RULE.fullmatch(line.strip()) else _wrap(line.replace("\t", "    "), font, width))]
    return [rows[start:start + per_page] for start in range(0, len(rows), per_page)], font


def page_count(text: str) -> int:
    return len(_layout(text)[0])


def make_pdf(text: str) -> bytes:
    pages, font = _layout(text)
    images = []
    for rows in pages:
        image = Image.new("1", PAGE, 1)
        draw = ImageDraw.Draw(image)
        for number, row in enumerate(rows):
            top = MARGIN + number * LINE_HEIGHT
            if RULE.fullmatch(row.strip()):
                middle = top + LINE_HEIGHT // 2
                draw.line((MARGIN, middle, PAGE[0] - MARGIN, middle), fill=0, width=DPI // 120)
            else:
                draw.text((MARGIN, top), row, font=font, fill=0)
        images.append(image)
    output = io.BytesIO()
    images[0].save(output, "PDF", resolution=DPI, save_all=True, append_images=images[1:])
    return output.getvalue()
