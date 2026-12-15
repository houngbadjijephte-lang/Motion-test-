# GoBot × WeLovEya · vidéo bracelet livré (V14)

- GoBot (paiement de tickets sur WhatsApp) est partenaire officiel du festival WeLovEya (26 et 27 déc. 2026).
- La vidéo remplace la V13 d'un autre prestataire, refusée par le client (vert, trop chargée, voix IA, son).
- Brief : `gobot/BRIEF.md` (copie) ; référence vivante : https://claude.ai/artifact/SdydqTwxbkGTJkKKxJbcfM
- Bible : https://claude.ai/artifact/5LKpFT7nuAFw4j6QtptKR2 (slug `231747fc-fd7b-48cf-a2da-d5527833f101`),
  fichiers dans `gobot/bible/`.
- Format : environ 60 s, 9:16, 8 scènes. Grille de la musique : `gobot/music/score.json`.

## État · 15 déc. 2026

- Fait : analyse (dans le brief), bible de style publiée, dossier `gobot/` préparé comme `zeroh/` (rien d'animé,
  voir `gobot/REVIEW.md`), visuels officiels des 6 artistes reçus (`gobot/assets/artistes/`, ordre du film).
- En attente : validation de la bible par le client ; son tendance des scènes 3 à 8 (envoyé par l'utilisateur).
- Ensuite : à réception du son, recaler les scènes 3 à 8 sur sa grille (« Ton bracelet, livré. » et le bip sur
  ses relances, fin vers 60 s), puis storyboard, une vraie image par scène (8 images).

## Décisions

- Minimalisme extrême : une idée par écran, 7 mots max, fonds bleu nuit #1B2A5C et blanc, rouge #D9363E pour un
  seul détail, cyan #3FD0F0 pour le bip seulement. Poppins Bold et Medium.
- Raccords : coupe franche, morph d'aplat ou cut-the-curve. Pas de whip ni de flou. Aucun bruitage.
- Scènes 1 et 2 sur le son WeLovEya, sans boucle (temps fort 3,897 s sur L2B, dernière frappe 14,24 s).
  Scènes 3 à 8 sur un son tendance choisi par le client. La boucle de 60 s est abandonnée.
- Artistes, dans cet ordre : L2B, Triangle des Bermudes, Offset, Rick Ross, Tiakola, Niska.
- Voix : ElevenLabs, accent français standard (pas béninois), faite par l'utilisateur.
- On utilise le son du teaser, jamais ses images (annonce d'un autre partenaire, filigrane TikTok).
- Le son WeLovEya est versionné dans git : l'utilisateur l'a décidé (GoBot est partenaire officiel).
- Numéro WhatsApp au format 10 chiffres (Bénin, depuis nov. 2024), à confirmer.
- Bracelet (15 déc., demande du client) : jamais les vrais bracelets, ni photo ni couleurs (risque de contrefaçon).
  Le film montre un bracelet dessiné, marqué WeLovEya, aux couleurs du film. Pistes montrées : A trait (recommandée),
  B aplat, C colis ; choix en attente. Les modèles 3D aux couleurs GoBot ont été refusés (jugés laids).

## À recevoir du client

- Son tendance, logos HD (le logo de `gobot/assets/` vient de la V13), mascotte
  tenant un bracelet si elle existe (le bracelet du film reste dessiné). Visuels d'Offset et Rick Ross plus nets
  (captures deux fois moins détaillées).
- Confirmations : numéro, « Mobile Money » ou « Moov Money », zones et date limite de livraison.

## Construire

- Les temps vivent dans `gobot/music/score.json` (bloc `scenes`) ; `python3 tools/gen/film.py` réécrit
  `index.html` et les 8 scènes. Modifier `tools/gen/`, jamais `compositions/*.html` à la main.
- Grille d'un son : `python3 music/grille.py son.wav` (tempo lu en mesure, délai d'analyse corrigé). Le son tendance
  va dans `gobot/assets/song/`, ignoré par git.
- Storyboard : `python3 storyboard/build.py`, images prises dans les compositions, vers `bible/sb/`.

## Pièges

- Le dépôt est public : le PDF de stratégie du client (confidentiel), la V13 et le teaser source restent hors de git.
- Les visuels artistes sont des captures Instagram : icônes de l'interface en bas, sur la bande des sponsors.
  Recadrer au-dessus. Celui de Rick Ross porte « 26 DEC 2026 » seul (les autres « 26 & 27 DEC ») : tel quel.
- Ne jamais écrire ni montrer les couleurs des vrais bracelets : ni dans le dépôt (public), ni dans la bible.
