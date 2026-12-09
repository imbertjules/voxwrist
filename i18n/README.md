# Site i18n (pages statiques)

Locales dans `locales/<code>.json` (structure identique à `en.json`). Langues cibles listées dans `langs.json`.

Générer les pages et les fiches Store :

```bash
python3 i18n/build.py
```

Produit pour chaque langue :

- `/<code>/index.html`, `guide.html`, `privacy.html` (assets via `../`)
- `store-listing/<code>.md`

La racine du dépôt reste en français avec bloc anglais intégré ; les autres langues sont uniquement sous `/<code>/`. Lien « Français » dans chaque page locale vers la racine.