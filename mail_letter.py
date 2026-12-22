"""Get a dispute letter ready for paper: fill the address blanks, refuse any blank left, and make the PDF."""

from __future__ import annotations

import io
import re
import unicodedata
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

BLANK = re.compile(r"\[[^\[\]\n]{1,120}\]")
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
    recipient_address = address_lines(recipient)
    prepared = text
    # Older letter templates write some blanks in other capitals; they mean the same thing.
    for blank, value in (("[Your Name]", sender["name"]), ("[Your name]", sender["name"]), ("[YOUR NAME]", sender["name"]),
                         ("[Your Address]", sender_address), ("[YOUR ADDRESS]", sender_address),
                         ("[Hospital Address]", recipient_address), ("[APPEALS ADDRESS]", recipient_address),
                         ("[Insurance company]", recipient["name"]),
                         # A final no goes to the office the person's letter names, and that is where they are mailing it.
                         ("[Office named in your redetermination notice]", f"{recipient['name']}\n{recipient_address}"),
                         ("[Your state Medicaid agency's fair hearing office]", f"{recipient['name']}\n{recipient_address}")):
        prepared = prepared.replace(blank, value)
    prepared = (prepared
                .replace("\n[Your Email / Phone]", "")
                .replace("[Your Email / Mailing Address]", "my address above")
                .replace("\n[Your Signature]", ""))
    prepared = ENCLOSURES.sub("", prepared)
    # Accents typed as separate marks become one letter, and invisible characters go; both would print badly.
    return "".join(c for c in unicodedata.normalize("NFC", prepared) if unicodedata.category(c) != "Cf").strip()


DATE_LINE = re.compile(r"^(January|February|March|April|May|June|July|August|September|October|November|December) \d{1,2}, \d{4}$", re.MULTILINE)


def with_blanks(text: str, sender: dict, recipient: dict, today: str) -> str:
    """A letter that was printed, ready to send again: both addresses are blanks once more and it carries today's date."""
    for address, blank in ((sender, "[Your Address]"), (recipient, "[Hospital Address]")):
        text = text.replace(unicodedata.normalize("NFC", address_lines(address)), blank)
    return DATE_LINE.sub(today, text, count=1)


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


def _layout(text: str, first_top: int = FIRST_TOP) -> tuple[list[list[str]], ImageFont.FreeTypeFont]:
    """The printed lines of each page."""
    font = ImageFont.truetype(str(FONT), FONT_SIZE)
    width = PAGE[0] - 2 * MARGIN
    first, per_page = ((PAGE[1] - MARGIN - top) // LINE_HEIGHT for top in (first_top, MARGIN))
    rows = [row for line in text.splitlines() for row in ([line] if RULE.fullmatch(line.strip()) else _wrap(line.replace("\t", "    "), font, width))]
    return [rows[:first], *(rows[start:start + per_page] for start in range(first, len(rows), per_page))], font


def page_count(text: str) -> int:
    return len(_layout(text)[0])


ATTACHMENT_DPI = 200  # photos of documents: sharp enough to read, small enough to send


def attachment_page(path: str) -> Image.Image:
    """One photographed page, gray, fitted inside the margins of a letter-size page."""
    with Image.open(path) as photo:
        photo = ImageOps.exif_transpose(photo).convert("L")
        width, height = int(8.5 * ATTACHMENT_DPI), 11 * ATTACHMENT_DPI
        margin = ATTACHMENT_DPI // 2
        photo.thumbnail((width - 2 * margin, height - 2 * margin))
        page = Image.new("L", (width, height), 255)
        page.paste(photo, ((width - photo.width) // 2, (height - photo.height) // 2))
        return page


def make_pdf(text: str, attachments: list[str] | None = None, top_margin_for_address: bool = True) -> bytes:
    """The letter, then any attached pages (an appeal's records), as one PDF.
    Without top_margin_for_address the first page starts at the normal margin, for a letter the person sends themselves."""
    letter = _letter_pdf(text, FIRST_TOP if top_margin_for_address else MARGIN)
    if not attachments:
        return letter
    from pypdf import PdfReader, PdfWriter
    pages = [attachment_page(path) for path in attachments]
    extra = io.BytesIO()
    pages[0].save(extra, "PDF", resolution=ATTACHMENT_DPI, save_all=True, append_images=pages[1:])
    writer = PdfWriter()
    for part in (letter, extra.getvalue()):
        for page in PdfReader(io.BytesIO(part)).pages:
            writer.add_page(page)
    output = io.BytesIO()
    writer.write(output)
    return output.getvalue()


def _letter_pdf(text: str, first_top: int = FIRST_TOP) -> bytes:
    pages, font = _layout(text, first_top)
    images = []
    for page, rows in enumerate(pages):
        image = Image.new("1", PAGE, 1)
        draw = ImageDraw.Draw(image)
        for number, row in enumerate(rows):
            top = (MARGIN if page else first_top) + number * LINE_HEIGHT
            if RULE.fullmatch(row.strip()):
                middle = top + LINE_HEIGHT // 2
                draw.line((MARGIN, middle, PAGE[0] - MARGIN, middle), fill=0, width=DPI // 120)
            else:
                draw.text((MARGIN, top), row, font=font, fill=0)
        images.append(image)
    output = io.BytesIO()
    images[0].save(output, "PDF", resolution=DPI, save_all=True, append_images=images[1:])
    return output.getvalue()
