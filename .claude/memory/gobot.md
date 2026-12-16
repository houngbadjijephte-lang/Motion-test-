# GoBot × WeLovEya · vidéo bracelet livré (V14)

- GoBot (paiement de tickets sur WhatsApp) est partenaire officiel du festival WeLovEya (26 et 27 déc. 2026).
- La vidéo remplace la V13 d'un autre prestataire, refusée par le client (vert, trop chargée, voix IA, son).
- Brief : `gobot/BRIEF.md` (copie) ; référence vivante : https://claude.ai/artifact/SdydqTwxbkGTJkKKxJbcfM
- Bible : https://claude.ai/artifact/5LKpFT7nuAFw4j6QtptKR2 (slug `231747fc-fd7b-48cf-a2da-d5527833f101`),
  fichiers dans `gobot/bible/`.
- Format : 36,64 s (film court, 16 déc. ; avant 60 s), 9:16, 8 scènes. Grille de la musique : `gobot/music/score.json`. Revue : `gobot/REVIEW.md`.

## État · 16 déc. 2026

- Fait : analyse, bible, bracelets 3D (15 déc.), son (16 déc.). Direction (16 déc.) : 3 vidéos de référence (UI produit,
  widgets, vrai iPhone), démo sur la capture WhatsApp de l'utilisateur en scène 4 (fiche retouchée, `tools/whatsapp.py`).
  16 déc. : studio clair a (`GOBOT_LOOK=a`), scène 5 a, aperçu validé, décor continu (`tools/gen/decor.py`).
- Voix : Hugo refusée (« fait trop IA »), puis Kev. Retour du client (16 déc.) : « plus fluide », 40-45 s,
  « pas de blancs », « tac, tac, tac » ; « pas de stop entre les artistes ». Film court validé par le client
  (« Parfait », 16 déc.). Devis fait (`gobot/devis/`, hors git) : en attente de paiement ; puis voix refaite sous licence.

## Décisions

- Studio clair (16 déc., l'utilisateur ; remplace les fonds bleu nuit et blanc) : titres courts en bleu nuit #1B2A5C
  avec un mot en rouge #D9363E, tuiles blanches et bleu nuit, cyan #3FD0F0 (bip) ; Poppins ; style dans `tools/gen/look.py`.
  Démo : la capture WhatsApp de l'utilisateur (« Digital Sales »), fiche WeLovEya sans prix ni heures.
- Bande son (16 déc., l'utilisateur) : le beat de « Moyo Piano » (Moyo SWRLD), voix retirée à tout prix (Demucs), de 0 s,
  sans bruit à la fin ; film court : moins 11 mesures entières (`music/raccourcir.py`). Aucun bruitage.
- Mélange (16 déc., l'utilisateur) : musique en fond à -12 dB (`volume_film` 0,25) sous la voix off. Voix : Kev, v4,
  prise nat-a d'une seule traite, à 0,94 s ; « L2B » tel quel, « VIP » à l'anglaise écrit « Vi-Aïe-Pi » ; master -14 LUFS.
- L'image suit la voix : chaque événement sur son mot ; scènes écrites en temps de 60 s, jouées par les clés de
  `montage` (score.json). Coupes 4,72 · 10,22 · 13,22 · 18,00 · 21,71 · 25,96 · 29,15 ; écran de fin sur 31,80.
- Artistes, chaque affiche sur son nom, sans arrêt (16 déc.), puis la grille sous « Et ce n'est pas fini. ». Affiches
  téléchargées (16 déc.), carte recadrée au-dessus des sponsors.
- Bracelets : un modèle 3D, Standard vert jungle #2F4236, Premium bleu nuit #272D45, VIP crème #CFC49C ; marque
  WeLovEya et « 2026 » au centre, logo GoBot sur les côtés. Premium jamais sur bleu nuit (scènes 5 et 7 sur blanc,
  scène 6 avec le Standard). Refusés : couleurs GoBot, pictogrammes, palettes Soleil et Pop.
- Scène 5 (`GOBOT_F5`), la mascotte n'ayant pas de pose au bracelet : a main baissée (choisie le 16 déc.), b devant, c seul.
- Numéro à l'écran : « 97 97 03 70 », sans « 01 » (16 déc., l'utilisateur : le numéro GoBot s'écrit ainsi sur WhatsApp).

## À recevoir du client

- Logos HD (celui d'`assets/` vient de la V13), mascotte au bracelet si elle existe, logos partenaires si voulus.
- Confirmations : « Mobile Money » ou « Moov Money », zones et date limite de livraison.

## Construire

- `python3 tools/gen/film.py` réécrit `index.html` et les 8 scènes depuis `music/score.json` ; un générateur par
  scène dans `tools/gen/`, jamais `compositions/*.html` à la main. Mise en page dans la zone sûre : voir `REVIEW.md`.
- Storyboard : `storyboard/build.py` ; direction : `storyboard/direction.py` ; démo : `tools/whatsapp.py`. Bande son :
  `music/montage.py`, puis `music/court.py` et `music/raccourcir.py` ; voix : `music/voix.py` ; master : `music/master.sh` ; bracelets :
  `tools/bracelet/render.cjs` ; détails dans `REVIEW.md`.

## Pièges

- Droits de « Moyo Piano » pour une pub : à vérifier par l'utilisateur. ElevenLabs en offre gratuite : pas d'usage
  commercial, refaire la prise sur un abonnement payant avant diffusion ; ~5 700 crédits jusqu'au 15 janv. (jamais
  relancer une génération pour réessayer). HeyGen : la clé API des Network secrets (vide) masque la connexion par code. Plus de Magnific ; Higgsfield presque vide (Seedream 5.5 accepté).
- Le dépôt est public : le PDF de stratégie du client, la V13, le teaser source, l'affiche GoBot des bracelets (elle
  porte le numéro), la capture WhatsApp d'origine (prix d'un autre événement : `gobot/sources/`) et toute musique
  restent hors de git.
- Jamais les images du teaser WeLovEya (autre partenaire, filigrane TikTok). Affiche de Rick Ross : « 26 DEC 2026 » seul, telle quelle.
- Poppins dans Playwright : en data URL. HyperFrames remplace « Inter » par la sienne : la nôtre est `GoInter`.
