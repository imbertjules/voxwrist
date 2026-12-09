#!/usr/bin/env python3
"""Download brand and CJK fonts into ./_fonts (committed to repo)."""
from __future__ import annotations

import os
import urllib.request
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")
os.makedirs(FONTS, exist_ok=True)

RAW = "https://github.com/google/fonts/raw/main/ofl"

# GitHub paths use bracket-encoding in URLs.
GITHUB_FILES = [
    ("intertight", "InterTight[wght].ttf", "InterTight-VariableFont_wght.ttf"),
    ("inter", "Inter[opsz,wght].ttf", "Inter-VariableFont_opsz,wght.ttf"),
    ("sora", "Sora[wght].ttf", "Sora-VariableFont_wght.ttf"),
    ("notosanssc", "NotoSansSC[wght].ttf", "NotoSansSC-wght.ttf"),
    ("notosanstc", "NotoSansTC[wght].ttf", "NotoSansTC-wght.ttf"),
    ("notosansjp", "NotoSansJP[wght].ttf", "NotoSansJP-wght.ttf"),
    ("notosanskr", "NotoSansKR[wght].ttf", "NotoSansKR-wght.ttf"),
]


def download(url: str, dest: str) -> None:
    if os.path.isfile(dest) and os.path.getsize(dest) > 50_000:
        return
    print("fetch", os.path.basename(dest), flush=True)
    req = urllib.request.Request(url, headers={"User-Agent": "voxwrist-store-assets/1.0"})
    with urllib.request.urlopen(req, timeout=240) as resp:
        data = resp.read()
    if len(data) < 50_000:
        raise IOError(f"download too small for {dest} ({len(data)} bytes)")
    with open(dest, "wb") as f:
        f.write(data)


def main():
    for sub, fname, dest_name in GITHUB_FILES:
        dest = os.path.join(FONTS, dest_name)
        url = f"{RAW}/{sub}/{quote(fname)}"
        download(url, dest)

    required = [d for _, _, d in GITHUB_FILES]
    missing = [r for r in required if not os.path.isfile(os.path.join(FONTS, r))]
    if missing:
        raise SystemExit(f"Missing fonts: {missing}")
    print("ok:", len(required), "font files in", FONTS)


if __name__ == "__main__":
    main()