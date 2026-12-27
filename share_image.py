"""The preview pictures social apps show for a BillKarma link. PNG, because Facebook, LinkedIn and Messages ignore SVG."""

from __future__ import annotations

import io
from functools import lru_cache

from fastapi import APIRouter, HTTPException
from fastapi.responses import Response
from PIL import Image, ImageDraw, ImageFont

import cash_price_report
import insurer_report
import price_file_tracker
import price_list
from guides import get_guide

router = APIRouter()
INK, SOFT, PAPER, MARKER = "#0E1726", "#3B4658", "#F4F5F7", "#FFE14D"
WIDTH, HEIGHT, LEFT = 1200, 630, 72


@lru_cache(maxsize=16)
def _font(size: int, weight: str = "Bold") -> ImageFont.FreeTypeFont:
    font = ImageFont.truetype("static/fonts/Inter-Variable.ttf", size)
    font.set_variation_by_name(weight)
    return font


def _wrap(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont) -> list[str]:
    lines = [""]
    for word in text.split():
        longer = f"{lines[-1]} {word}".strip()
        if lines[-1] and draw.textlength(longer, font=font) > WIDTH - 2 * LEFT:
            lines.append(word)
        else:
            lines[-1] = longer
    return lines


@lru_cache(maxsize=200)
def png(title: str, detail: str = "", figure: str = "") -> bytes:
    """A card with BillKarma's name, an optional big highlighted figure, a title and a line under it."""
    image = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    draw = ImageDraw.Draw(image)
    draw.text((LEFT, 56), "BillKarma", font=_font(38), fill=INK)
    y = 150
    if figure:
        box = draw.textbbox((LEFT, y), figure, font=_font(150, "ExtraBold"))
        draw.rectangle((LEFT - 8, box[1] - 14, box[2] + 16, box[3] + 14), fill=MARKER)
        draw.text((LEFT, y), figure, font=_font(150, "ExtraBold"), fill=INK)
        y = box[3] + 44
    size = next(s for s in (72, 62, 54, 46, 38) if len(_wrap(draw, title, _font(s))) * s * 1.2 < 480 - y or s == 38)
    for line in _wrap(draw, title, _font(size)):
        draw.text((LEFT, y), line, font=_font(size), fill=INK)
        y += round(size * 1.2)
    for line in _wrap(draw, detail, _font(30, "Regular"))[:2]:
        y += 40
        draw.text((LEFT, y - 16), line, font=_font(30, "Regular"), fill=SOFT)
    draw.text((LEFT, HEIGHT - 72), "billkarma.app", font=_font(26, "Medium"), fill=SOFT)
    out = io.BytesIO()
    image.save(out, "PNG", optimize=True)
    return out.getvalue()


def _words(slug: str) -> dict | None:
    if slug == "home":
        return {"title": "See which charges on your hospital bill are worth asking about", "detail": "Free check against what Medicare pays."}
    if slug == "2026-cash-price-report" and (found := cash_price_report.report()):
        national = found["national"]
        return {"figure": f"{national['below_highest']:.0%}", "title": "of the time, a hospital's cash price was lower than what at least one insurer agreed to pay",
                "detail": f"{national['comparisons']:,} prices at {national['hospitals']:,} hospitals"}
    if slug == "hospital-price-file-tracker" and (found := price_file_tracker.tracker()):
        national = found["national"]
        return {"figure": f"{national['months']} months", "title": "the typical age of a hospital price file when we collected it",
                "detail": f"{national['dated']:,} hospital price files, by state"}
    if slug == "2026-insurer-denial-report" and (found := insurer_report.findings()):
        return {"figure": f"{found['national']['denial_rate']:.1%}", "title": f"of in-network claims were denied on HealthCare.gov plans in {found['year']}", "detail": "Source: CMS"}
    if slug.startswith("price-") and (found := price_list.for_procedure(slug[6:].upper())):
        return {"figure": f"${found['us']['typical']:,.0f}", "title": f"{found['name']}: typical US hospital list price", "detail": f"From {found['us']['hospitals']:,} hospitals' own price files"}
    guide = get_guide(slug)
    return {"title": guide["title"]} if guide else None


@router.get("/og/{slug}.png")
def share_image(slug: str):
    words = _words(slug)
    if not words:
        raise HTTPException(404, "Not found")
    return Response(png(**words), media_type="image/png", headers={"Cache-Control": "public, max-age=604800"})
