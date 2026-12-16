# GoBot × WeLovEya · vidéo bracelet livré (V14)

- GoBot (paiement de tickets sur WhatsApp) est partenaire officiel du festival WeLovEya (26 et 27 déc. 2026).
- La vidéo remplace la V13 d'un autre prestataire, refusée par le client (vert, trop chargée, voix IA, son).
- Brief : `gobot/BRIEF.md` (copie) ; référence vivante : https://claude.ai/artifact/SdydqTwxbkGTJkKKxJbcfM
- Bible : https://claude.ai/artifact/5LKpFT7nuAFw4j6QtptKR2 (slug `231747fc-fd7b-48cf-a2da-d5527833f101`),
  fichiers dans `gobot/bible/`.
- Format : 60 s pile, 9:16, 8 scènes. Grille de la musique : `gobot/music/score.json`.

## État · 16 déc. 2026

- Fait : analyse (dans le brief), bible de style publiée, dossier `gobot/` préparé comme `zeroh/` (rien d'animé,
  voir `gobot/REVIEW.md`), visuels officiels des 6 artistes reçus (`gobot/assets/artistes/`, ordre du film),
  les 3 bracelets modélisés en 3D aux couleurs d'origine, validés et ajoutés à la bible (partie « Bracelets »),
  bande son : tout le beat de « Moyo Piano », voix retirée, tel quel de 0 s, coupé à 60 s pile, les 8 scènes calées sur ses
  mesures (`music/score.json`, 16 déc.).
- En attente : l'écoute du son par l'utilisateur (vidéo d’écoute de 60 s envoyée le 16 déc.) ; la voix off de
  l'utilisateur, pour régler le mélange à l'oreille ; validation de la bible par le client.
- Ensuite : son validé → le mettre dans la bible (partie Son, étapes, temps des scènes), puis storyboard, une vraie
  image par scène (8 images).

## Décisions

- Minimalisme extrême : une idée par écran, 7 mots max, fonds bleu nuit #1B2A5C et blanc, rouge #D9363E pour un
  seul détail, cyan #3FD0F0 pour le bip seulement. Poppins Bold et Medium.
- Raccords : coupe franche, morph d'aplat ou cut-the-curve. Pas de whip ni de flou. Aucun bruitage.
- Son, essais abandonnés le 16 déc. : son WeLovEya pour les scènes 1 et 2 puis un son tendance ; morceau afro house
  généré (ElevenLabs Music via Higgsfield) ; beat de « Moyo Piano » remonté par mesures à partir de 14,24 s.
- Bande son (16 déc., décision de l'utilisateur) : « Moyo Piano » de Moyo SWRLD, en instrumental seulement, la voix
  doit disparaître à tout prix ; tout le beat de la vidéo envoyée, tel quel, de 0 s ; plus de son WeLovEya dans le
  film (le fichier reste dans `assets/son/`). Musique sous label : hors de git.
- Mélange (16 déc., l'utilisateur) : la musique reste en fond, on doit d'abord entendre la voix off. Beat à -12 dB
  dans le film (`volume_film` 0,25), environ 12 dB sous la voix, même niveau du début à la fin.
  L'utilisateur voulait retirer la voix avec ElevenLabs, mais le compte n'a plus de crédits et l'espace ElevenLabs
  n'a qu'un isolateur de voix (il garde la voix), pas de séparation de pistes. Fait avec Demucs htdemucs_ft sur
  l'audio d'une vidéo TikTok envoyée par l'utilisateur. Contrôle : voix restante à -34 dB sous la voix d'origine
  sur les mesures chantées, au niveau du bruit de fond de l'outil. Seule voix du film : la voix off de la pub.
- Temps (113 BPM, mesure de 2,124 s, mesure 0 sur 2,067) : coupes 4,191 · 14,81 · 19,057 · 27,552 · 33,923 ·
  42,418 · 48,79 ; « Ton bracelet, livré. » sur la relance 31,803, le bip sur 36,047, le numéro sur 53,037 ;
  film coupé à 60 s pile (l’utilisateur : pas de bruit à la fin) : le beat s’arrête sur sa grosse frappe 59,409,
  silence dès 59,93 ; la basse seule (59,94) et le dernier accord (60,35) de la source sont laissés dehors.
- Artistes, dans cet ordre : L2B, Triangle des Bermudes, Offset, Rick Ross, Tiakola, Niska.
- Voix : ElevenLabs, accent français standard (pas béninois), faite par l'utilisateur.
- Jamais les images du teaser WeLovEya (annonce d'un autre partenaire, filigrane TikTok).
- Numéro WhatsApp au format 10 chiffres (Bénin, depuis nov. 2024), à confirmer.
- Bracelets (15 déc., validé) : 3 bracelets, un modèle 3D aux couleurs d'origine (le client les autorise : elles
  sont publiques sur le site WeLovEya). Standard vert jungle #2F4236, Premium bleu nuit #272D45 (marquage #ECEDE8),
  VIP crème amazone #CFC49C (marquage #3F4C3E). Marque WeLovEya et « 2026 » au centre, logo GoBot sur les côtés à
  la place des logos partenaires. Rendus : `gobot/assets/bracelet/original-*.png`.
  Le Premium jamais sur fond bleu nuit (il s'y perd) : scènes 5 et 7 sur blanc, scène 6 avec le Standard.
  Refusés avant : couleurs GoBot (laides), pictogrammes dessinés, palettes inventées Soleil et Pop
  (gardées dans `tools/bracelet/bracelet.html`).

## À recevoir du client

- Logos HD (le logo de `gobot/assets/` vient de la V13), mascotte
  tenant un bracelet si elle existe. Visuels d'Offset et Rick Ross plus nets (captures deux fois moins détaillées).
  Les logos partenaires des bracelets, seulement si le client veut les y voir.
- Confirmations : numéro, « Mobile Money » ou « Moov Money », zones et date limite de livraison.

## Construire

- Les temps vivent dans `gobot/music/score.json` (bloc `scenes`) ; `python3 tools/gen/film.py` réécrit
  `index.html` et les 8 scènes. Modifier `tools/gen/`, jamais `compositions/*.html` à la main.
- Grille d'un son : `python3 music/grille.py son.wav`. Bande son : `python3 music/montage.py
  assets/song/moyo-piano-beat.wav` (dans `gobot/assets/song/`, ignoré par git ; Demucs : voir `REVIEW.md`).
- Storyboard : `python3 storyboard/build.py`, images prises dans les compositions, vers `bible/sb/`.
- Bracelets : `npm install` puis `node tools/bracelet/render.cjs [palette…]` (three.js dans Chromium, PNG transparents).

## Pièges

- Le 16 déc., plus de crédits ElevenLabs ni Magnific. Droits de « Moyo Piano » pour une pub : à vérifier par
  l'utilisateur.
- Le dépôt est public : le PDF de stratégie du client (confidentiel), la V13 et le teaser source restent hors de git.
- Les visuels artistes sont des captures Instagram : icônes de l'interface en bas, sur la bande des sponsors.
  Recadrer au-dessus. Celui de Rick Ross porte « 26 DEC 2026 » seul (les autres « 26 & 27 DEC ») : tel quel.
- L'affiche GoBot des bracelets (photo reçue le 15 déc.) reste hors de git : elle porte le numéro WhatsApp.
