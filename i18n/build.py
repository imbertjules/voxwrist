#!/usr/bin/env python3
"""Generate /<lang>/ site pages and store-listing/*.md from i18n/locales/*.json."""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
I18N = os.path.dirname(os.path.abspath(__file__))
LOCALES = os.path.join(I18N, "locales")


def load_langs():
    with open(os.path.join(I18N, "langs.json"), encoding="utf-8") as f:
        return json.load(f)


def load_locale(code):
    path = os.path.join(LOCALES, f"{code}.json")
    if not os.path.isfile(path):
        raise FileNotFoundError(f"missing locale: {path}")
    with open(path, encoding="utf-8") as f:
        return json.load(f)


SITE_SCRIPTS = """<script>
var _paq = window._paq = window._paq || [];
_paq.push(['disableCookies']);
_paq.push(['trackPageView']);
_paq.push(['enableLinkTracking']);
(function(){var u="https://matomo.idfluent.com/";_paq.push(['setTrackerUrl',u+'matomo.php']);_paq.push(['setSiteId','6']);var d=document,g=d.createElement('script'),s=d.getElementsByTagName('script')[0];g.async=true;g.src=u+'matomo.js';s.parentNode.insertBefore(g,s);})();
</script>
<script src="https://browser.sentry-cdn.com/11.28.0/bundle.tracing.min.js" crossorigin="anonymous"></script>
<script>
  if (window.Sentry) {
    Sentry.init({
      dsn: "https://5783e5d272544c0a82db33d4092a54d9@o4512617199697920.ingest.de.sentry.io/4512630861332560",
      environment: "production",
      release: "voxwrist-site@2026-12-20",
      tracesSampleRate: 0.1,
      ignoreErrors: ["ResizeObserver loop limit exceeded", "Non-Error promise rejection captured"],
    });
  }
</script>
"""


def ul_items(items):
    return "<ul class=\"steps\">" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def render_guide_section(sec):
    out = ["<section>"]
    out.append(f"<h2>{sec['h2']}</h2>")
    paras = sec.get("paragraphs", [])
    bullets = sec.get("bullets")
    after = sec.get("bullets_after", len(paras))
    for i, p in enumerate(paras):
        if p:
            out.append(f"<p>{p}</p>")
        if bullets and i + 1 == after:
            out.append(ul_items(bullets))
    if bullets and after == 0:
        out.append(ul_items(bullets))
    out.append("</section>")
    return "".join(out)


def build_index(loc, meta, assets="../"):
    idx = loc["index"]
    s = meta["shots"]
    css = f"{assets}style.css"
    switch = f'<a class="lang" href="{assets}index.html">{idx["lang_switch"]}</a>'
    ask_shots = (
        f'<img src="{assets}store-screenshots/ask-1-home-{s}.png" alt="{idx["ask_img1_alt"]}">'
        f'<img src="{assets}store-screenshots/ask-2-brief-{s}.png" alt="{idx["ask_img2_alt"]}">'
        f'<img src="{assets}store-screenshots/ask-4-answer-{s}.png" alt="{idx["ask_img3_alt"]}">'
    )
    notes_shots = (
        f'<img src="{assets}store-screenshots/notes21-1-ready-{s}.png" alt="{idx["notes_img1_alt"]}">'
        f'<img src="{assets}store-screenshots/notes21-2-recording-{s}.png" alt="{idx["notes_img2_alt"]}">'
        f'<img src="{assets}store-screenshots/notes21-3-sent-{s}.png" alt="{idx["notes_img3_alt"]}">'
    )
    ask_li = "".join(f"<li>{x}</li>" for x in idx["ask_bullets"])
    notes_li = "".join(f"<li>{x}</li>" for x in idx["notes_bullets"])
    install_li = "".join(f"<li>{x}</li>" for x in idx["install_steps"])
    dir_attr = f' dir="{meta["dir"]}"' if meta.get("dir") == "rtl" else ""
    return f"""<!doctype html><html lang="{meta['html']}"{dir_attr}><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{idx['title']}</title>
<meta name="description" content="{idx['meta_description']}">
<link rel="stylesheet" href="{css}">{SITE_SCRIPTS}</head><body><main>
{switch}
<section class="hero"><h1>Voxwrist</h1><p class="dim">{idx['hero_tagline']}</p></section>

<h2><img class="logo-s" src="{assets}assets/icon-ask-500.png" alt=""> {idx['ask_title']}</h2>
<div class="shots">{ask_shots}</div>
<ul class="steps">{ask_li}</ul>
<p><a href="guide.html">{idx['ask_guide_prefix']}</a> {idx['ask_guide_suffix']}</p>

<h2><img class="logo-s" src="{assets}assets/icon-notes-500.png" alt=""> {idx['notes_title']}</h2>
<div class="shots">{notes_shots}</div>
<ul class="steps">{notes_li}</ul>

<h2>{idx['install_title']}</h2><ol class="steps">{install_li}</ol>
<p>{idx['compat']}</p>
<p><a href="privacy.html">{idx['privacy_link']}</a> {idx['privacy_suffix']}</p>
<p>{idx['contact']} : <a href="mailto:contact@julesimbert.com">contact@julesimbert.com</a></p>
<footer>{idx['footer']}</footer>
</main></body></html>
"""


def build_guide(loc, meta, assets="../"):
    g = loc["guide"]
    dir_attr = f' dir="{meta["dir"]}"' if meta.get("dir") == "rtl" else ""
    body_secs = g["sections"][:-1] if len(g["sections"]) > 1 else g["sections"]
    sections = "".join(render_guide_section(s) for s in body_secs)
    s8 = g["sections"][-1]["h2"] if g["sections"] else ""
    s8_block = f"""<section>
<h2>{s8}</h2>
<h3>{g['s8_h3_volume']}</h3>
{ul_items(g['s8_volume_bullets'])}
<h3>{g['s8_h3_keys']}</h3>
{ul_items(g['s8_keys_bullets'])}
<h3>{g['s8_h3_url']}</h3>
{ul_items(g['s8_url_bullets'])}
</section>"""
    switch = f'<a class="lang" href="{assets}guide.html">{g["lang_switch"]}</a>'
    return f"""<!doctype html><html lang="{meta['html']}"{dir_attr}><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{g['title']}</title>
<meta name="description" content="{g['meta_description']}">
<link rel="stylesheet" href="{assets}style.css">{SITE_SCRIPTS}</head><body><main>
{switch}
<h1>{g['h1']}</h1>
<p class="dim">{g['subtitle']}</p>
{sections}
{s8_block}
<p><a href="index.html">{g['back_home']}</a> · <a href="privacy.html">{g['privacy']}</a></p>
<footer>{g['footer']}</footer>
</main></body></html>
"""


# Noms des cadrans publiés (fiches Store, ordre d'affichage de docs/ETAT-STORE.md côté
# garmin-central). Noms propres, non traduits : insérés dans la puce « Cadrans ».
GARMIN_FACES = [
    "Carbon Gears Watch Face",
    "Particle Seconds Watch Face",
    "Radar Sweep Watch Face",
    "Aurora Watch Face — Progress Rings",
    "Big Digits Watch Face — Huge Time",
    "Black & Gold Luxury Analog Watch Face",
    "Camo Field: Camouflage Tactical Watch Face",
    "Dual Time Zone Watch Face — World Time",
    "Editorial Serif Watch Face",
    "Egg Pan Watch Face — Steps Cook an Egg",
    "Fishing Watch Face — Pike & Sun Peak",
    "Flex Customizable Watch Face",
    "Four Rings Data Watch Face",
    "Matchday Football & Soccer Watch Face",
    "Memphis Style Watch Face",
    "Metrics Grid Data Watch Face",
    "Monolith — Bold Minimal Watch Face",
    "Neon Bay — Synthwave Sunset Watch Face",
    "Night Instrument Analog Watch Face",
    "Pastel Colour-Block Watch Face",
    "Pike Bezel: AMOLED Fishing Watch Face",
    "Pixel Arcade Watch Face",
    "Reticle: Tactical Data Watch Face",
    "Roman Numeral Blue Watch Face",
    "Solar Arc Watch Face",
    "LCD Retro — 80s Digital Watch Face",
    "Synthwave Watch Face — Neon Sun",
    "Tourbillon Watch Face — Emerald",
    "Voxwrist Violet — Purple Watch Face",
    "Y2K Neon Watch Face",
    "Crystal Gem Watch Face",
    "ECG Trace Watch Face",
    "Liquid Gradient Watch Face",
    "Lowpoly Mountain Watch Face",
]


def build_privacy(loc, meta, assets="../"):
    p = loc["privacy"]
    garmin = ""
    if p.get("h2_garmin"):
        faces = ", ".join(GARMIN_FACES)
        garmin_li = "".join(
            f"<li>{x.replace('{faces}', faces)}</li>" for x in p["garmin_bullets"]
        )
        garmin = f'<h2>{p["h2_garmin"]}</h2>\n<ul>\n{garmin_li}\n</ul>\n'
    wearos = ""
    if p.get("h2_wearos"):
        wearos_li = "".join(f"<li>{x}</li>" for x in p["wearos_bullets"])
        wearos = f'<h2>{p["h2_wearos"]}</h2>\n<ul>\n{wearos_li}\n</ul>\n'
    dir_attr = f' dir="{meta["dir"]}"' if meta.get("dir") == "rtl" else ""
    switch = f'<a class="lang" href="{assets}privacy.html">{p["lang_switch"]}</a>'
    notes_li = "".join(f"<li>{x}</li>" for x in p["notes_bullets"])
    ask_li = "".join(f"<li>{x}</li>" for x in p["ask_bullets"])
    common_li = "".join(f"<li>{x}</li>" for x in p["common_bullets"])
    return f"""<!doctype html><html lang="{meta['html']}"{dir_attr}><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{p['title']}</title><link rel="stylesheet" href="{assets}style.css">{SITE_SCRIPTS}</head><body><main>
{switch}
<h1>{p['h1']}</h1><p class="dim">{p['version_line']}</p>
<h2>{p['h2_principles']}</h2>
<p>{p['principles_p']}</p>
<h2>{p['h2_site']}</h2>
<p>{p['site_p']}</p>
<h2>{p['h2_notes']}</h2>
<ul>
{notes_li}
</ul>
<h2>{p['h2_ask']}</h2>
<ul>
{ask_li}
</ul>
<h2>{p['h2_common']}</h2>
<ul>
{common_li}
</ul>
{garmin}{wearos}<h2>{p['h2_choices']}</h2><p>{p['choices_p']}</p>
</main></body></html>
"""


def build_store_listing(code, loc):
    st = loc["store"]
    return (
        f"# Connect IQ Store listing ({code})\n\n"
        f"## {st['notes_title']}\n\n"
        f"**Short description**\n\n{st['notes_short']}\n\n"
        f"**Long description**\n\n{st['notes_long']}\n\n"
        f"## {st['ask_title']}\n\n"
        f"**Short description**\n\n{st['ask_short']}\n\n"
        f"**Long description**\n\n{st['ask_long']}\n"
    )


def main():
    langs = load_langs()
    missing = []
    for meta in langs:
        code = meta["code"]
        try:
            loc = load_locale(code)
        except FileNotFoundError:
            missing.append(code)
            continue
        out_dir = os.path.join(ROOT, code)
        os.makedirs(out_dir, exist_ok=True)
        for name, content in (
            ("index.html", build_index(loc, meta)),
            ("guide.html", build_guide(loc, meta)),
            ("privacy.html", build_privacy(loc, meta)),
        ):
            with open(os.path.join(out_dir, name), "w", encoding="utf-8") as f:
                f.write(content)
        store_dir = os.path.join(ROOT, "store-listing")
        os.makedirs(store_dir, exist_ok=True)
        with open(os.path.join(store_dir, f"{code}.md"), "w", encoding="utf-8") as f:
            f.write(build_store_listing(code, loc))
    if missing:
        print("Missing locales:", ", ".join(missing), file=sys.stderr)
        return 1
    print(f"Built {len(langs)} languages")
    return 0


if __name__ == "__main__":
    sys.exit(main())