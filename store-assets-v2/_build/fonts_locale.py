"""Locale-aware marketing fonts: Inter/Sora brand + Noto Sans CJK."""
from __future__ import annotations

import os

from lib import font as brand_font
from bidi_layout import RTL_LOCALES

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")

CJK_LOCALES = frozenset({"zh-CN", "zh-TW", "ja", "ko"})
CJK_FILE = {
    "zh-CN": "NotoSansSC-wght.ttf",
    "zh-TW": "NotoSansTC-wght.ttf",
    "ja": "NotoSansJP-wght.ttf",
    "ko": "NotoSansKR-wght.ttf",
}

WATCH_INTER = (
    os.path.join(FONTS, "Inter-VariableFont_opsz,wght.ttf"),
    os.path.join(FONTS, "Inter-VariableFont_opsz,wght.ttf"),
)


def _cjk_weight(weight: str) -> int:
    if weight in ("ExtraBold", "Bold"):
        return 700
    if weight == "SemiBold":
        return 600
    return 500


def _load_cjk(locale: str, size: int, weight: str):
    from PIL import ImageFont

    path = os.path.join(FONTS, CJK_FILE[locale])
    f = ImageFont.truetype(path, size)
    try:
        f.set_variation_by_axes([_cjk_weight(weight)])
    except Exception:
        pass
    return f


def watch_font_paths(locale: str):
    if locale in CJK_LOCALES:
        p = os.path.join(FONTS, CJK_FILE[locale])
        return (p, p)
    return WATCH_INTER


def marketing_font(kind: str, locale: str, size: int, weight: str = "Bold"):
    if locale in CJK_LOCALES:
        return _load_cjk(locale, size, weight if kind != "head" else "ExtraBold")
    return brand_font(kind, size, weight)


__all__ = ["RTL_LOCALES", "marketing_font", "watch_font_paths", "CJK_LOCALES"]