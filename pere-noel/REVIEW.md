# REVIEW : « Père Noël & Cie : Le Colis n°1 »

40,5 s, 1920 x 1080, 30 i/s. Rendu : `renders/pere-noel-cie-40s.mp4`.

## Choix créatifs

- **Un seul plan continu en vraie 3D isométrique.** Three.js avec caméra orthographique (35,26° / 45°), sans aucune coupe.
  - On suit un paquet rouge de l'atelier jusqu'au pied du sapin d'Inès.
  - Seul raccord caché : le passage atelier → ville, masqué par les nuages vers 20,6 s.
- **Le paquet est le fil rouge**, au sens propre : le rouge est réservé au paquet, au traîneau et au « & » du logo.
  - Son étiquette « Inès · 7 ans / Lyon » est imprimée par le tampon à 0,40 s.
  - On la retrouve sur le panneau d'aiguillage « LYON ».
  - Elle reste lisible jusque sur la carte de fin, où le paquet devient le logo.
- **L'image ne répète pas la voix.**
  - Sur « deux milliards d'enfants », l'écran affiche « 2 000 000 000 colis à livrer ».
  - Sur « une seule nuit », il affiche « en 1 nuit ».
  - Sur « emballé, trié, chargé », on voit le nœud jaillir, le pousseur envoyer le paquet vers la voie LYON, puis le paquet tomber dans la hotte.
- **Le récit suit la musique.**
  - L'enseigne s'allume lettre par lettre sur l'entrée de la musique (9,09 s).
  - Six cheminées sont livrées, une par temps.
  - Le paquet descend le conduit en cinq paliers, un par coup de timbale (28,42 → 30,36 s).
  - L'atterrissage sous le sapin coïncide avec le grand tutti (31,35 s), qui est une coupe dans le morceau.
- **Fin** : la ville reliée par la route d'or se replie et s'enfonce dans la neige à l'aube. Le paquet saute et se pose à côté du mot-symbole.

Pistes non retenues (voir `STORYLINES.md`) : B « Zoom infini » et C « La tournée, version 2.0 ».

## Ce qui a été mesuré, ce qui a été seulement regardé

- **`check`** : 0 erreur. Mise en page, contraste et audio OK.
- **Regardé image par image** (snapshots) :
  - le tampon (0,45 s) ;
  - le recul (5 s) ;
  - la nuit et « en 1 nuit » (7,95 s) ;
  - l'enseigne (9,5 s) ;
  - la séquence 12,6 → 17,6 s, en 10 images ;
  - le décollage (19,7 s) ;
  - les nuages (20,6 s) ;
  - les cheminées (22,5 s) ;
  - la coupe de la maison (27–27,5 s) ;
  - le conduit (29,4 s) ;
  - le sapin (31,4 / 31,9 s) ;
  - la ville reliée (34,6 s) ;
  - le repli 34,6 → 37,4 s ;
  - la carte de fin (38,6 / 39,5 / 40,25 s) ;
  - la planche téléphone à 360 px.
- **Rendu final** : 40,5 s, 1 215 images, H.264 + AAC 48 kHz, 44,8 Mo, 18 min de calcul (WebGL logiciel).
  - Image : cinq images extraites du MP4 (0,45 / 9,5 / 22,5 / 31,5 / 39,5 s), conformes aux snapshots.
  - Son du mixage : −14,1 LUFS intégrés, crête vraie −1,1 dBFS, plage de loudness 8,9 LU.
- **Son : mesuré, pas écouté.**
  - Voix : −17,4 LUFS, jouée à 0,85.
  - Musique : automatisée à 0,34 sous la voix, 0,8 sur la respiration et le tutti.
  - Chaque bruitage est calé sur son pic mesuré.
  - Personne n'a écouté le mixage : à vérifier à l'oreille.

## Plan le plus faible, et ce que je changerais avec plus de temps

- **Le repli de la ville (35,2 → 36,4 s).** Il fonctionne en mouvement, mais vers 36,1 s il reste pendant 2 ou 3 images des arêtes de toits aplatis et des lampadaires à moitié repliés.
  - Avec plus de temps : faire s'envoler les maisons vers le haut, comme un livre pop-up qui se referme, plutôt que de les écraser.
- **Le Père Noël est petit et souvent vu de dos**, puisque le traîneau file vers le haut de l'image.
  - Il se retourne pour regarder le paquet arriver (16 s) et pour saluer au-dessus de la ville (21 s).
  - Un plan plus serré sur lui manque.
- **La route d'or** du plan « système » (34,5 s) reste fine à l'échelle de la ville entière.

## Avertissements gardés volontairement

- **`dead_stretch` (0–3,75 s, 8,75–37 s)** : faux positif. L'outil lit le DOM, mais toute l'image est un canvas WebGL qui change à chaque image.
- **`line_unread` sur les chiffres** : ce sont les rouleaux de la machine à sous. Les chiffres qui défilent ne sont pas faits pour être lus ; le nombre final reste 3,5 s à l'écran.
- **`composition_file_too_large`** : le monde 3D tient dans un seul fichier (`compositions/stage.html`), avec une horloge et une caméra uniques pour tout le film.
- **`console_warning`** : avertissement de dépréciation de `three.min.js` (r158, fourni localement) et absence de compilation parallèle des shaders sous SwiftShader. Sans effet sur le rendu.

## Fichiers

- `compositions/stage.html` : le monde 3D, la caméra et la lumière (soir → nuit → aube). Il sert aussi à la version TikTok (`../pere-noel-tiktok`, copie identique) : il lit la taille de l'image sur son hôte et recadre chaque plan en 9:16 (`VKEYS`).
- `compositions/titles.html` : le chiffre et la carte de fin. Textes modifiables en variables : `stat-unit`, `stat-night`, `tagline`.
- `index.html` : les deux scènes, 12 répliques de voix off, 2 clips de musique et 18 bruitages.
- `assets/vo/alt/` : prises complètes des voix Algieba et Achird (voix masculines).
- `assets/music/alt-lyria-b.mp3` : seconde musique, non utilisée.
