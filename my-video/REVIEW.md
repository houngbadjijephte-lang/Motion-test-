# Revue : Fitness Park « À ton heure » (production, médias en attente)

Rendu : `out/fitness-park-30s.mp4` (1080x1920, 30 i/s, 30,0 s, piste son = bruitages seuls).
Images de contrôle : `out/frames/frame-{1,8,16,25,29}s.png` et la planche `out/frames/planche-1-8-16-25-29s.jpg`.

## Médias manquants

`assets/fitness-park/` n'existe pas : aucun des six fichiers n'a été fourni.

- `cardio.jpg`, `musculation.jpg`, `cours-collectif.jpg`, `club-soir.jpg` et `logo.svg` sont remplacés par des aplats portant le nom du fichier.
- `musique.mp3` : pas de musique. Les bascules et le pop sont des bruitages Pixabay fournis avec le skill media-use (`assets/sfx/`).

Pour brancher les vrais fichiers : dans `compositions/hours.html`, remplacer chaque `.hp-plate` par un `<img src="assets/fitness-park/….jpg">` plein cadre (object-fit: cover) ; dans `compositions/close.html`, remplacer `#close-logo` par le logo. Ajouter la musique en `<audio>` dans `index.html`, puis vérifier avec `hyperframes beats` que la grille de 125 bpm tombe sur ses temps forts (et la décaler sinon).

## Choix pris à ta place

- Charte laissée en `{…}` dans la demande : principale #FFD100, secondaire #FFFFFF, titres Archivo Black. Variables `primary` et `secondary` dans `index.html`, police dans `--title-font`.
- Champs du script non remplis : affichés entre crochets ([XX h], [jours], [Offre], [Conditions de l'offre], [site du club], [Mentions légales]), modifiables en variables dans `compositions/close.html`.
- « 12:30 · Séance express. » : l'heure est portée par l'horloge, la légende garde le reste, pour ne pas afficher l'heure deux fois. Idem pour 19:00 et 22:30.
- La colonne « Visuel » cite une adresse du club, absente de la colonne « Texte à l'écran » : non affichée.
- Le bandeau « Maquette » de la version précédente est retiré, puisque la demande fixe les textes exacts.

## Mesuré

- `check` : 0 erreur. Clacs des bascules mesurés dans le rendu à 5,76 / 9,61 / 13,45 s (temps forts de la grille), défilement 17,29-18,51 s, pop à 23,33 s. Pic -4 dBTP, sans saturation. Intensité -25 LUFS : normal pour des bruitages seuls, à remesurer une fois la musique ajoutée (cible -16 à -14 LUFS).
- Conditions visibles 3,4 s, mentions légales 3,2 s. Tailles : 48 px minimum, 34-36 px pour conditions et mentions, chiffres 170 px puis 102 px.
- Le son a été mesuré, pas écouté.

## Avertissements gardés

- `first_frame_empty` : fausse alerte. 06:00 est affiché dès la frame 0, mais les demi-palettes sont exclues de l'audit de mise en page parce qu'elles se chevauchent par construction.
- `timeline_track_too_dense` : la scène `hours` a 9 éléments minutés ; gardée en un fichier pour lire les quatre heures d'un coup d'œil.

## Plus faible

- Pendant les fondus de 0,25 s, les noms des deux aplats se superposent ; disparaît avec de vraies photos.
- Le tiers bas reste noir sur les écrans offre et fin (zone couverte par l'interface des réseaux).
