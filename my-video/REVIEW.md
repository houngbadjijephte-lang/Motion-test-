# Revue : maquette Fitness Park « À ton heure »

Rendu : `out/fitness-park-maquette-30s.mp4` (1080x1920, 30 i/s, 30 s, muet).

## Choix créatifs

- Concept et script repris de `../script-fitness-park.md`, sans autre piste de scénario.
- L'horloge à palettes mécaniques porte le film ; la nuit est un fond jaune qui baisse (#3A3307), pas un fond sombre ajouté.
- Les « photos » sont des illustrations provisoires étiquetées ; logo, QR, prix et horaires sont des emplacements marqués « XX » ou en pointillés. Un bandeau « Maquette » reste affiché pendant tout le film.
- Mise en page alignée à gauche sur x = 120 px, dans la zone sûre Reels/TikTok/Shorts.

## Mesuré et regardé

- `check` : 0 erreur. Images regardées à 0 ; 5,9-6,3 ; 8 ; 10,1-10,3 ; 14,1-14,3 ; 17,9-19,5 ; 21 ; 22,7-23,9 ; 26,9-29,75 s.
- Corrigé pendant la revue : JSON des variables cassé par une apostrophe ; légende de 22:30 sous la zone sûre Reels ; étiquette du panneau musculation cachée par le rack ; photo musculation visible avant la bascule de 6 s.
- Rien n'a été écouté : le film n'a pas de son.

## Avertissements gardés

- `film_silent` : aucune source de musique ici (pas de compte HeyGen). À ajouter avec la musique de la marque ou un morceau libre de droits.
- `first_frame_empty` : fausse alerte. L'horloge est affichée dès la frame 0, mais ses demi-palettes sont exclues de l'audit de mise en page (`data-layout-ignore`) parce qu'elles se chevauchent par construction.
- `timeline_track_too_dense` : la scène `hours` a 8 éléments minutés ; laissé tel quel pour garder les quatre heures dans un même fichier.

## Plus faible

- La moitié basse de l'écran reste vide : c'est la zone couverte par l'interface des réseaux, mais la vignette paraît haute.
- Environ 0,2 s presque vide vers 26,9 s, entre la sortie de l'étiquette prix et l'arrivée du logo.
- Les illustrations sont des bouche-trous : la vraie version demande les photos du club.
