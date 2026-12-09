#!/usr/bin/env python3
"""Overlay localized strings on EN simulator screenshots (416×416)."""
from __future__ import annotations

import os
import re
import sys

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(__file__))
from fonts_locale import RTL_LOCALES, watch_font_paths
from watch_text import REGIONS, SCREEN_IDS
from watch_text_locales import LOCALES, merged_watch_text

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SHOT = os.path.join(ROOT, "store-screenshots")
BASE_LANG = "en"


def screen_filename(screen_id: str) -> str:
    if screen_id.startswith("ask-"):
        return screen_id
    return screen_id


LATIN = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
LATIN_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"


def load_font(locale: str, size: int, bold: bool = False, script: str = "auto"):
    if script == "latin":
        return ImageFont.truetype(LATIN_BOLD if bold else LATIN, size)
    reg, bld = watch_font_paths(locale)
    path = bld if bold else reg
    return ImageFont.truetype(path, size)


def is_hebrew(ch: str) -> bool:
    o = ord(ch)
    return 0x0590 <= o <= 0x05FF or o == 0x05F4


def tokenize_mixed(text: str):
    tokens = []
    i = 0
    while i < len(text):
        c = text[i]
        if c.isspace():
            tokens.append(c)
            i += 1
            continue
        if is_hebrew(c):
            j = i
            while j < len(text) and (is_hebrew(text[j]) or text[j] == "־"):
                j += 1
            tokens.append(text[i:j])
            i = j
            continue
        j = i
        while j < len(text) and not text[j].isspace() and not is_hebrew(text[j]):
            j += 1
        tokens.append(text[i:j])
        i = j
    return tokens


def font_for_token(tok: str, locale: str, size: int, bold: bool):
    if any(is_hebrew(c) for c in tok):
        return load_font(locale, size, bold=bold)
    return load_font(locale, size, bold=bold, script="latin")


def fit_font(draw, text: str, locale: str, box_w: int, box_h: int, bold: bool, multiline: bool):
    size = min(32, max(14, int(box_h * 0.42)))
    if multiline:
        size = min(size, 26)
    for _ in range(24):
        f = load_font(locale, size, bold=bold)
        if multiline:
            lines = text.split("\n")
            lh = size + 2
            total_h = lh * len(lines)
            max_w = max(draw.textlength(ln, font=f) for ln in lines) if lines else 0
        else:
            total_h, max_w = size + 4, draw.textlength(text, font=f)
        if max_w <= box_w and total_h <= box_h:
            return f, size
        size -= 1
        if size < 9:
            return load_font(locale, 9, bold=bold), 9
    return f, size


def draw_block(draw, text: str, box, locale: str, bold: bool = False, color=(245, 245, 250)):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    multiline = "\n" in text
    if locale in RTL_LOCALES:
        lines = text.split("\n") if multiline else [text]
        size = min(28, max(12, int(h * 0.38 / max(1, len(lines)))))
        lh = size + 2
        y = y0 + max(0, (h - lh * len(lines)) // 2)
        for line in lines:
            tokens = tokenize_mixed(line)
            visual = list(reversed([t for t in tokens if t != " "]))
            x = x1 - 2
            for tok in visual:
                if tok == " ":
                    x -= max(3, size // 4)
                    continue
                f = font_for_token(tok, locale, size, bold)
                tw = draw.textlength(tok, font=f)
                x -= tw
                draw.text((x, y), tok, font=f, fill=color)
                x -= max(2, size // 5)
            y += lh
        return

    f, size = fit_font(draw, text, locale, w, h, bold, multiline)
    lines = text.split("\n") if multiline else [text]
    lh = size + 2
    total_h = lh * len(lines)
    y = y0 + max(0, (h - total_h) // 2)

    for line in lines:
        tw = draw.textlength(line, font=f)
        x = x0 + max(0, (w - tw) // 2)
        draw.text((x, y), line, font=f, fill=color)
        if bold and size >= 12:
            draw.text((x + 1, y), line, font=f, fill=color)
        y += lh


def localize_screen(locale: str, screen_id: str) -> Image.Image:
    fn = f"{screen_filename(screen_id)}-{BASE_LANG}.png"
    path = os.path.join(SHOT, fn)
    img = Image.open(path).convert("RGBA")
    w, h = img.size
    strings = merged_watch_text(locale).get(screen_id)
    if not strings:
        raise KeyError(screen_id)
    regions = REGIONS[screen_id]
    draw = ImageDraw.Draw(img)

    for key, text in strings.items():
        if key not in regions or not text:
            continue
        rx = regions[key]
        x0, y0, x1, y1 = int(rx[0] * w), int(rx[1] * h), int(rx[2] * w), int(rx[3] * h)
        pad = 2
        box = (x0 - pad, y0 - pad, x1 + pad, y1 + pad)
        draw.rectangle(box, fill=(0, 0, 0, 255))
        bold = key in ("title", "header", "status", "action", "action_primary", "query")
        if key == "body":
            color = (210, 210, 220)
        elif key == "chip":
            color = (255, 200, 140)
        else:
            color = (245, 245, 250)
        draw_block(draw, text, box, locale, bold=bold, color=color)
    return img


def write_locale(locale: str):
    for sid in SCREEN_IDS:
        out = os.path.join(SHOT, f"{screen_filename(sid)}-{locale}.png")
        localize_screen(locale, sid).save(out, optimize=True)


def write_followup(locale: str):
    """Composite slide uses ask-4-answer styled as follow-up context."""
    src = localize_screen(locale, "ask-4-answer")
    build = os.path.dirname(__file__)
    out = os.path.join(build, f"scr-followup-{locale}.png")
    src.save(out, optimize=True)


def main():
    targets = LOCALES if len(sys.argv) < 2 else sys.argv[1:]
    for loc in targets:
        print("watch", loc, flush=True)
        write_locale(loc)
        write_followup(loc)
    print("done", len(targets), "locales")


if __name__ == "__main__":
    main()