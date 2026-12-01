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
- `contrast_aa_failure` sur l'étiquette à 14,444 s : elle est en plein fondu de sortie, pas un état de lecture.
- `composition_file_too_large` / `timeline_track_too_dense` : la scène 3D tient en un fichier pour garder l'état de l'horloge,
  du logo et de leurs reflets ensemble.

## Plus faible

- Le reflet du logo passe sous « Trouve ton club. » : lisible, mais moins net qu'un fond uni.
- Le mixage est un peu bas ; à normaliser une fois les vrais textes posés.

## Données Fitness Park utilisées (fichier « Données Marketing Commerciales »)

- Retenu : « plus de 250 clubs » (page Fitness Park Group – Advertising, consultée en 2026), sur l'étiquette qui tombe au drop.
- Écarté : 360 €/an (étude de cas TikTok, janvier 2022 : prix historique, pas une offre actuelle) ; group.fitnesspark.com
  (site corporate pour annonceurs, pas un site d'adhésion) ; signature de campagne 2025 (création d'une autre agence) ;
  KPI de campagnes (vues, ventes, ROI), inutiles à l'écran.
- Conséquence : sans offre, plus de conditions ni de mentions légales ; la fin dit « Trouve ton club. » et compte sur
  le bouton d'action de la pub. Vérifier le nombre de clubs avec la marque avant diffusion.

## Règles motion-doctrine / cut-the-curve appliquées

- Sens dominant : la DROITE (les chevrons du logo = « avancer »), au lieu de la gauche par défaut.
- Cartes 06:00 -> 12:30 -> 19:00 -> 22:30 : cut-the-curve vers la droite, ±230 px, power4.in / power4.out
  symétriques, fondu de sortie qui s'éteint 0,02 s avant la coupe, entrée allumée à 0,35 en plein vol,
  zéro chevauchement ; la coupe tombe sur la palette qui la déclenche (causalité).
- Chaîne de montée (vecteur réservé « conclusion ») : horloge + carte sortent vers le haut sur le drop (11,595 s),
  l'étiquette arrive par le bas (seul dépassement du film, back.out 1.5), ressort par le haut à 14,495 s,
  le logo monte à son tour avec son reflet et un halo qui monte avec lui. Plus de changement d'axe ni de sens.
- Plus de flottement décoratif : la dérive des halos est remplacée par une lumière qui avance d'un cran
  vers la droite à chaque heure (courbe « nudge » 10/65/25).
- Immobilité avant le climax : la caméra arrive à 10,6 s et tient jusqu'à 11,295 s (0,7 s).
- Étiquette : révélation en deux temps (compteur 0 -> 250, puis « Plus de ») ; fin en cascade mot par mot.
- ledger.json décrit les quatre raccords DOM. Le vérificateur seam-gate.mjs n'a pas pu les mesurer ici
  (il ne trouve pas les éléments des sous-compositions dans l'aperçu local) : raccords vérifiés à l'image,
  à cut -0,1 / +0,03 / +0,15 s. Le raccord vers le logo est en 3D, vérifié à l'image aussi.
