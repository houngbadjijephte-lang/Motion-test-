# GoBot × WeLovEya · revue

État au 16 déc. 2026 : dossier prêt, rien d'animé. Le son des scènes 3 à 8 est le beat de « Moyo Piano » (voix
retirée), monté sur ses mesures ; les scènes sont calées dessus. Il attend l'écoute de l'utilisateur. La bible attend la validation du client ; le storyboard vient ensuite
(une vraie image par scène, rendue depuis les compositions).

## Scènes et temps

Les temps vivent dans `music/score.json` (seule source) ; `tools/gen/film.py` les recopie dans `index.html`.

| # | Scène | Fond | Temps (s) | État |
| --- | --- | --- | --- | --- |
| 1 | `ouverture` | bleu nuit | 0 – 3,897 | calée sur le son WeLovEya (temps fort) |
| 2 | `artistes` | blanc | 3,897 – 14,24 | calée sur le son WeLovEya (dernière frappe) |
| 3 | `whatsapp` | bleu nuit | 14,24 – 18,488 | le beat démarre sur la dernière frappe WeLovEya ; 2 mesures |
| 4 | `commande` | blanc | 18,488 – 26,983 | 4 mesures ; la dernière est la mesure creuse du beat |
| 5 | `bracelet` | blanc | 26,983 – 33,354 | « Ton bracelet, livré. » sur la relance de 26,983 ; 3 mesures |
| 6 | `bip` | bleu nuit | 33,354 – 41,849 | mesure sans basses, puis le bip sur la relance de 35,478 |
| 7 | `pass` | blanc | 41,849 – 48,22 | 3 mesures |
| 8 | `fin` | bleu nuit | 48,22 – 60,0 | relance de 52,468 pour le numéro, dernière frappe du morceau à 58,839 |

Son des scènes 3 à 8 : le beat de « Moyo Piano » (Moyo SWRLD) à 113 BPM, un temps toutes les 0,53094 s et une
mesure toutes les 2,12376 s depuis 14,24 s. Ses mesures sont remontées (`mesures_source` de `music/score.json`) pour
que ses propres relances tombent sur les moments du film. Coupes sur les mesures.

## Construire

- `python3 tools/gen/film.py` écrit `index.html` et `compositions/*.html` à partir de `music/score.json` (temps et
  grilles) et de `tools/gen/kit.py` (plan, couleurs, coquille de scène, `tools/engine.js`). Une scène animée aura son
  générateur `tools/gen/<id>.py`, avec `build(s)` qui rend le CSS, le corps et le script. Jamais d'édition à la main.
- `python3 storyboard/build.py [--out dossier]` : une image par scène, prise dans les compositions à l'instant `at`
  de `storyboard/storyboard.json`, vers `bible/sb/fN.webp`.
- Voix retirée avec Demucs (venv à part, `pip install torch==2.6.0 torchaudio==2.6.0 demucs soundfile`) :
  `python -m demucs -n htdemucs_ft --two-stems vocals` ; le fichier `no_vocals.wav` devient
  `assets/song/moyo-piano-beat.wav`. Contrôle : repasser le beat dans `htdemucs` et mesurer la voix restante.
- `python3 music/montage.py assets/song/moyo-piano-beat.wav` : monte le son des scènes 3 à 8 selon le bloc
  `son_tendance` de `music/score.json` (mesures remontées, relances, fin, -14 LUFS, beat baissé sous la fin du son
  WeLovEya pour ne pas saturer) vers `assets/song/GoBot_son_tendance.wav`. Ces fichiers restent hors de git.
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
