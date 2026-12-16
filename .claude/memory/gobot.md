# GoBot × WeLovEya · vidéo bracelet livré (V14)

- GoBot (paiement de tickets sur WhatsApp) est partenaire officiel du festival WeLovEya (26 et 27 déc. 2026).
- La vidéo remplace la V13 d'un autre prestataire, refusée par le client (vert, trop chargée, voix IA, son).
- Brief : `gobot/BRIEF.md` (copie) ; référence vivante : https://claude.ai/artifact/SdydqTwxbkGTJkKKxJbcfM
- Bible : https://claude.ai/artifact/5LKpFT7nuAFw4j6QtptKR2 (slug `231747fc-fd7b-48cf-a2da-d5527833f101`),
  fichiers dans `gobot/bible/`.
- Format : environ 60 s, 9:16, 8 scènes. Grille de la musique : `gobot/music/score.json`.

## État · 16 déc. 2026

- Fait : analyse (dans le brief), bible de style publiée, dossier `gobot/` préparé comme `zeroh/` (rien d'animé,
  voir `gobot/REVIEW.md`), visuels officiels des 6 artistes reçus (`gobot/assets/artistes/`, ordre du film),
  les 3 bracelets modélisés en 3D aux couleurs d'origine, validés et ajoutés à la bible (partie « Bracelets »),
  son des scènes 3 à 8 : le beat de « Moyo Piano », voix retirée, monté sur ses mesures, scènes 3 à 8 calées dessus
  (`music/score.json`, 16 déc.).
- En attente : l'écoute du son par l'utilisateur (vidéo d'écoute de 60 s envoyée le 16 déc.) ; validation de la
  bible par le client.
- Ensuite : son validé → le mettre dans la bible (partie Son, étapes, temps des scènes), puis storyboard, une vraie
  image par scène (8 images).

## Décisions

- Minimalisme extrême : une idée par écran, 7 mots max, fonds bleu nuit #1B2A5C et blanc, rouge #D9363E pour un
  seul détail, cyan #3FD0F0 pour le bip seulement. Poppins Bold et Medium.
- Raccords : coupe franche, morph d'aplat ou cut-the-curve. Pas de whip ni de flou. Aucun bruitage.
- Scènes 1 et 2 sur le son WeLovEya, sans boucle (temps fort 3,897 s sur L2B, dernière frappe 14,24 s).
  La boucle de 60 s est abandonnée.
- Scènes 3 à 8 (16 déc.) : l'utilisateur laisse Claude choisir le son, « afro house, percussif et festif, sans
  parole ». Morceau de 46 s généré avec ElevenLabs Music v2.5 via Higgsfield (120 BPM, un seul groove sans relance),
  monté par `music/montage.py` : relance « filtre » à 28,24 (« Ton bracelet, livré. »), relance « arrêt » à 38,24
  (le bip), dernière frappe à 58,24, film à 60,0. Coupes : 14,24 · 18,24 · 28,24 · 36,24 · 44,24 · 50,24.
  Abandonnée le même jour : les coupes actuelles de `score.json` sont encore les siennes, à refaire.
- Son officiel des scènes 3 à 8 (16 déc., décision de l'utilisateur) : « Moyo Piano » de Moyo SWRLD, en instrumental
  seulement (« just the type beat ») : la voix doit disparaître à tout prix. Musique sous label : hors de git.
  L'utilisateur voulait retirer la voix avec ElevenLabs, mais le compte n'a plus de crédits et l'espace ElevenLabs
  n'a qu'un isolateur de voix (il garde la voix), pas de séparation de pistes. Fait avec Demucs htdemucs_ft sur
  l'audio d'une vidéo TikTok envoyée par l'utilisateur. Contrôle : voix restante à -34 dB sous la voix d'origine
  sur les mesures chantées, au niveau du bruit de fond de l'outil. Seule voix du film : la voix off de la pub.
- Montage du beat (113 BPM, mesures de 2,124 s) : mesures 8-14, 17, 22-26, 19-27 de la source, pour que ses
  relances tombent sur « Ton bracelet, livré. » (26,983), le bip (35,478) et le numéro (52,468) ; sa propre
  dernière frappe à 58,839, film à 60,0. Coupes : 14,24 · 18,488 · 26,983 · 33,354 · 41,849 · 48,22.
- Artistes, dans cet ordre : L2B, Triangle des Bermudes, Offset, Rick Ross, Tiakola, Niska.
- Voix : ElevenLabs, accent français standard (pas béninois), faite par l'utilisateur.
- On utilise le son du teaser, jamais ses images (annonce d'un autre partenaire, filigrane TikTok).
- Le son WeLovEya est versionné dans git : l'utilisateur l'a décidé (GoBot est partenaire officiel).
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
- Grille d'un son : `python3 music/grille.py son.wav` (tempo lu en mesure, délai d'analyse corrigé). Le son tendance
  va dans `gobot/assets/song/`, ignoré par git.
- Storyboard : `python3 storyboard/build.py`, images prises dans les compositions, vers `bible/sb/`.
- Bracelets : `npm install` puis `node tools/bracelet/render.cjs [palette…]` (three.js dans Chromium, PNG transparents).

## Pièges

- Musique générée : le 16 déc., plus de crédits ElevenLabs ni Magnific, et pas assez sur Higgsfield pour un autre
  morceau. Le droit d'usage commercial du morceau dépend de l'offre Higgsfield de l'utilisateur : à vérifier par lui.

- Le dépôt est public : le PDF de stratégie du client (confidentiel), la V13 et le teaser source restent hors de git.
- Les visuels artistes sont des captures Instagram : icônes de l'interface en bas, sur la bande des sponsors.
  Recadrer au-dessus. Celui de Rick Ross porte « 26 DEC 2026 » seul (les autres « 26 & 27 DEC ») : tel quel.
- L'affiche GoBot des bracelets (photo reçue le 15 déc.) reste hors de git : elle porte le numéro WhatsApp.
