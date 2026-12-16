# GoBot × WeLovEya · vidéo bracelet livré (V14)

- GoBot (paiement de tickets sur WhatsApp) est partenaire officiel du festival WeLovEya (26 et 27 déc. 2026).
- La vidéo remplace la V13 d'un autre prestataire, refusée par le client (vert, trop chargée, voix IA, son).
- Brief : `gobot/BRIEF.md` (copie) ; référence vivante : https://claude.ai/artifact/SdydqTwxbkGTJkKKxJbcfM
- Bible : https://claude.ai/artifact/5LKpFT7nuAFw4j6QtptKR2 (slug `231747fc-fd7b-48cf-a2da-d5527833f101`),
  fichiers dans `gobot/bible/`.
- Format : 60 s pile, 9:16, 8 scènes. Grille de la musique : `gobot/music/score.json`. Revue : `gobot/REVIEW.md`.

## État · 16 déc. 2026

- Fait : analyse, bible, bracelets 3D (15 déc.), son (16 déc.). Direction (16 déc.) : 3 vidéos de référence (UI produit,
  widgets, vrai iPhone), démo sur la capture WhatsApp de l'utilisateur en scène 4 (fiche retouchée, `tools/whatsapp.py`).
  16 déc. : studio clair a (`GOBOT_LOOK=a`), scène 5 a, aperçu validé, décor continu (`tools/gen/decor.py`).
- Voix off (16 déc.) : Hugo refusée (« fait trop IA ») ; HeyGen sans crédits API ; refaite sur ElevenLabs avec Kev (« voix 2 »
  des essais, choisie par l'utilisateur). « L2B » tel quel ; « VIP » à l'anglaise, écrit « Vi-Aïe-Pi » (l'utilisateur). Film à écouter.

## Décisions

- Studio clair (16 déc., l'utilisateur ; remplace les fonds bleu nuit et blanc) : titres courts en bleu nuit #1B2A5C
  avec un mot en rouge #D9363E, tuiles blanches et bleu nuit, cyan #3FD0F0 (bip) ; Poppins ; style dans `tools/gen/look.py`.
  Démo : la capture WhatsApp de l'utilisateur (« Digital Sales »), fiche WeLovEya sans prix ni heures.
- Bande son (16 déc., l'utilisateur) : tout le beat de « Moyo Piano » (Moyo SWRLD), voix retirée à tout prix
  (Demucs), tel quel de 0 s, coupé à 60 s pile sans bruit à la fin. Coupes franches sur le beat ; aucun bruitage.
- Mélange (16 déc., l'utilisateur) : musique en fond à -12 dB (`volume_film` 0,25) sous la voix off. Voix (16 déc.,
  « Utilise la voix 2 ») : Kev, ElevenLabs v4, prise dyn-a « plus dynamique » (16 déc.) ; master -14 LUFS.
- Temps (113 BPM, mesure 2,124 s, mesure 0 sur 2,067) : coupes 4,191 · 14,81 · 19,057 · 27,552 · 33,923 · 42,418 ·
  48,79 ; « Ton bracelet, livré. » sur 31,803, le bip sur 36,047, le numéro sur 53,037 ; dernière frappe 59,409.
- Artistes, un tous les 2 temps (avant : 3, « trop d'espaces », 16 déc.) : L2B, Triangle des Bermudes, Offset, Rick Ross,
  Tiakola, Niska ; puis la grille sous « Et ce n'est pas fini. » de 10,56 à 14,81 s. Affiches téléchargées (16 déc.), carte recadrée au-dessus des sponsors.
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
  `music/montage.py` (hors git) ; voix : `music/voix-temps.py` puis `music/voix.py` ; master : `music/master.sh` ; bracelets :
  `tools/bracelet/render.cjs` ; détails dans `REVIEW.md`.

## Pièges

- Droits de « Moyo Piano » pour une pub : à vérifier par l'utilisateur. ElevenLabs en offre gratuite : pas d'usage
  commercial, refaire la prise sur un abonnement payant avant diffusion ; ~6 800 crédits jusqu'au 15 janv. (jamais
  relancer une génération pour réessayer). HeyGen : la clé API des Network secrets (vide) masque la connexion par code. Plus de Magnific ; Higgsfield presque vide (Seedream 5.5 accepté).
- Le dépôt est public : le PDF de stratégie du client, la V13, le teaser source, l'affiche GoBot des bracelets (elle
  porte le numéro), la capture WhatsApp d'origine (prix d'un autre événement : `gobot/sources/`) et toute musique
  restent hors de git.
- Jamais les images du teaser WeLovEya (annonce d'un autre partenaire, filigrane TikTok).
- L'affiche de Rick Ross porte « 26 DEC 2026 » seul (les autres « 26 & 27 DEC ») : telle quelle.
- Poppins dans Playwright : en data URL. HyperFrames remplace « Inter » par la sienne : la nôtre est `GoInter`.
