"""Draw strings with script-aware font fallback (Inter brand + Noto scripts)."""
from __future__ import annotations

import os
import re
import unicodedata

from PIL import ImageFont

from bidi_layout import RTL_LOCALES, visual_text

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")
NOTO_SYS = "/usr/share/fonts/truetype/noto/"

HEBREW = re.compile(r"[\u0590-\u05FF\u05F4]")
THAI = re.compile(r"[\u0E00-\u0E7F]")
CJK = re.compile(r"[\u3040-\u30FF\u3400-\u9FFF\uAC00-\uD7AF]")

CJK_TAG = {"zh-CN": "SC", "zh-TW": "TC", "ja": "JP", "ko": "KR"}

INTER_VAR = os.path.join(FONTS, "Inter-VariableFont_opsz,wght.ttf")
INTER_TIGHT_VAR = os.path.join(FONTS, "InterTight-VariableFont_wght.ttf")
SORA_VAR = os.path.join(FONTS, "Sora-VariableFont_wght.ttf")

_AXIS = {
    "Medium": 500,
    "SemiBold": 600,
    "Bold": 700,
    "ExtraBold": 800,
}


def _brand_var(family: str, size: int, weight: str):
    path = INTER_TIGHT_VAR if family == "inter_tight" else INTER_VAR if family == "inter" else SORA_VAR
    f = ImageFont.truetype(path, size)
    try:
        axes = [_AXIS.get(weight, 500)]
        if family == "inter":
            axes = [14, _AXIS.get(weight, 500)]
        f.set_variation_by_axes(axes)
    except Exception:
        pass
    return f


def script_of(ch: str) -> str:
    if HEBREW.match(ch):
        return "he"
    if THAI.match(ch):
        return "th"
    if CJK.match(ch):
        return "cjk"
    return "latn"


def glyph_font(ch: str, locale: str, size: int, weight: str, family: str = "inter"):
    sc = script_of(ch)
    if sc == "he":
        bold = weight not in ("Regular", "Medium")
        fn = "NotoSansHebrew-Bold.ttf" if bold else "NotoSansHebrew-Regular.ttf"
        return ImageFont.truetype(NOTO_SYS + fn, size)
    if sc == "th":
        fn = "NotoSansThai-Bold.ttf" if weight not in ("Regular", "Medium") else "NotoSansThai-Regular.ttf"
        return ImageFont.truetype(NOTO_SYS + fn, size)
    if sc == "cjk":
        from fonts_locale import _load_cjk

        return _load_cjk(locale, size, weight)
    return _brand_var(family, size, weight)


def line_width(
    draw,
    text: str,
    locale: str,
    size: int,
    weight: str,
    family: str = "inter",
    *,
    logical: bool = True,
) -> float:
    vis = visual_text(text, locale) if logical else text
    return sum(draw.textlength(c, font=glyph_font(c, locale, size, weight, family)) for c in vis)


def draw_line(
    draw,
    text: str,
    locale: str,
    xy,
    *,
    size: int,
    weight: str = "Medium",
    family: str = "inter",
    fill=(255, 255, 255),
    anchor: str | None = None,
    logical: bool = True,
):
    """Draw one line; uses bidi visual order for Hebrew."""
    vis = visual_text(text, locale) if logical else text
    x, y = xy
    w = line_width(draw, vis, locale, size, weight, family)
    if anchor and anchor[0] == "r":
        x = x - w
    elif anchor == "mm" or (locale in RTL_LOCALES and anchor is None and xy == (x, y)):
        pass  # caller passes left x for centered block
    for ch in vis:
        f = glyph_font(ch, locale, size, weight, family)
        draw.text((x, y), ch, font=f, fill=fill)
        x += draw.textlength(ch, font=f)


def text_center(draw, cx, y, txt, locale, size, weight, fill, family: str = "inter", tracking: int = 0):
    vis = visual_text(txt, locale)
    if tracking != 0 and locale not in RTL_LOCALES:
        ws = [draw.textlength(c, font=glyph_font(c, locale, size, weight, family)) for c in vis]
        total = sum(ws) + tracking * (max(0, len(vis) - 1))
        x = cx - total / 2
        for c, wc in zip(vis, ws):
            draw_line(draw, c, locale, (x, y), size=size, weight=weight, family=family, fill=fill)
            x += wc + tracking
        return total
    w = line_width(draw, vis, locale, size, weight, family, logical=False)
    draw_line(
        draw,
        vis,
        locale,
        (cx - w / 2, y),
        size=size,
        weight=weight,
        family=family,
        fill=fill,
        logical=False,
    )
    return w