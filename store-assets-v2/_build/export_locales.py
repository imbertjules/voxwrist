#!/usr/bin/env python3
"""Generate localized watch PNGs, marketing JPG/PNG, and contact sheets."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import hero_locale
import localize_watch
import shots_locale
from marketing_copy import MARKETING_LOCALES
from PIL import Image, ImageDraw

from fonts_locale import marketing_font

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(ROOT)
OUT = ROOT
SHOT = os.path.join(REPO, "store-screenshots")
NAMES = ["1-ask-voice", "2-daily-brief", "3-voice-reminders", "4-follow-up", "5-live-orb"]


def contact_sheet(locale: str):
    T = 400
    G = 28
    W = 5 * T + 6 * G
    y = 120
    cs = Image.new("RGB", (W, 2000), (14, 11, 32))
    d = ImageDraw.Draw(cs)
    title = f"Voxwrist Ask — Store assets ({locale})"
    f = marketing_font("head", locale, 40, "Bold")
    while d.textlength(title, font=f) > W - 2 * G and f.size > 20:
        f = marketing_font("head", locale, f.size - 2, "Bold")
    d.text((G, 36), title, font=f, fill=(255, 255, 255))
    lab = marketing_font("body", locale, 20, "Medium")
    hero = Image.open(os.path.join(OUT, f"voxwrist-ask-hero-1440x720-{locale}.png")).convert("RGB")
    cs.paste(hero.resize((720, 360), Image.LANCZOS), (G, y))
    d.text((G, y + 368), f"Hero 1440×720 — {locale}", font=lab, fill=(190, 188, 215))
    y += 360 + 70
    for i, n in enumerate(NAMES):
        im = Image.open(os.path.join(OUT, f"voxwrist-ask-screenshot-{n}-{locale}.jpg")).convert("RGB")
        xx = G + i * (T + G)
        cs.paste(im.resize((T, T), Image.LANCZOS), (xx, y))
        d.text((xx, y + T + 8), f"Screenshot {i + 1} — {locale}", font=lab, fill=(190, 188, 215))
    y += T + 70
    # watch simulator strip
    watch_ids = ["ask-1-home", "ask-4-answer", "notes21-1-ready", "notes21-3-sent"]
    for i, wid in enumerate(watch_ids):
        p = os.path.join(SHOT, f"{wid}-{locale}.png")
        im = Image.open(p).convert("RGB").resize((T, T), Image.LANCZOS)
        xx = G + i * (T + G)
        cs.paste(im, (xx, y))
        d.text((xx, y + T + 8), wid, font=lab, fill=(190, 188, 215))
    y += T + 50
    cs = cs.crop((0, 0, W, y))
    cs.save(os.path.join(OUT, f"contact-sheet-{locale}.png"), optimize=True)


def export_locale(locale: str):
    for i in range(5):
        im = shots_locale.make(locale, i)
        q, sz = shots_locale.save_small(im, os.path.join(OUT, f"voxwrist-ask-screenshot-{NAMES[i]}-{locale}.jpg"))
        print(" shot", locale, NAMES[i], q, sz)
    h = hero_locale.make(locale)
    h.save(os.path.join(OUT, f"voxwrist-ask-hero-1440x720-{locale}.png"), optimize=True)
    shots_locale.save_small(h, os.path.join(OUT, f"voxwrist-ask-hero-1440x720-{locale}.jpg"), limit=600 * 1024)
    contact_sheet(locale)


def main():
    targets = [x for x in MARKETING_LOCALES if x not in ("en", "fr")]
    if len(sys.argv) > 1:
        targets = sys.argv[1:]
    print("localizing watch screens…", flush=True)
    for loc in targets:
        print(" watch", loc, flush=True)
        localize_watch.write_locale(loc)
        localize_watch.write_followup(loc)
    print("marketing assets…", flush=True)
    for loc in targets:
        print(" export", loc, flush=True)
        export_locale(loc)
    print("done", len(targets))


if __name__ == "__main__":
    main()