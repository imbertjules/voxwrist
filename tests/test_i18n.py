"""Smoke checks for generated locale pages under /<lang>/."""
import json
import os
import sys
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
I18N = os.path.join(ROOT, "i18n")
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
        "meta", "param", "source", "track", "wbr"}
checks = []


def ck(label, cond):
    checks.append((label, bool(cond)))


class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True)
        s.stack, s.err = [], []

    def handle_starttag(s, t, a):
        if t not in VOID:
            s.stack.append(t)

    def handle_endtag(s, t):
        if t in VOID:
            return
        if s.stack and s.stack[-1] == t:
            s.stack.pop()
        elif t in s.stack:
            s.err.append(t)
            s.stack = s.stack[: len(s.stack) - 1 - s.stack[::-1].index(t)]
        else:
            s.err.append(t)


def balanced_html(path):
    p = P()
    with open(path, encoding="utf-8") as f:
        p.feed(f.read())
    return not p.err and not p.stack


with open(os.path.join(I18N, "langs.json"), encoding="utf-8") as f:
    langs = json.load(f)

for meta in langs:
    code = meta["code"]
    for page in ("index.html", "guide.html", "privacy.html"):
        rel = os.path.join(code, page)
        full = os.path.join(ROOT, rel)
        ck(f"{rel} exists", os.path.isfile(full))
        if os.path.isfile(full):
            ck(f"HTML balanced: {rel}", balanced_html(full))
    if meta.get("dir") == "rtl":
        idx = os.path.join(ROOT, code, "index.html")
        if os.path.isfile(idx):
            text = open(idx, encoding="utf-8").read()
            ck(f"{code} index has dir=rtl", 'dir="rtl"' in text)

    listing = os.path.join(ROOT, "store-listing", f"{code}.md")
    ck(f"store-listing/{code}.md exists", os.path.isfile(listing))

    loc_path = os.path.join(I18N, "locales", f"{code}.json")
    if os.path.isfile(loc_path):
        loc = json.load(open(loc_path, encoding="utf-8"))
        priv = loc.get("privacy", {})
        ck(f"{code} privacy has h2_garmin", isinstance(priv.get("h2_garmin"), str) and priv["h2_garmin"])
        bullets = priv.get("garmin_bullets")
        ck(f"{code} privacy has 6 garmin_bullets", isinstance(bullets, list) and len(bullets) == 6)
        page = os.path.join(ROOT, code, "privacy.html")
        if os.path.isfile(page) and isinstance(priv.get("h2_garmin"), str):
            html = open(page, encoding="utf-8").read()
            ck(f"{code}/privacy.html contains garmin heading", f"<h2>{priv['h2_garmin']}</h2>" in html)
            ck(f"{code}/privacy.html contains FitContributor", "FitContributor" in html)
            ck(f"{code}/privacy.html contains Matchday Football", "Matchday Football" in html)

ck("locale file for each lang", all(
    os.path.isfile(os.path.join(I18N, "locales", f"{meta['code']}.json"))
    for meta in langs
))

bad = [x for x in checks if not x[1]]
for label, ok in checks:
    if not ok:
        print("ECHEC :", label)
print("%d controles i18n, %d echec(s)" % (len(checks), len(bad)))
sys.exit(1 if bad else 0)