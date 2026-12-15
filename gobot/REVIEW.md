# GoBot × WeLovEya · revue

État au 15 déc. 2026 : dossier prêt, rien d'animé. La bible attend la validation du client ; le storyboard vient
ensuite (une vraie image par scène, rendue depuis les compositions).

## Scènes et temps

Les temps vivent dans `music/score.json` (seule source) ; `tools/gen/film.py` les recopie dans `index.html`.

| # | Scène | Fond | Temps (s) | État |
| --- | --- | --- | --- | --- |
| 1 | `ouverture` | bleu nuit | 0 – 3,897 | calée sur le son WeLovEya (temps fort) |
| 2 | `artistes` | blanc | 3,897 – 14,24 | calée sur le son WeLovEya (dernière frappe) |
| 3 | `whatsapp` | bleu nuit | 14,24 – 19,0 | provisoire, à recaler sur le son tendance |
| 4 | `commande` | blanc | 19,0 – 27,0 | provisoire |
| 5 | `bracelet` | blanc | 27,0 – 35,0 | provisoire ; « Ton bracelet, livré. » sur une relance |
| 6 | `bip` | bleu nuit | 35,0 – 42,0 | provisoire ; le bip sur une relance |
| 7 | `pass` | blanc | 42,0 – 48,0 | provisoire |
| 8 | `fin` | bleu nuit | 48,0 – 60,0 | provisoire ; fin sur un temps fort vers 60 s |

## Construire

- `python3 tools/gen/film.py` écrit `index.html` et `compositions/*.html` à partir de `music/score.json` (temps et
  grilles) et de `tools/gen/kit.py` (plan, couleurs, coquille de scène, `tools/engine.js`). Une scène animée aura son
  générateur `tools/gen/<id>.py`, avec `build(s)` qui rend le CSS, le corps et le script. Jamais d'édition à la main.
- `python3 storyboard/build.py [--out dossier]` : une image par scène, prise dans les compositions à l'instant `at`
  de `storyboard/storyboard.json`, vers `bible/sb/fN.webp`.
- `python3 music/grille.py son.wav` : tempo, temps (frappes et kick), mesures, relances et pauses d'un son.
  Vérifié sur le son WeLovEya (116,02 BPM, temps sur 3,895 et 14,238 s, pause sur 13,204 s) et sur une piste de
  clics (kick retrouvé sur 1,000 s).
- `npm install` puis `node tools/bracelet/render.cjs [palette…]` : les bracelets en 3D (`tools/bracelet/bracelet.html`,
  three.js dans Chromium) vers `assets/bracelet/<palette>-<trois|standard|premium|vip>.png`, fond transparent.

## Raccords

Aucun pour l'instant. `ledger.json` arrive avec le film : un raccord par coupe (coupe franche, morph d'aplat ou
cut-the-curve), contrôlé par le seam gate.

## Contrôle

`verif.sh gobot`, 15 déc. : ok=true, aucune erreur. 8 avertissements attendus tant que rien n'est animé :
`dead_stretch` ×7 (rien ne bouge) et `first_frame_empty` ×1. Les 8 fonds vérifiés au pixel.

## Choix

- Poppins Medium et Bold (licence OFL), jeu latin, dans `assets/fonts/`.
- Visuels officiels des 6 artistes dans `assets/artistes/`, numérotés dans l'ordre du film (captures Instagram
  reçues le 15 déc.).
- Poppins ExtraBold (800) pour le « 2026 » des bracelets seulement.
- Bracelets : un seul modèle 3D, palette `original` (couleurs d'origine, validées le 15 déc.). Marque WeLovEya
  détourée de l'affiche du festival dans `assets/weloveya-marque.png`. Les palettes `soleil` et `pop` restent dans
  le code, sans rendus versionnés.
