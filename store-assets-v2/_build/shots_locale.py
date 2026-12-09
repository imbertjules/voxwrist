from lib import *
from watch2 import watch2
import os, io
from marketing_copy import SHOTS, ORB_LABELS
from fonts_locale import marketing_font, RTL_LOCALES
from text_mixed import text_center as text_center_locale, line_width, draw_line

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "store-screenshots")
BUILD = os.path.dirname(__file__)
W = 1000

SLIDE_KEYS = ["4-answer", "2-brief", "5-reminder", "followup", "orb"]
SLIDEPAL = ["aurore", "braise", "lagon", "aurore", "lagon"]


def scr(name, locale):
    if name == "followup":
        return Image.open(os.path.join(BUILD, f"scr-followup-{locale}.png"))
    return Image.open(os.path.join(SRC, f"ask-{name}-{locale}.png"))


def bg_for(pal, seed):
    p = PAL[pal]
    a = PAL["aurore"]
    return background(
        W,
        W,
        [
            (W * 0.5, W * 0.70, W * 0.40, a[0], 0.30),
            (W * 0.5, W * 0.72, W * 0.30, p[0], 0.12),
            (W * 0.92, W * 0.18, W * 0.35, p[1], 0.10),
            (W * 0.0, W * 1.0, W * 0.45, a[0], 0.22),
            (W * 0.0, W * 0.0, W * 0.40, a[0], 0.14),
        ],
        base_top=hx("130D33"),
        base_bot=hx("07061A"),
        grain=0.006,
        seed=seed,
    )


def place_watch(img, screen, D, cx, cy, dim=0.0):
    wt = watch2(screen, D, strap_up=1.5, strap_down=1.4)
    if dim > 0:
        dark = Image.new("RGBA", wt.size, (8, 6, 22, int(255 * dim)))
        m = wt.split()[3]
        dl = Image.new("RGBA", wt.size, (0, 0, 0, 0))
        dl.paste(dark, (0, 0), m)
        wt.alpha_composite(dl)
    sh = Image.new("RGBA", wt.size, (0, 0, 0, 0))
    a = wt.split()[3].point(lambda v: int(v * 0.6))
    sh.putalpha(a)
    sh = sh.filter(ImageFilter.GaussianBlur(D * 0.06))
    x0 = int(cx - wt.width / 2)
    y0 = int(cy - D * (0.55 + 1.5))
    tmp = Image.new("RGBA", img.size, (0, 0, 0, 0))
    tmp.paste(sh, (x0, y0 + int(D * 0.05)), sh)
    img.alpha_composite(tmp)
    tmp = Image.new("RGBA", img.size, (0, 0, 0, 0))
    tmp.paste(wt, (x0, y0), wt)
    img.alpha_composite(tmp)


def halo(img, cx, cy, r, pal, amt=0.8):
    x, y = grid(W, W)
    p = PAL[pal]
    g = np.exp(-((x - cx) ** 2 + (y - cy) ** 2) / (r * r)) * amt
    arr = np.asarray(img.convert("RGB")).astype(float) / 255
    c = p[0] * 0.6 + p[1] * 0.4
    arr = 1 - (1 - arr) * (1 - g[..., None] * c)
    return to_img(arr).convert("RGBA")


def header(img, locale, eyebrow, head, sub, pal, top=64):
    d = ImageDraw.Draw(img)
    p = PAL[pal]
    acc = tuple(int(v * 255) for v in (p[1] * 0.6 + np.array([1, 1, 1]) * 0.4))
    track = 3 if locale not in (*RTL_LOCALES, "ja", "ko", "zh-CN", "zh-TW", "th") else 0
    text_center_locale(d, W / 2, top, eyebrow, locale, 22, "SemiBold", acc, family="inter", tracking=track)
    hsize = 70
    for line in head.split("\n"):
        while line_width(d, line, locale, hsize, "ExtraBold", "inter_tight") > W - 90:
            hsize -= 2
    y = top + 44
    for line in head.split("\n"):
        text_center_locale(d, W / 2, y, line, locale, hsize, "ExtraBold", (255, 255, 255), family="inter_tight")
        y += int(hsize * 1.08)
    bsize = 29
    while line_width(d, sub, locale, bsize, "Medium", "inter") > W - 110:
        bsize -= 1
    text_center_locale(d, W / 2, y + 16, sub, locale, bsize, "Medium", (206, 204, 228), family="inter")
    return y + 16 + bsize


def save_small(img, path, limit=148000):
    rgb = img.convert("RGB")
    for q in (92, 90, 88, 86, 84, 82, 80, 78, 75, 72, 70):
        b = io.BytesIO()
        rgb.save(b, "JPEG", quality=q, optimize=True, progressive=True, subsampling=0 if q >= 86 else 2)
        if b.tell() < limit:
            break
    open(path, "wb").write(b.getvalue())
    return q, b.tell()


def pill(img, cx, cy, txt, locale, pal):
    d = ImageDraw.Draw(img)
    tw = line_width(d, txt, locale, 24, "SemiBold", "inter")
    w = tw + 56
    h = 44
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), radius=h / 2, fill=(255, 255, 255, 30), outline=(255, 255, 255, 60), width=1)
    c = tuple(int(v * 255) for v in PAL[pal][1])
    ld.ellipse((cx - w / 2 + 18, cy - 5, cx - w / 2 + 28, cy + 5), fill=c + (255,))
    img.alpha_composite(lay)
    draw_line(d, txt, locale, (cx - w / 2 + 38, cy - h / 2 + 8), size=24, weight="SemiBold", family="inter", fill=(240, 240, 250))


def make(locale: str, i: int):
    slide = SHOTS[locale][i]
    eb, head, sub = slide["eyebrow"], slide["headline"], slide["body"]
    key = SLIDE_KEYS[i]
    pal = "braise" if locale == "en" else "aurore"
    sp = SLIDEPAL[i]
    img = to_img(bg_for(sp, i + 1)).convert("RGBA")
    if key == "orb":
        img = halo(img, W / 2, 690, 320, "aurore", 0.38)
        place_watch(img, scr("6-think", locale), 320, W / 2 - 290, 700, dim=0.30)
        place_watch(img, scr("4-answer", locale), 320, W / 2 + 290, 700, dim=0.30)
        place_watch(img, scr("3-listen", locale), 460, W / 2, 680)
        header(img, locale, eb, head, sub, sp)
        labs = ORB_LABELS[locale]
        pill(img, W / 2 - 290, 905, labs[0], locale, "aurore" if pal != "aurore" else "lagon")
        pill(img, W / 2, 950, labs[1], locale, pal)
        pill(img, W / 2 + 290, 905, labs[2], locale, "lagon")
        return img
    img = halo(img, W / 2, 680, 330, sp, 0.42)
    place_watch(img, scr(key, locale), 540, W / 2, 668)
    header(img, locale, eb, head, sub, sp)
    return img