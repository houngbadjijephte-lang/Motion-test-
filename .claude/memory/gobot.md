# GoBot × WeLovEya · vidéo bracelet livré (V14)

- GoBot (paiement de tickets sur WhatsApp) est partenaire officiel du festival WeLovEya (26 et 27 déc. 2026).
- La vidéo remplace la V13 d'un autre prestataire, refusée par le client (vert, trop chargée, voix IA, son).
- Brief : `gobot/BRIEF.md` (copie) ; référence vivante : https://claude.ai/artifact/SdydqTwxbkGTJkKKxJbcfM
- Bible : https://claude.ai/artifact/5LKpFT7nuAFw4j6QtptKR2 (slug `231747fc-fd7b-48cf-a2da-d5527833f101`),
  fichiers dans `gobot/bible/`.
- Format : 60 s pile, 9:16, 8 scènes. Grille de la musique : `gobot/music/score.json`. Revue : `gobot/REVIEW.md`.

## État · 16 déc. 2026

- Fait : analyse, bible, bracelets 3D (15 déc.), son (16 déc.). Nouvelle direction (16 déc.) : style de 3 vidéos de référence (UI produit, widgets, vrai iPhone), démo iPhone sur
  la vraie capture WhatsApp de l'utilisateur en scène 4 (fiche retouchée par IA pour WeLovEya, `tools/whatsapp.py`).
  Ambiance choisie le 16 déc. : a, studio clair (`GOBOT_LOOK=a`). Les 8 scènes et le storyboard de la bible refaits
  dans ce style le même jour. Scène 5 : option a choisie le 16 déc. Aperçu validé le 16 déc. ; film : décor continu sous les scènes (`tools/gen/decor.py`).
- En attente : la voix off de l'utilisateur (répliques et temps : `voix.repliques` de `music/score.json`) ; elle dit
  le nom de chaque artiste sur son affiche (16 déc., l'utilisateur). Validation de la bible par le client.

## Décisions

- Studio clair (16 déc., l'utilisateur ; remplace les fonds bleu nuit et blanc) : titres courts en bleu nuit #1B2A5C
  avec un mot en rouge #D9363E, tuiles blanches et bleu nuit, cyan #3FD0F0 (bip) ; Poppins ; style dans `tools/gen/look.py`.
  Démo : la capture WhatsApp de l'utilisateur (« Digital Sales »), fiche WeLovEya sans prix ni heures.
- Raccords : coupe franche, morph d'aplat ou cut-the-curve ; flou de profondeur admis. Aucun bruitage.
- Bande son (16 déc., l'utilisateur) : tout le beat de « Moyo Piano » (Moyo SWRLD), voix retirée à tout prix
  (Demucs), tel quel de 0 s, coupé à 60 s pile sans bruit à la fin. Plus de son WeLovEya ni de son généré.
- Mélange (16 déc., l'utilisateur) : musique en fond à -12 dB (`volume_film` 0,25) sous la voix off (ElevenLabs,
  accent français standard, faite par l'utilisateur).
- Temps (113 BPM, mesure 2,124 s, mesure 0 sur 2,067) : coupes 4,191 · 14,81 · 19,057 · 27,552 · 33,923 · 42,418 ·
  48,79 ; « Ton bracelet, livré. » sur 31,803, le bip sur 36,047, le numéro sur 53,037 ; dernière frappe 59,409.
- Artistes, un tous les 3 temps : L2B, Triangle des Bermudes, Offset, Rick Ross, Tiakola, Niska (2 temps, pour tenir
  « Et ce n'est pas fini. » 3 temps). Affiches téléchargées (16 déc.), carte recadrée au-dessus des sponsors.
- Bracelets : un modèle 3D, Standard vert jungle #2F4236, Premium bleu nuit #272D45, VIP crème #CFC49C ; marque
  WeLovEya et « 2026 » au centre, logo GoBot sur les côtés. Premium jamais sur bleu nuit (scènes 5 et 7 sur blanc,
  scène 6 avec le Standard). Refusés : couleurs GoBot, pictogrammes, palettes Soleil et Pop.
- Scène 5 (`GOBOT_F5`), la mascotte n'ayant pas de pose au bracelet : a main baissée (choisie le 16 déc.), b devant, c seul.

## À recevoir du client

- Logos HD (celui d'`assets/` vient de la V13), mascotte au bracelet si elle existe, logos partenaires si voulus.
- Confirmations : numéro (10 chiffres, format du Bénin depuis nov. 2024), « Mobile Money » ou « Moov Money »,
  zones et date limite de livraison.

## Construire

- `python3 tools/gen/film.py` réécrit `index.html` et les 8 scènes depuis `music/score.json` ; un générateur par
  scène dans `tools/gen/`, jamais `compositions/*.html` à la main. Mise en page dans la zone sûre : voir `REVIEW.md`.
- Storyboard : `storyboard/build.py` ; direction : `storyboard/direction.py` ; démo : `tools/whatsapp.py`. Bande son :
  `music/montage.py` (hors git) ; bracelets : `tools/bracelet/render.cjs` ; détails dans `REVIEW.md`.

## Pièges

- Droits de « Moyo Piano » pour une pub : à vérifier par l'utilisateur. Plus de crédits ElevenLabs ni Magnific ;
  Higgsfield presque vide (offre gratuite : GPT Image refusé, Seedream 5.5 accepté).
- Le dépôt est public : le PDF de stratégie du client, la V13, le teaser source, l'affiche GoBot des bracelets (elle
  porte le numéro), la capture WhatsApp d'origine (prix d'un autre événement : `gobot/sources/`) et toute musique
  restent hors de git.
- Jamais les images du teaser WeLovEya (annonce d'un autre partenaire, filigrane TikTok).
- L'affiche de Rick Ross porte « 26 DEC 2026 » seul (les autres « 26 & 27 DEC ») : telle quelle.
- Poppins dans Playwright : en data URL. HyperFrames remplace « Inter » par la sienne : la nôtre est `GoInter`.
