# Fiverr · lancement

- But : vendre des films de marque verticaux, calés sur la musique, aux marques de mode et de lifestyle. Gig 1 : le
  film de marque ; gig 2 : l'animation de logo, pour les premiers avis. Démarchage Instagram en parallèle.
- Identité : celle du showreel (encre #121212, papier #EFEBE4, signal #FF4F12, Archivo Black et Inter), sans nom.
- Les prix et les textes de gig restent hors de git (dépôt public).

## État · 7 déc. 2026

- Fait : les 3 images du gig (`fiverr/out/gig-g1..g3.jpg`, 1280 × 769 rendues en 2×), le storyboard de la vidéo
  du gig (`fiverr/out/storyboard-video-gig.jpg`, 7 plans, 30 s, 16:9). À valider.
- Ensuite : composer la musique (originale, 120 BPM, un temps = 0,5 s), puis animer la vidéo en HyperFrames.

## Règles

- Aucune musique sous label dans ce que Fiverr publie ; aucun contact ni lien dans les images et la vidéo.
- Films montrés : Zeroh, JLOG, Wura. L'accord de chaque client est à confirmer avant publication.

## Construire

- `node render.cjs <page.html> <dossier> [échelle]` rend chaque `<section>` en PNG. Pages : `images.html`,
  `storyboard.html`. Images sources extraites des rendus dans `src/`.
