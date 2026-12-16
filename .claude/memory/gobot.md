# GoBot × WeLovEya · vidéo bracelet livré (V14)

- GoBot (paiement de tickets sur WhatsApp) est partenaire officiel du festival WeLovEya (26 et 27 déc. 2026).
- La vidéo remplace la V13 d'un autre prestataire, refusée par le client (vert, trop chargée, voix IA, son).
- Brief : `gobot/BRIEF.md` (copie) ; référence vivante : https://claude.ai/artifact/SdydqTwxbkGTJkKKxJbcfM
- Bible : https://claude.ai/artifact/5LKpFT7nuAFw4j6QtptKR2 (slug `231747fc-fd7b-48cf-a2da-d5527833f101`),
  fichiers dans `gobot/bible/`.
- Format : 60 s pile, 9:16, 8 scènes. Grille de la musique : `gobot/music/score.json`. Revue : `gobot/REVIEW.md`.

## État · 16 déc. 2026

- Fait : analyse, bible, bracelets 3D (validés le 15 déc.), son (validé le 16 déc.), 8 scènes posées (sans mouvement fin).
- Storyboard fait le 16 déc. : 8 vraies images dans la bible (pastilles, temps par temps) et 3 options pour la
  scène 5, a recommandée. À valider par l'utilisateur, avec le choix a, b ou c.
- En attente : la voix off de l'utilisateur (pour le mélange) ; validation de la bible par le client.

## Décisions

- Minimalisme extrême : une idée par écran, 7 mots max, fonds bleu nuit #1B2A5C et blanc, rouge #D9363E pour un
  seul détail, cyan #3FD0F0 pour le bip seulement. Poppins Bold 110 et Medium 52.
- Raccords : coupe franche, morph d'aplat ou cut-the-curve. Pas de whip ni de flou. Aucun bruitage.
- Bande son (16 déc., l'utilisateur) : tout le beat de « Moyo Piano » (Moyo SWRLD), voix retirée à tout prix
  (Demucs), tel quel de 0 s, coupé à 60 s pile sans bruit à la fin. Abandonnés : son WeLovEya, son tendance, afro
  house généré, beat remonté par mesures.
- Mélange (16 déc., l'utilisateur) : la musique en fond, la voix off devant ; beat à -12 dB (`volume_film` 0,25).
  Voix off : ElevenLabs, accent français standard (pas béninois), faite par l'utilisateur.
- Temps (113 BPM, mesure 2,124 s, mesure 0 sur 2,067) : coupes 4,191 · 14,81 · 19,057 · 27,552 · 33,923 · 42,418 ·
  48,79 ; « Ton bracelet, livré. » sur 31,803, le bip sur 36,047, le numéro sur 53,037 ; dernière frappe 59,409.
- Artistes, dans cet ordre, un tous les 3 temps : L2B, Triangle des Bermudes, Offset, Rick Ross, Tiakola, Niska
  (2 temps, pour tenir « Et ce n'est pas fini. » 3 temps). Affiches téléchargées reçues le 16 déc. (plus des
  captures), 1600 × 2000, carte recadrée au-dessus du bandeau des sponsors.
- Bracelets : un modèle 3D, Standard vert jungle #2F4236, Premium bleu nuit #272D45, VIP crème #CFC49C ; marque
  WeLovEya et « 2026 » au centre, logo GoBot sur les côtés. Premium jamais sur bleu nuit (scènes 5 et 7 sur blanc,
  scène 6 avec le Standard). Refusés : couleurs GoBot, pictogrammes, palettes Soleil et Pop.
- Scène 5 : la mascotte n'a pas de pose qui tient un bracelet. Options (`GOBOT_F5`) : a bracelet à la main baissée
  (recommandée), b bracelet devant et mascotte derrière, c bracelet seul.

## À recevoir du client

- Logos HD (le logo de `gobot/assets/` vient de la V13), mascotte tenant un bracelet si elle existe. Les logos
  partenaires des bracelets, seulement si le client veut les y voir.
- Confirmations : numéro (10 chiffres, format du Bénin depuis nov. 2024), « Mobile Money » ou « Moov Money »,
  zones et date limite de livraison.

## Construire

- `python3 tools/gen/film.py` réécrit `index.html` et les 8 scènes depuis `music/score.json` ; un générateur par
  scène dans `tools/gen/`, jamais `compositions/*.html` à la main. Mise en page dans la zone sûre : voir `REVIEW.md`.
- Storyboard : `python3 storyboard/build.py` (images, options, et `const SB` de la bible, depuis `storyboard.json`).
- Bande son : `music/montage.py` (hors git) ; bracelets : `tools/bracelet/render.cjs` ; détails dans `REVIEW.md`.

## Pièges

- Droits de « Moyo Piano » pour une pub : à vérifier par l'utilisateur. Plus de crédits ElevenLabs ni Magnific.
- Le dépôt est public : le PDF de stratégie du client, la V13, le teaser source, l'affiche GoBot des bracelets (elle
  porte le numéro) et toute musique restent hors de git.
- Jamais les images du teaser WeLovEya (annonce d'un autre partenaire, filigrane TikTok).
- L'affiche de Rick Ross porte « 26 DEC 2026 » seul (les autres « 26 & 27 DEC ») : telle quelle.
- Mesurer un texte Poppins dans Playwright : charger la police en data URL (un `file://` dans `setContent` retombe
  sur une police de secours, trop étroite).
