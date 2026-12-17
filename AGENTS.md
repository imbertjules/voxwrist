# Site Voxwrist — guide pour les assistants de code

Site vitrine statique et documents Store de la marque Voxwrist (apps Garmin
Notes et Ask). Aucun build pour servir le site : HTML et CSS seulement. Les
pages par langue et les fiches Store sont générées par un script Python. Le
résumé est dans `README.md`, le détail des langues dans `i18n/README.md`.

## Où est quoi

| Chemin | Rôle |
|---|---|
| `index.html`, `guide.html`, `privacy.html` | pages sources à la racine, en français avec bloc anglais intégré |
| `confidentialite-applis.html` | politique de confidentialité des applications |
| `style.css` | feuille unique du site |
| `i18n/locales/<code>.json` | textes par langue, même structure que `en.json` |
| `i18n/langs.json` | liste des langues cibles |
| `i18n/build.py` | génère `/<code>/*.html` et `store-listing/<code>.md` |
| `<code>/` (`en/`, `de/`, `ja/`…) | pages générées par langue |
| `store-listing/` | textes de fiche Store par langue, générés |
| `store-assets-v2/` | visuels Store et leurs scripts (`_build/`), avec son `README.md` |
| `store-screenshots/`, `assets/` | captures simulateur, icônes 500×500 |
| `docs/` | textes des fiches FR/EN (`STORE_LISTING.md`), étapes de publication |
| `tests/` | contrôles en Python sur le contenu publié |
| `vercel.json` | réécriture de `/v1/*` vers le relais |

## Vérifier un changement

Aucune CI dans le dépôt. Les tests sont des scripts Python autonomes, qui
sortent en erreur si un contrôle échoue :

```bash
python3 tests/test_i18n.py
python3 tests/test_store_assets.py
python3 tests/test_t28_content.py
```

`python3 i18n/build.py` régénère d'abord les pages si les textes ont changé.
Les visuels Store se régénèrent depuis `store-assets-v2/_build/` (commandes
dans `store-assets-v2/README.md`).

## Règles du projet

- Les pages sous `/<code>/` et les fichiers de `store-listing/` sont générés :
  modifier `i18n/locales/<code>.json` (ou `build.py`) puis relancer
  `python3 i18n/build.py`, sans retoucher les sorties à la main.
- Toutes les locales gardent la structure de `en.json`.
- La racine reste en français ; les autres langues vivent seulement sous
  `/<code>/`, avec les ressources en `../`.
- Les blocs FR et EN des pages racine gardent la même structure.
- Aucun secret ni adresse e-mail personnelle dans le contenu publié, et la
  réécriture `/v1` de `vercel.json` reste intacte (`tests/test_t28_content.py`
  le contrôle).
- Documentation en français.
