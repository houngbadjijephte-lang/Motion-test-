# Revue : Fitness Park « À ton heure » en motion design 3D

Rendu : `out/fitness-park-3d-20s.mp4` (1080x1920, 30 i/s, 20,0 s). Planche : `out/frames-3d/planche.jpg`.
Plan validé en séance grill-me (Q1-Q14) ; style Apple (ressorts amortis, verre, Inter serrée) d'après les trois références.

## Choix créatifs

- Horloge à palettes en vraie 3D (Three.js r158 en local), sol sombre avec reflet, caméra en orbite lente.
- Palette et logo repris du fichier fourni : dégradé #070B0F -> #004250, blanc, jaune #FDD700. Logo reconstruit en volume
  depuis les sommets mesurés sur l'image (tuile, barre, deux chevrons), assemblé sur trois temps forts.
- Musique HeyGen 24884c69 entrée à 3,90 s : le drop du morceau tombe à 11,595 s, au moment où l'étiquette offre touche.
- Pas de photo de salle : les cartes en verre portent les légendes ; l'horloge et le logo suffisent à l'image.

## Mesuré

- `check` : 0 erreur. Clacs de la première bascule à 2,89 / 2,95 / 3,01 s (temps fort 2,885 s). Pic -1,1 dBTP, sans saturation,
  -19,6 LUFS intégrés (un peu sous la cible -16 à -14 des réseaux). Le son a été mesuré, pas écouté.
- Images regardées : 0 ; 1,5 ; 2,95 ; 4,5 ; 7,5 ; 10 ; 11,65 ; 14,4 ; 15,7 ; 16,5 ; 19,5 s, puis la planche du rendu.

## Avertissements gardés

- `console_warning` : Three.js r158 en script classique (déprécié, mais seul format chargeable sans module ici) ;
  extension de compilation parallèle absente du rendu logiciel.
- `outside_safe_zone` sur « [Offre] » : l'étiquette est à y 560-890 sur toutes les images regardées ; signalé au moment de
  sa sortie vers le haut.
- `composition_file_too_large` / `timeline_track_too_dense` : la scène 3D tient en un fichier pour garder l'état de l'horloge,
  du logo et de leurs reflets ensemble.

## Plus faible

- Le reflet du logo passe sous « Trouve ton club sur… » : lisible, mais moins net qu'un fond uni.
- Le mixage est un peu bas ; à normaliser une fois les vrais textes posés.
- Champs encore vides : [Offre], [Conditions de l'offre], [site du club], [Mentions légales] (variables des scènes offer et end).
