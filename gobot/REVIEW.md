# GoBot × WeLovEya · revue

État au 16 déc. 2026 : nouvelle direction demandée par l'utilisateur, d'après trois vidéos de référence (style
« UI produit » : studio avec profondeur, widgets, vrai iPhone, titres courts avec un mot en couleur), avec une démo
iPhone sur WhatsApp, sur sa propre capture (fiche retouchée par IA pour WeLovEya). Ambiance choisie le 16 déc. : a,
studio clair (`GOBOT_LOOK=a`, le défaut). Les 8 scènes et le storyboard de la bible sont dans ce style. Scène 5 : option a
(la mascotte tient le bracelet), choisie le 16 déc. Son validé le 16 déc. : tout le beat de « Moyo Piano », voix
retirée, 60 s pile. Aperçu des 60 s validé le 16 déc. Film final rendu le 16 déc. avec la voix off ElevenLabs
(`renders/film-master.mp4`, hors de git) : la voix Hugo a été refusée (« fait trop IA »), le film est refait avec Kev
(« voix 2 » des essais), publié dans la bible : à écouter par l'utilisateur. La voix dit le nom de
chaque artiste sur son affiche. Licence : prise faite sur l'offre gratuite d'ElevenLabs, sans usage commercial ;
à refaire sur un abonnement payant avant diffusion.

## Scènes et temps

Les temps vivent dans `music/score.json` (seule source) ; `tools/gen/film.py` les recopie dans `index.html`.

Sous les scènes, de 0 à 60 s : `decor` (le studio et ses tuiles, voir « Raccords »).

| # | Scène | Fond | Temps (s) | État |
| --- | --- | --- | --- | --- |
| 1 | `ouverture` | studio | 0 – 4,191 | widgets sur un plan incliné dès 0 (calendriers 26 et 27, message des potes, carte) ; titre sur la mesure 0 |
| 2 | `artistes` | studio | 4,191 – 14,81 | carrousel des affiches, un glissement tous les 2 temps dès 4,191 (avant : 3 temps, jugé trop lent le 16 déc.), puis les six en grille sous « Et ce n'est pas fini. » dès 10,56, tenue 8 temps à 13,217, tenu 3 temps ; 5 mesures |
| 3 | `whatsapp` | studio | 14,81 – 19,057 | l'icône WhatsApp qui flotte, le titre un temps après, la carte « avec GoBot » sur la mesure 7 ; 2 mesures |
| 4 | `commande` | studio | 19,057 – 27,552 | démo iPhone WhatsApp sur la vraie capture : « Coucou » tapé puis envoyé (temps 33), fiche WeLovEya (temps 37), Premium (39), paiement (mesure 10), confirmation (11) ; 4 mesures |
| 5 | `bracelet` | studio | 27,552 – 33,923 | « Pas un ticket. » barré sur 30,207, puis « Ton bracelet, livré. » sur la relance de 31,803 ; 3 mesures ; option a, la mascotte tient le bracelet (choisie le 16 déc. ; `GOBOT_F5=b|c` restent pour mémoire) |
| 6 | `bip` | studio | 33,923 – 42,418 | mesure sans basses, puis le bip sur la relance de 36,047 (borne bleu nuit, signe sans contact et onde cyan) ; 4 mesures |
| 7 | `pass` | studio | 42,418 – 48,79 | une carte blanche par pass, une par temps (76 à 78), qui flottent ; le titre sur la mesure 20 ; 3 mesures |
| 8 | `fin` | studio | 48,79 – 60,0 | les trois mots s'empilent, mesure sans basses, puis la carte du numéro sur la relance de 53,037 ; le beat s’arrête sur sa dernière grosse frappe (59,409), silence dès 59,93 |

Son du film : tout le beat de « Moyo Piano » (Moyo SWRLD), voix retirée, de 0 s à sa fin, sans montage : 113 BPM, un
temps toutes les 0,53094 s, une mesure toutes les 2,12376 s, la mesure 0 sur 2,067 s (la musique démarre dès 0 dans
la mesure -1). Film coupé à 60 s pile (décision de l’utilisateur : pas de bruit à la fin) : la dernière grosse frappe
(59,409) s’éteint vite, silence dès 59,93 ; la basse seule (59,94) et le dernier accord (60,35) de la source sont
laissés dehors (`fin` « frappe » dans `music/score.json`).
Coupes sur les mesures. Le son WeLovEya (`assets/son/`) n'est plus utilisé.
La musique est en fond, sous la voix off : `data-volume` 0,25 (-12 dB), soit le beat vers -26 LUFS sous une voix à
-14,5 LUFS, au même niveau tout du long. La voix off (bloc `voix` de `music/score.json`, `assets/voix/GoBot_voix.wav`)
passe devant, sur la piste 3. Le mélange rendu fait -15,9 LUFS (les passages sans voix comptent) : `music/master.sh`
le monte à -14,1 LUFS, crête -1,4 dBTP, sans toucher l'image.

## Mise en page

- Tout texte et tout élément clé tient dans la zone sûre commune TikTok, Reels et Shorts : de 120 à 888 px en largeur
  (780 px sous y 840), de 288 à 1248 px en hauteur. `kit.BOX_L`, `BOX_R`, `CX` (504 px, le centre de la boîte et non
  de l'image) ; `kit.words()` centre une ligne dans la boîte.
- Deux tailles de texte : `titre` (Bold 110) et `texte` (Medium 52). Couleur du texte selon le fond, dans `kit.shell`.
- Le style vient de `tools/gen/look.py` : le fond de studio (`ground_css`, qui donne aussi l'encre des mots), les
  titres courts (`title`, Poppins Bold 72, un mot en rouge avec `accent`), les tuiles floues (`tiles`), l'ombre au sol
  (`floor`) et l'iPhone (`iphone`). Chaque scène dérive ses tuiles avec la poussée de caméra : profondeur.
- Les apparitions passent par `show(el, t, t0, t1, kind)` de `tools/engine.js` (fade, slide, zoom, droite, gauche,
  cut) ; les instants par `tb(k)` (temps k du beat) et `tm(m)` (mesure m), en temps de scène.

## La démo WhatsApp (scène 4)

- iPhone 15 Pro dessiné en HTML et CSS (`tools/gen/look.py`, `iphone()`) : l'écran est une page en points iPhone
  (393 × 852) mise à l'échelle, donc net. Le bloc du registre `vfx-iphone-device` (GLTF) a été écarté : three.js depuis
  un CDN bloqué ici, et une API Chrome expérimentale (`drawElementImage`).
- L'écran est la capture WhatsApp de l'utilisateur, découpée en calques par `tools/whatsapp.py` : en-tête, fond,
  barre de saisie, et chaque bulle avec son contour exact (`assets/whatsapp/`). La capture d'origine montre un autre
  événement (nom, dates, prix) : elle reste hors de git, dans `gobot/sources/`, avec les deux retouches IA faites
  dessus (Higgsfield, Seedream 5.5) : `ia-carte.png`, la fiche réécrite pour WeLovEya, et `ia-fond.png`, le fond sans
  bulles. L'outil pose le texte de l'IA dans la vraie bulle, remet les vrais émojis, raccourcit la fiche sous « VIP »
  et lui donne le bas (coin et queue) de la première bulle de GoBot.
- L'écran est construit à l'échelle de la capture (1320 px, 3x) puis réduit d'un coup dans la page de 393 points.
  Les messages 5 à 7 (Premium, Mobile Money, confirmation) sont dessinés en CSS aux couleurs relevées sur la capture,
  avec ses queues et ses émojis : à confirmer par le client. Pas de prix ni d'heures.
- Clavier AZERTY ouvert : il tient les messages au-dessus de 1248 px (zone sûre), barre de saisie au-dessus.
- Le défilement n'a pas de mesure du DOM : les hauteurs des bulles sont fixes, l'outil calcule le décalage de chaque
  étape (`SCROLL`) ; une version plus ancienne mesurait `offsetTop` et donnait des images différentes d'un rendu à
  l'autre.
- Pièges : HyperFrames remplace une police nommée « Inter » par la sienne, d'où le nom `GoInter` dans `film.py`. Une
  image posée en bas d'une bulle (la queue) passe sur le texte si elle vient après lui dans le code : elle est mise en
  premier.
- Avertissements attendus du contrôle sur l'écran du téléphone : petits textes (heure, clavier), messages qui
  défilent avant d'être lus. Les titres portent le message.

## Construire

- `python3 tools/gen/film.py` écrit `index.html` et `compositions/*.html` à partir de `music/score.json` (temps et
  grilles) et de `tools/gen/kit.py` (plan, couleurs, coquille de scène, `tools/engine.js`). Une scène animée aura son
  générateur `tools/gen/<id>.py`, avec `build(s)` qui rend le CSS, le corps et le script. Jamais d'édition à la main.
- `python3 tools/whatsapp.py` : les calques de la démo WhatsApp, depuis `gobot/sources/` (hors de git), vers
  `assets/whatsapp/` et `bible/sb/whatsapp-weloveya.webp`.
- `python3 storyboard/direction.py` : les images de la nouvelle direction (deux ambiances, scènes 1 et 4, puis la démo
  en 5 étapes) vers `bible/sb/look-*.webp` et `demo-*.webp`.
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
- `python3 music/voix-temps.py prise.mp3` : début et fin réels de chaque réplique, pris dans les vrais silences de la
  prise, juste avant le premier mot de chaque ligne selon ElevenLabs (`debuts_mots` de `music/voix-prise.json`). Les
  temps des mots du modèle v4 ont jusqu'à 0,4 s d'écart avec le son : ne pas couper sur eux seuls.
- `python3 music/voix.py prise.mp3` : la voix off coupée selon `music/voix-prise.json`, posée sur les temps du film,
  à -14,5 LUFS, vers `assets/voix/GoBot_voix.wav` (hors de git).
- Film : `python3 tools/gen/film.py`, `render . -o renders/film.mp4`, puis
  `music/master.sh renders/film.mp4 renders/film-master.mp4`, copié dans `bible/film.mp4` (ignoré par git).
- `python3 music/grille.py son.wav` : tempo, temps (frappes et kick), mesures, relances et pauses d'un son.
  Vérifié sur le son WeLovEya (116,02 BPM, temps sur 3,895 et 14,238 s, pause sur 13,204 s) et sur une piste de
  clics (kick retrouvé sur 1,000 s).
- `npm install` puis `node tools/bracelet/render.cjs [palette…]` : les bracelets en 3D (`tools/bracelet/bracelet.html`,
  three.js dans Chromium) vers `assets/bracelet/<palette>-<trois|standard|premium|vip>.png`, fond transparent.

## Raccords

Coupes franches sur les mesures, sur un décor continu (16 déc., aperçu validé) : `compositions/decor.html`
(`tools/gen/decor.py`), monté par `film.py` sous les huit scènes de 0 à 60 s, porte le fond du studio et ses tuiles.
Elles montent lentement tout le film, chacune à sa vitesse (6 à 12 px/s sur les bords, 3 à 4 au loin) : une seule
caméra, rien ne saute à une coupe. Les scènes ont un fond transparent (`look.ground_css`) et plus de tuiles à elles.
Pas de `ledger.json` : aucune coupe n'a d'objet qui la traverse.

## Contrôle

`verif.sh gobot`, 16 déc. (studio clair, 8 scènes) : ok=true, aucune erreur. Avertissements : ceux de l'écran du
téléphone (voir la démo) et quelques textes des widgets de la scène 1 près des bords. Les tuiles décoratives sortent du
cadre exprès (`data-layout-allow-overflow`). Plus de `dead_stretch` : les cartes de la scène 7 flottent.

## Aperçu (16 déc.)

- Rendu : `npx --yes hyperframes@0.10.15 render . -o renders/apercu.mp4` (qualité « looks »), copié dans
  `bible/apercu.mp4` (ignoré par git : il contient « Moyo Piano »). Mesuré : 60,00 s, 1080 × 1920, 30 i/s, 1 800 images,
  AAC 48 kHz, -26,3 LUFS (le beat seul à `volume_film` 0,25, la voix manque). Le son a été mesuré, pas écouté.
- Revue (`snapshot --review`) : un défaut corrigé, le studio vide 0,53 s au début de la scène 5 (le ticket arrive
  maintenant sur la coupe). Rien d'autre de bloquant aux 7 coupes.
- Point faible : les coupes entre scènes font sauter les tuiles du fond ; pour le film, des raccords qui gardent les
  tuiles en place. Le fil WhatsApp reste petit sur un téléphone (texte d'écran réel, accepté).
- Voix off : 26 répliques calées sur le beat dans `music/score.json` (`voix.repliques`), reprises dans la bible
  (« Son et voix ») ; les 6 artistes, un nom par affiche, tous les 2 temps (1,06 s) : « trop d'espaces entre les artistes » avec 3 temps
  (l'utilisateur, 16 déc.). Entre deux noms : 0,1 à 0,5 s ; puis 3,8 s sans voix sur la grille, avant WhatsApp.

## Film (16 déc.)

- Voix : ElevenLabs, « Kev – Young, Dynamic and Bright », modèle v4. La 1re voix, Hugo (Flash v2.5), a été refusée :
  « fait trop IA ». 1re prise Kev (`kev-b.mp3`, [warmly] et [excited]) jugée bonne mais pas assez dynamique : prise
  actuelle `dyn-a.mp3`, tout en [excited], points d'exclamation, « PAS fini », « DIRECTEMENT ». Hauteur médiane
  211 Hz contre 186, étendue 13,4 demi-tons contre 12,7 (`dyn-b` : 225 Hz, 12,3). « L2B » écrit tel quel, « WeLovEya »
  « We Love Eya », « VIP » écrit « Vi-Aïe-Pi » pour l'anglais (l'utilisateur) : au premier formant, voyelle ouverte
  au milieu (~500 Hz) puis « pi » fermé (~250 Hz), alors que « vé-i-pé » finit sur un « é » (~450 Hz).
  24 répliques, toutes sur leur temps ; la première part à 0,70 s pour finir à 4,00 s, avant « L2B ».
- Rendu -16,3 LUFS, puis master (+3,6 dB, limiteur) : 60,000 s, 1 800 images, AAC 192 kb/s, -14,1 LUFS, crête -1,4 dBTP. Image identique au film
  sans voix (fond continu). Images vérifiées sur les noms, le bip, les pass et la fin. Son mesuré, pas écouté.
- `verif.sh` : ok=true, les mêmes 46 avertissements qu'avant (écran du téléphone, widgets de la scène 1).
- À écouter : la prononciation de « L2B » et « We Love Eya » ; le silence de 3,2 s entre « tu bipes, » et
  « et tu entres. » (le bip se voit pendant ce temps).

## Choix

- Poppins Medium et Bold (licence OFL), jeu latin, dans `assets/fonts/`.
- Affiches officielles des 6 artistes dans `assets/artistes/`, numérotées dans l'ordre du film : fichiers téléchargés
  (pas des captures), reçus le 16 déc., ramenés à 1600 × 2000. Le bandeau blanc des sponsors commence à 91 % de la
  hauteur (92,8 % pour Triangle) : la carte n'en montre que le haut.
- Logo WhatsApp : `assets/logo-whatsapp.svg` (simple-icons, CC0).
- Écran du téléphone : Inter (OFL) en woff2 latin, `assets/fonts/Inter-*-latin.woff2`, déclarée `GoInter` ; émojis Noto Color Emoji (OFL)
  réduits à ceux du fil, `assets/fonts/NotoColorEmoji-gobot.ttf` (refaire le sous-ensemble avec `pyftsubset` si un
  émoji s'ajoute). Avatar : la tête de la mascotte, `assets/gobot-avatar.png`.
- Scène 5 : la mascotte n'a pas de pose qui tient un bracelet. Options a (bracelet à la main baissée, choisie le 16 déc.),
  b (bracelet devant, mascotte derrière), c (bracelet seul).
- Poppins ExtraBold (800) pour le « 2026 » des bracelets seulement.
- Bracelets : un seul modèle 3D, palette `original` (couleurs d'origine, validées le 15 déc.). Marque WeLovEya
  détourée de l'affiche du festival dans `assets/weloveya-marque.png`. Les palettes `soleil` et `pop` restent dans
  le code, sans rendus versionnés.
