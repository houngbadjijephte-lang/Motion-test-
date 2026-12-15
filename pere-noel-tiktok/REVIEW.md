# REVIEW : « Père Noël & Cie », version TikTok (9:16)

40,5 s, 1080 x 1920, 30 i/s. Rendu : `renders/pere-noel-cie-tiktok-40s.mp4`.
Même film que `../pere-noel` (même plan 3D, même voix, même musique, mêmes bruitages), recomposé pour le vertical.

## Ce qui change par rapport au 16:9

- **Le monde 3D n'est pas recadré dans la vidéo horizontale : il est rendu en 1080 x 1920.**
  - `compositions/stage.html` est une copie identique à l'octet de `../pere-noel/compositions/stage.html`. Le fichier lit la taille de l'image sur son hôte dans `index.html`, puis passe en mode vertical si l'image est plus haute que large.
  - Les copies sont volontaires : le bundler de HyperFrames ignore les liens symboliques. Git ne stocke qu'une fois les fichiers identiques (scène, voix, musique, bruitages, police).
  - Après une modification du monde 3D : `cp ../pere-noel/compositions/stage.html compositions/` et `cmp` pour vérifier.
- **Recadrage plan par plan** (`VKEYS` dans `stage.html`).
  - Chaque plan du 16:9 est élargi d'un facteur `m` (1,5 à 2,5), et son centre est placé à `(px, py)` sur l'image 1080 x 1920.
  - Les clés s'enchaînent pendant que la caméra bouge déjà, donc le recadrage ne se voit jamais comme un mouvement à part.
  - Choix notables :
    - le paquet est placé haut au début pour que les sous-titres restent dessous ;
    - le hangar descend en bas de l'image pendant le chiffre, pour que le texte se lise sur la neige ;
    - le plan est assez large pour montrer l'enseigne entière (9,25 → 10,75 s) ;
    - le traîneau monte pour dégager « chargé, ».
- **Titres** dans la zone que TikTok laisse libre (y 288 à 1248 ; x 120 à 888, puis 120 à 780 sous y 840).
  - Le chiffre est centré en haut : 108 px, puis 52 et 100 px.
  - Sur la carte de fin, le paquet est au-dessus et le nom en dessous, sur deux lignes (« Père Noël » / « & Cie », 124 px). Le nom sort de sous le paquet quand celui-ci se pose, puis la signature apparaît.
- **Sous-titres incrustés** (`compositions/captions.html`, 23 groupes), pour qui regarde sans le son.
  - Encre sur pastille crème, 58 px. « emballé, trié, chargé, décolle » passent à 84 px.
  - Les sous-titres sont posés en bas de la zone libre (bord bas à y 1240).
  - La dernière réplique (« Père Noël et Compagnie ») n'est pas sous-titrée : la carte de fin l'écrit déjà.

## Ce qui a été mesuré, ce qui a été seulement regardé

- **`check --safe-zone tiktok`** : 0 erreur.
- **Calage des sous-titres.** Whisper (small, fr) a retrouvé le texte, mais ses horaires de mots étaient faux jusqu'à 1 s.
  - Les groupes sont calés sur les pauses mesurées dans chaque prise de voix (silencedetect −38 dB, 0,12 s).
  - À l'intérieur d'une phrase sans pause, le temps est réparti selon la longueur des mots : jusqu'à environ 0,15 s d'écart possible.
- **Regardé image par image** :
  - 0 / 1,5 / 3 s (tampon, étiquette) ;
  - 4,2 / 5,5 / 7,9 s (chiffre) ;
  - 9,5 / 10,4 / 11,5 s (enseigne) ;
  - 13,5 → 16,9 s (emballé, trié, chargé) ;
  - 18,5 / 19,7 / 20,6 s (décollage, nuages) ;
  - 21,5 → 25,8 s (cheminées) ;
  - 27,2 → 31,4 s (coupe, conduit, sapin) ;
  - 33 → 36,5 s (ville, repli) ;
  - 37,3 / 38,6 / 40,25 s (carte de fin).
- **Le 16:9 n'a pas bougé.** Deux images (9,5 et 39,5 s) reprises après la modification de `stage.html` donnent 40 à 43 dB de PSNR face au MP4 livré, soit l'écart de compression seul.
- **Rendu final** : 40,5 s, 1 215 images, 1080 x 1920, H.264 + AAC 48 kHz, 39,7 Mo, 18 min 41 s de calcul (WebGL logiciel).
  - Image : sept images extraites du MP4 (0 / 5,5 / 9,8 / 15,9 / 22,5 / 29,8 / 39,5 s), conformes aux snapshots.
  - Son : −14,1 LUFS intégrés, crête −1,1 dBFS, plage de loudness 8,9 LU, comme le 16:9.
- **Son** : même mixage que le 16:9, pas réécouté.

## Plan le plus faible, et ce que je changerais avec plus de temps

- **Le rythme reste celui du 16:9** : des plans de 2 à 5 s, plus lents que l'usage sur TikTok (1 à 2 s). Il est calé sur la voix et la musique. Pour vraiment accélérer, il faudrait un nouveau montage de la voix.
- **La composition est décalée vers la gauche** (centre vers x 450 à 520) pour éviter la colonne de boutons de TikTok. Sans l'interface de l'appli par-dessus, la carte de fin paraît un peu à gauche.
- **Le repli de la ville (vers 36,1 s)** garde le défaut noté dans `../pere-noel/REVIEW.md`.

## Avertissements gardés volontairement

- **`outside_safe_zone` et `line_unread`** sur `#stat-strip-*` : ce sont les chiffres des rouleaux déjà sortis par le haut de leur colonne, donc masqués. Le nombre final est entièrement dans la zone libre.
- **`dead_stretch` (24,75–29,25 s)** : faux positif. L'outil lit le DOM, mais toute l'image est un canvas WebGL qui change à chaque image.
- **`timeline_track_too_dense`** : les 23 groupes de sous-titres restent dans un seul fichier, pour former une seule piste de sous-titres dans l'éditeur.
- **`composition_file_too_large`** et **`console_warning`** : mêmes raisons que dans le 16:9.
