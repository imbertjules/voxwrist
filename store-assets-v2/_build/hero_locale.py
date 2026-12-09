from lib import *
from watch2 import watch2
import os
from marketing_copy import HERO
from fonts_locale import marketing_font
from text_mixed import draw_line, line_width
from bidi_layout import RTL_LOCALES

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "store-screenshots")
HW, HH = 1440, 720


def wordmark(img, x, y, size=46, mark=True):
    d = ImageDraw.Draw(img)
    if mark:
        R = size * 0.48
        orb, _ = orb_layer((int(R * 2 + 8), int(R * 2 + 8)), R, R + 4, R + 4, pal="aurore", accent="lagon", ss=3, swirl=1.3)
        gl = Image.new("RGBA", (int(R * 6), int(R * 6)), (0, 0, 0, 0))
        gd = ImageDraw.Draw(gl)
        gd.ellipse((R * 1.5, R * 1.5, R * 4.5, R * 4.5), fill=(140, 90, 255, 110))
        gl = gl.filter(ImageFilter.GaussianBlur(R * 0.7))
        img.alpha_composite(gl, (int(x + R - R * 3), int(y + size * 0.62 - R * 3)))
        img.alpha_composite(orb, (int(x), int(y + size * 0.62 - R - 4)))
        x = x + R * 2 + size * 0.38
    f = marketing_font("word", "en", size, "SemiBold")
    lay = gradient_text(img.size, (x, y), "voxwrist", f, np.array([1, 1, 1]), hx("D9C8FF"), tracking=size * 0.02, angle=0)
    img.alpha_composite(lay)


def make(locale: str):
    a = PAL["aurore"]
    g = PAL["lagon"]
    b = PAL["braise"]
    img = to_img(
        background(
            HW,
            HH,
            [
                (1060, 380, 420, a[0], 0.55),
                (1250, 120, 300, a[1], 0.18),
                (820, 700, 320, g[0], 0.25),
                (0, 0, 500, a[0], 0.12),
                (1440, 720, 300, b[0], 0.10),
            ],
            base_top=hx("120C31"),
            base_bot=hx("07061A"),
            grain=0.006,
            seed=7,
        )
    ).convert("RGBA")
    cx, cy = 1060, 372
    x, y = grid(HW, HH)
    d = np.sqrt((x - cx) ** 2 + (y - cy) ** 2)
    ang = np.arctan2(y - cy, x - cx)
    rings = np.zeros((HH, HW))
    for rr, wd, am in [(330, 7, 0.30), (395, 6, 0.18), (460, 5, 0.10)]:
        rings += np.exp(-((d - rr) / wd) ** 2) * am * np.abs(np.cos(ang)) ** 1.5
    arr = np.asarray(img.convert("RGB")).astype(float) / 255
    rc = a[2] * 0.6 + g[2] * 0.4
    arr = 1 - (1 - arr) * (1 - np.clip(rings, 0, 1)[..., None] * rc)
    glow = np.exp(-(d / 300) ** 2) * 0.55
    arr = 1 - (1 - arr) * (1 - glow[..., None] * (a[0] * 0.6 + a[1] * 0.4))
    img = to_img(arr).convert("RGBA")
    scr = Image.open(os.path.join(SRC, f"ask-1-home-{locale}.png"))
    D = 470
    wt = watch2(scr, D, strap_up=1.0, strap_down=1.0)
    y0 = int(cy - D * (0.55 + 1.0))
    x0 = int(cx - wt.width / 2)
    sh = Image.new("RGBA", wt.size, (0, 0, 0, 0))
    sh.putalpha(wt.split()[3].point(lambda v: int(v * 0.6)))
    sh = sh.filter(ImageFilter.GaussianBlur(28))
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    lay.paste(sh, (x0, y0 + 24), sh)
    img.alpha_composite(lay)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    lay.paste(wt, (x0, y0), wt)
    img.alpha_composite(lay)
    L = 110
    wordmark(img, L, 170, size=44)
    d = ImageDraw.Draw(img)
    meta = HERO[locale]
    t1, t2, sub = meta["line1"], meta["line2"], meta["subtitle"]
    hsize = 78
    while max(line_width(d, t1, locale, hsize, "ExtraBold", "inter_tight"), line_width(d, t2, locale, hsize, "ExtraBold", "inter_tight")) > 620:
        hsize -= 2
    draw_line(d, t1, locale, (L, 270), size=hsize, weight="ExtraBold", family="inter_tight", fill=(255, 255, 255))
    y2 = 270 + int(hsize * 1.1)
    if locale in RTL_LOCALES or any(ord(c) > 0x0590 for c in t2):
        draw_line(d, t2, locale, (L, y2), size=hsize, weight="ExtraBold", family="inter_tight", fill=(255, 183, 218))
    else:
        fh = marketing_font("head", locale, hsize, "ExtraBold")
        lay = gradient_text(img.size, (L, y2), t2, fh, hx("FFB7DA"), hx("B68DFF"), angle=0)
        img.alpha_composite(lay)
    bsize = 25
    while line_width(d, sub, locale, bsize, "Medium", "inter") > 620:
        bsize -= 1
    draw_line(d, sub, locale, (L, 290 + int(hsize * 2.2) + 16), size=bsize, weight="Medium", family="inter", fill=(200, 198, 225))
    return img.convert("RGB")