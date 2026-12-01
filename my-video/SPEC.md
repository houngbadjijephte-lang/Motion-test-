# Fitness Park : « À ton heure » (version de production, médias en attente)

GOAL:    le spectateur comprend que le club s'adapte à ses horaires, retient l'offre et où s'inscrire.
OUTPUT:  HyperFrames, 1080 x 1920, 30 fps, rendu my-video/out/fitness-park-30s.mp4.
TIME:    30 s x 30 fps = 900 frames. Grille 125 bpm : 14,4 frames par temps, mesure = 4 temps (1,92 s).
         Temps forts utilisés : 1,92 (photo) ; 5,76 / 9,6 / 13,44 (changements d'heure, la palette retombe sur le temps) ;
         17,28 (défilement) ; 23,04 (offre) ; 26,88 (fin). musique.mp3 absent : film sans musique,
         grille gardée pour caler le morceau quand il arrive (vérifier avec `hyperframes beats`).

LOOK:    fond noir #000. Couleur principale var(--primary) = #FFD100 (provisoire), secondaire var(--secondary) = #FFFFFF.
         Titres : var(--title-font) = Archivo Black (provisoire), très grasse. Textes courts : Inter 600-700.
         Tout texte en blanc ou en couleur principale. Minimum 48 px ; conditions et mentions 32-36 px.
         Horloge à palettes : grande 160 x 240 px par palette (chiffres 170 px), puis réduite à 60 % (chiffres 102 px).
         Palette #1E1E21 -> #18181A, liseré 2 px blanc à 14 %, charnière 3 px #000, chiffres et deux-points en couleur principale.
         Photos plein cadre ; voile noir en bas (0 -> 70 %) pour lire les légendes.
         Fichiers manquants : aplat de couleur plein cadre avec le nom du fichier en blanc.
OBJECTS: horloge à palettes ; quatre photos du club (cardio, musculation, cours collectif, club le soir) ;
         étiquette prix au contour couleur principale percée d'un trou ; logo ; emplacement de QR code.
MOTION:  aucun rebond sauf l'étiquette prix. Arrivées expo.out / power3.out ; sorties power2.in, 40-50 % plus courtes.
         Bascule : moitié haute 0,13 s power2.in, moitié basse 0,2 s power3.out, palettes décalées de 0,06 s.
         Défilement : 0,06 + 0,08 s par pas, un pas toutes les 0,19 s, retour à 06:00.
         Photos : zoom 100 -> 108 % linéaire sur toute leur durée ; fondu enchaîné 0,25 s sur le temps fort.
         Étiquette prix : chute y -1200 -> 0, rotation -12 -> -4°, 0,8 s back.out(1.4) (léger rebond).
         Flou d'entrée des textes limité à 4 px.
SOUND:   clic sec (click.mp3 / click-soft.mp3, Pixabay) à chaque palette qui retombe, pic une frame après l'image ;
         clics doux pendant le défilement ; pop (pop.mp3) quand l'étiquette touche.
SHOTS:   0-1,92 s    06:00 en grand, déjà affiché à la frame 0, sur noir.
         1,92-5,76   l'horloge monte et rétrécit en haut ; photo cardio en fondu ; « Avant le boulot. »
         5,76-9,6    12:30 ; photo musculation ; « Séance express. »
         9,6-13,44   19:00 ; photo cours collectif ; « Cours collectif. »
         13,44-17,28 22:30 ; photo club le soir ; « Le club rien que pour toi. »
         17,28-23    la photo s'efface au noir ; les palettes défilent jusqu'à 06:00 ; « Ouvert de [XX h] à [XX h], [jours] ».
         23-26,7     l'horloge sort par le haut ; l'étiquette « [Offre] » tombe ; « [Conditions de l'offre] » dessous.
         26,7-30     logo ; « Trouve ton club sur [site du club] » ; emplacement QR ; « [Mentions légales] ».
         Texte important entre y 288 et 1248 px, x 120 à 888 px (780 px sous y 840).
BANNED:  petits éléments flottant au milieu du noir (l'horloge remplit 69 % de la largeur, les photos le cadre) ;
         lueurs, néons, particules ; dégradés violet/bleu ; rebonds hors étiquette ; flou de mouvement marqué ;
         logo dans un coin ; bandeau ou texte non prévu par le script.
QA:      1, 8, 16, 25, 29 s (demandées) ; 0 s (vignette) ; 5,8 / 9,65 / 13,5 s (bascules) ; 18,6 s (fin du défilement).
