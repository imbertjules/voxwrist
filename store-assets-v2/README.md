# Voxwrist Ask — Connect IQ Store assets v2

Upload mapping (apps-developer.garmin.com → app → Edit):
- Cover Image (Web/Mobile) 500×500: voxwrist-ask-cover-500.png (163 KB), proposal E (faceless aurora orb, Jules's pick). Under 150 KB: voxwrist-ask-cover-500.jpg (24 KB).
- Hero Image (optional, 1440×720, max 2048 KB): voxwrist-ask-hero-1440x720-{locale}.png (+ .jpg). EN/FR plus 26 other locales (de, es, …).
- Device icons (optional, 128×128): proposal E, full-colour version and 64-colour version (MIP).
- Screen Images (1 to 5, each under 150 KB): voxwrist-ask-screenshot-{1..5}-*-{locale}.jpg.
- Contact sheet per locale: contact-sheet-{locale}.png (hero + 5 slides + sample watch PNGs).
- Simulator crops for listings and site: ../store-screenshots/ask-*-{locale}.png and notes21-*-{locale}.png.

Regenerate localized assets:

```bash
cd store-assets-v2/_build
python3 fetch_fonts.py   # once: Inter Tight, Inter, Sora, Noto Sans CJK (SC/TC/JP/KR)
pip install -r requirements.txt
python3 export_locales.py
```

Watch PNG text overlays: `localize_watch.py` (strings in `watch_text.py` + `watch_text_locales.py`). Hebrew uses `python-bidi`; script glyphs (Hebrew, Thai, CJK) use Noto fallbacks with Inter/Sora for Latin.

Palette: Aurore #5536E8 / #FF74B8 / #B68DFF, Lagon #0A5BD0 / #40F0D2 / #74E4FF, Braise #D42F55 / #FFB648 / #FF8E5E, ink #16112E.
Fonts: Inter Tight ExtraBold (headlines), Inter (body), Sora SemiBold (wordmark). All are OFL.
The watch frame is generic and drawn in code. It uses no Garmin marks.

App launcher icon = E (per-size PNGs in voxwrist-ask/resources*). In-app bot: unchanged. Jules keeps the original smiling Nova bot in its single theme colour (Aurore/Lagon/Braise).
