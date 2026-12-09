#!/usr/bin/env python3
"""Overlay localized strings on EN simulator screenshots (416×416)."""
from __future__ import annotations

import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(__file__))
from text_mixed import draw_line, line_width
from watch_text import REGIONS, SCREEN_IDS
from watch_text_locales import LOCALES, merged_watch_text

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SHOT = os.path.join(ROOT, "store-screenshots")
BASE_LANG = "en"


def screen_filename(screen_id: str) -> str:
    if screen_id.startswith("ask-"):
        return screen_id
    return screen_id


def fit_size(draw, text: str, locale: str, box_w: int, box_h: int, bold: bool, multiline: bool):
    weight = "SemiBold" if bold else "Medium"
    size = min(32, max(14, int(box_h * 0.42)))
    if multiline:
        size = min(size, 26)
    for _ in range(24):
        lines = text.split("\n") if multiline else [text]
        lh = size + 2
        total_h = lh * len(lines)
        max_w = max(line_width(draw, ln, locale, size, weight, "inter") for ln in lines) if lines else 0
        if max_w <= box_w and total_h <= box_h:
            return size, weight
        size -= 1
        if size < 9:
            return 9, weight
    return size, weight


def draw_block(draw, text: str, box, locale: str, bold: bool = False, color=(245, 245, 250)):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    multiline = "\n" in text
    size, weight = fit_size(draw, text, locale, w, h, bold, multiline)
    lines = text.split("\n") if multiline else [text]
    lh = size + 2
    total_h = lh * len(lines)
    y = y0 + max(0, (h - total_h) // 2)
    cx = (x0 + x1) / 2
    for line in lines:
        lw = line_width(draw, line, locale, size, weight, "inter")
        x = cx - lw / 2
        draw_line(draw, line, locale, (x, y), size=size, weight=weight, family="inter", fill=color)
        if bold and size >= 12:
            draw_line(draw, line, locale, (x + 1, y), size=size, weight=weight, family="inter", fill=color)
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