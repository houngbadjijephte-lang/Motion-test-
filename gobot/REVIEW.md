# GoBot × WeLovEya · revue

État au 16 déc. 2026 : les 8 scènes sont posées (mise en page, textes et apparitions sur le beat), sans le mouvement
fin. Storyboard fait : une vraie image par scène, rendue depuis les compositions, dans la bible avec ses pastilles et
ses temps, plus trois options pour la scène 5 (a recommandée). Il attend la validation, comme la bible. Le son du film
est tout le beat de « Moyo Piano » (voix retirée), tel quel de 0 s, coupé à 60 s pile ; son validé le 16 déc.

## Scènes et temps

Les temps vivent dans `music/score.json` (seule source) ; `tools/gen/film.py` les recopie dans `index.html`.

| # | Scène | Fond | Temps (s) | État |
| --- | --- | --- | --- | --- |
| 1 | `ouverture` | bleu nuit | 0 – 4,191 | la musique part dès 0 ; coupe sur la mesure 1 |
| 2 | `artistes` | blanc | 4,191 – 14,81 | un artiste tous les 3 temps dès 4,191 ; Niska 2 temps, puis « Et ce n'est pas fini. » à 13,217, tenu 3 temps ; 5 mesures |
| 3 | `whatsapp` | bleu nuit | 14,81 – 19,057 | 2 mesures |
| 4 | `commande` | blanc | 19,057 – 27,552 | une bulle par mesure (9, 10), la coche sur la 11 ; 4 mesures |
| 5 | `bracelet` | blanc | 27,552 – 33,923 | « Pas un ticket. » barré sur 30,207, puis « Ton bracelet, livré. » sur la relance de 31,803 ; 3 mesures ; `GOBOT_F5=a|b|c` |
| 6 | `bip` | bleu nuit | 33,923 – 42,418 | mesure sans basses, puis le bip sur la relance de 36,047 ; 4 mesures |
| 7 | `pass` | blanc | 42,418 – 48,79 | un bracelet par temps (76 à 78), le titre sur la mesure 20 ; 3 mesures |
| 8 | `fin` | bleu nuit | 48,79 – 60,0 | mesure sans basses, puis le numéro sur la relance de 53,037 ; le beat s’arrête sur sa dernière grosse frappe (59,409), silence dès 59,93 |

Son du film : tout le beat de « Moyo Piano » (Moyo SWRLD), voix retirée, de 0 s à sa fin, sans montage : 113 BPM, un
temps toutes les 0,53094 s, une mesure toutes les 2,12376 s, la mesure 0 sur 2,067 s (la musique démarre dès 0 dans
la mesure -1). Film coupé à 60 s pile (décision de l’utilisateur : pas de bruit à la fin) : la dernière grosse frappe
(59,409) s’éteint vite, silence dès 59,93 ; la basse seule (59,94) et le dernier accord (60,35) de la source sont
laissés dehors (`fin` « frappe » dans `music/score.json`).
Coupes sur les mesures. Le son WeLovEya (`assets/son/`) n'est plus utilisé.
La musique est en fond, sous la voix off : `data-volume` 0,25 (-12 dB), soit le beat vers -26 LUFS sous une voix à
-14 LUFS, au même niveau tout du long. La voix off (bloc `voix` de `music/score.json`) passe devant, sur la piste 3 ;
elle attend le fichier de l'utilisateur. Au rendu final : mesurer le mélange (-14 LUFS, crête sous -1 dBTP).

## Mise en page

- Tout texte et tout élément clé tient dans la zone sûre commune TikTok, Reels et Shorts : de 120 à 888 px en largeur
  (780 px sous y 840), de 288 à 1248 px en hauteur. `kit.BOX_L`, `BOX_R`, `CX` (504 px, le centre de la boîte et non
  de l'image) ; `kit.words()` centre une ligne dans la boîte.
- Deux tailles de texte : `titre` (Bold 110) et `texte` (Medium 52). Couleur du texte selon le fond, dans `kit.shell`.
- Les apparitions passent par `show(el, t, t0, t1, kind)` de `tools/engine.js` (fade, slide, zoom, droite, gauche,
  cut) ; les instants par `tb(k)` (temps k du beat) et `tm(m)` (mesure m), en temps de scène.

## Construire

- `python3 tools/gen/film.py` écrit `index.html` et `compositions/*.html` à partir de `music/score.json` (temps et
  grilles) et de `tools/gen/kit.py` (plan, couleurs, coquille de scène, `tools/engine.js`). Une scène animée aura son
  générateur `tools/gen/<id>.py`, avec `build(s)` qui rend le CSS, le corps et le script. Jamais d'édition à la main.
- `python3 storyboard/build.py [--out dossier]` : une image par scène, prise dans les compositions à l'instant `at`
  de `storyboard/storyboard.json`, vers `bible/sb/fN.webp` ; puis les `options` d'un plan (scène 5 : `GOBOT_F5=b|c`,
  compositions régénérées puis remises en a) ; puis la ligne `const SB=` de la bible (pastilles `marks` en % de
  l'image, `events` en temps du film, 0 = la caméra). Pastilles dans la marge gauche (0 à 11 % : hors zone sûre, donc
  libre) quand c'est possible.
- Voix retirée avec Demucs (venv à part, `pip install torch==2.6.0 torchaudio==2.6.0 demucs soundfile`) :
  `python -m demucs -n htdemucs_ft --two-stems vocals` ; le fichier `no_vocals.wav` devient
  `assets/song/moyo-piano-beat.wav`. Contrôle : repasser le beat dans `htdemucs` et mesurer la voix restante.
- `python3 music/montage.py assets/song/moyo-piano-beat.wav` : la bande son selon le bloc `bande_son` de
  `music/score.json` : le beat tel quel de 0 à `fin_s`, mis à -14 LUFS (limiteur suréchantillonné, crête sous
  -1 dBTP, sans décalage) vers `assets/song/GoBot_bande_son.wav`. Ces fichiers restent hors de git.
- `python3 music/grille.py son.wav` : tempo, temps (frappes et kick), mesures, relances et pauses d'un son.
  Vérifié sur le son WeLovEya (116,02 BPM, temps sur 3,895 et 14,238 s, pause sur 13,204 s) et sur une piste de
  clics (kick retrouvé sur 1,000 s).
- `npm install` puis `node tools/bracelet/render.cjs [palette…]` : les bracelets en 3D (`tools/bracelet/bracelet.html`,
  three.js dans Chromium) vers `assets/bracelet/<palette>-<trois|standard|premium|vip>.png`, fond transparent.

## Raccords

Aucun pour l'instant. `ledger.json` arrive avec le film : un raccord par coupe (coupe franche, morph d'aplat ou
cut-the-curve), contrôlé par le seam gate.

## Contrôle

`verif.sh gobot`, 16 déc. : ok=true, aucune erreur, aucun texte hors zone sûre. Reste 1 avertissement : `dead_stretch`
45,00 – 48,75 s (scène 7 immobile après son titre) ; à l'animation, un lent zoom avant jusqu'à la coupe (prévu au
storyboard).

## Choix

- Poppins Medium et Bold (licence OFL), jeu latin, dans `assets/fonts/`.
- Affiches officielles des 6 artistes dans `assets/artistes/`, numérotées dans l'ordre du film : fichiers téléchargés
  (pas des captures), reçus le 16 déc., ramenés à 1600 × 2000. Le bandeau blanc des sponsors commence à 91 % de la
  hauteur (92,8 % pour Triangle) : la carte n'en montre que le haut.
- Logo WhatsApp : `assets/logo-whatsapp.svg` (simple-icons, CC0).
- Scène 5 : la mascotte n'a pas de pose qui tient un bracelet. Options a (bracelet à la main baissée, recommandée),
  b (bracelet devant, mascotte derrière), c (bracelet seul).
- Poppins ExtraBold (800) pour le « 2026 » des bracelets seulement.
- Bracelets : un seul modèle 3D, palette `original` (couleurs d'origine, validées le 15 déc.). Marque WeLovEya
  détourée de l'affiche du festival dans `assets/weloveya-marque.png`. Les palettes `soleil` et `pop` restent dans
  le code, sans rendus versionnés.
