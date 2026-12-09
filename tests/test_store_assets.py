"""Verify localized store visuals exist for each site locale."""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
I18N = os.path.join(ROOT, "i18n")
ASK_NAMES = [
    "1-ask-voice",
    "2-daily-brief",
    "3-voice-reminders",
    "4-follow-up",
    "5-live-orb",
]
WATCH_CORE = [
    "ask-1-home",
    "ask-2-brief",
    "ask-3-listen",
    "ask-4-answer",
    "ask-5-reminder",
    "ask-6-think",
    "ask-7-reminders",
    "notes21-1-ready",
    "notes21-2-recording",
    "notes21-3-sent",
    "notes21-4-missing-email",
]
checks = []


def ck(label, cond):
    checks.append((label, bool(cond)))


with open(os.path.join(I18N, "langs.json"), encoding="utf-8") as f:
    langs = json.load(f)

for meta in langs:
    loc = meta["code"]
    if loc in ("en", "fr"):
        continue
    for n in ASK_NAMES:
        p = os.path.join(ROOT, "store-assets-v2", f"voxwrist-ask-screenshot-{n}-{loc}.jpg")
        ck(f"marketing jpg {loc} {n}", os.path.isfile(p) and os.path.getsize(p) < 155000)
    hp = os.path.join(ROOT, "store-assets-v2", f"voxwrist-ask-hero-1440x720-{loc}.png")
    ck(f"hero png {loc}", os.path.isfile(hp))
    ck(f"contact sheet {loc}", os.path.isfile(os.path.join(ROOT, "store-assets-v2", f"contact-sheet-{loc}.png")))
    for w in WATCH_CORE:
        wp = os.path.join(ROOT, "store-screenshots", f"{w}-{loc}.png")
        ck(f"watch png {loc} {w}", os.path.isfile(wp))

bad = [x for x in checks if not x[1]]
for label, ok in checks:
    if not ok:
        print("ECHEC :", label)
print("%d store asset checks, %d echec(s)" % (len(checks), len(bad)))
sys.exit(1 if bad else 0)