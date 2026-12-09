"""Locale-aware font paths (full Unicode coverage on Linux sandbox)."""

import os

NOTO = "/usr/share/fonts/truetype/noto/"
WQY = "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc"
DROID = "/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf"
INTER_TIGHT = NOTO + "NotoSans-Bold.ttf"
INTER = NOTO + "NotoSans-Regular.ttf"
SORA = NOTO + "NotoSans-Bold.ttf"

WATCH_FONTS = {
    "default": (NOTO + "NotoSans-Regular.ttf", NOTO + "NotoSans-Bold.ttf"),
    "ja": (WQY, WQY),
    "ko": (WQY, WQY),
    "zh-CN": (WQY, WQY),
    "zh-TW": (WQY, WQY),
    "th": (NOTO + "NotoSansThai-Regular.ttf", NOTO + "NotoSansThai-Bold.ttf"),
    "he": (NOTO + "NotoSansHebrew-Regular.ttf", NOTO + "NotoSansHebrew-Bold.ttf"),
    "el": (NOTO + "NotoSans-Regular.ttf", NOTO + "NotoSans-Bold.ttf"),
    "ru": (NOTO + "NotoSans-Regular.ttf", NOTO + "NotoSans-Bold.ttf"),
}

MARKETING_HEAD = INTER_TIGHT
MARKETING_BODY = INTER
MARKETING_WORD = SORA

RTL_LOCALES = {"he"}


def watch_font_paths(locale: str):
    return WATCH_FONTS.get(locale, WATCH_FONTS["default"])


def file_exists(p):
    return os.path.isfile(p)


def marketing_font(kind: str, locale: str, size: int, weight: str = "Bold"):
  from PIL import ImageFont

  if locale in ("ja", "ko", "zh-CN", "zh-TW"):
      path = WQY
  elif locale == "th":
      path = NOTO + "NotoSansThai-Bold.ttf" if weight != "Regular" else NOTO + "NotoSansThai-Regular.ttf"
  elif locale == "he":
      path = DROID if kind == "body" else NOTO + "NotoSansHebrew-Bold.ttf"
  elif weight in ("ExtraBold", "Bold", "SemiBold") and kind != "body":
      path = NOTO + "NotoSans-Bold.ttf"
  else:
      path = NOTO + "NotoSans-Regular.ttf"
  return ImageFont.truetype(path, size)