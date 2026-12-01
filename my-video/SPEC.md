# Fitness Park : « À ton heure » en motion design 3D

GOAL:    en 20 s, le spectateur associe Fitness Park à « ton heure », voit l'offre et le logo.
OUTPUT:  HyperFrames, 1080 x 1920, 30 fps, rendu out/fitness-park-3d-20s.mp4.
TIME:    20 s = 600 frames. Musique HeyGen 24884c69 (124,1 bpm), prise à 3,90 s du morceau : 0,484 s par temps.
         Temps forts (temps de la vidéo) : B6 2,885 · B12 5,785 · B18 8,695 (bascules) ; B23 11,115 (sortie horloge) ;
         B24 11,595 (drop du morceau = l'étiquette offre touche) ; B32 15,465 · B33 15,945 · B34 16,435 (pièces du logo) ;
         B35 16,915 (appel à l'action).

LOOK:    palette du logo fourni : fond dégradé #070B0F -> #0B2E36 -> #004250, halos bleu canard flous qui dérivent (réf. Spotify).
         Blanc #FFFFFF pour le texte ; jaune #FDD700 pour un seul élément par plan (chiffres de l'horloge, étiquette, chevron).
         Type : Inter 900, -3 % d'interlettrage en grand, 700/400 pour les petits textes.
         Cartes en verre : blanc 10 %, flou d'arrière-plan 24 px, saturation 160 %, liseré haut blanc 22 %, rayon 32 px.
         3D (Three.js r158 local) : horloge à palettes 5,25 x 1,9 unités, boîtier gris acier, palettes #202428, chiffres jaunes ;
         sol sombre à 62 % avec reflet miroir, fondu radial ; lumière clé chaude haut-gauche, contre-jour bleu, ambiance canard.
         Logo reconstruit : tuile arrondie dégradée, barre et chevron blancs, chevron jaune, extrudés 0,22.
OBJECTS: horloge à palettes (4 palettes, deux-points jaunes, charnière visible) ; sol miroir ; étiquette prix jaune percée ;
         logo Fitness Park en volume.
MOTION:  ressorts amortis critiques (sans rebond) ; seule l'étiquette rebondit une fois.
         Bascule : demi-palette haute 0,13 s qui tombe vers la caméra, basse 0,2 s qui se rabat ; palettes décalées de 0,06 s ;
         la première palette touche sur le temps fort, avec un clac.
         Caméra : orbite lente -16° -> +12° sur 0-11 s, recul 23 -> 25,5 ; logo : rotation -7° -> +6°, avancée 25 -> 23,5.
         Cartes : matérialisation flou 10 -> 0 px + échelle 0,94 -> 1 en 0,4 s ; sortie 0,16 s.
SHOTS:   0-2,9 s     06:00 en 3D dès la frame 0 ; carte « Avant le boulot. » à 0,96 s.
         2,9-5,8     bascule 12:30 sur le temps ; carte « Séance express. »
         5,8-8,7     19:00 ; « Cours collectif. »
         8,7-11,1    22:30 ; la lumière baisse (nuit) ; « Le club rien que pour toi. »
         11,1-15,4   l'horloge part vers le haut ; l'étiquette « [Offre] » tombe et touche sur le drop ; conditions dessous.
         15,4-20     le logo se construit en 3D, pièce par pièce sur les temps ; « Trouve ton club sur [site du club] » + mentions.
         Texte dans x 120-780, y 288-1248 ; objets 3D centrés sur x = 450.
SOUND:   musique 0,7 ; clacs (click.mp3) +4 dB sur chaque palette qui touche ; souffle court à la sortie de l'horloge ; pop à l'impact.
BANNED:  néons, particules, dégradés violets ; rebond hors étiquette ; tout en fondu-montée ; logo dans un coin ;
         interfaces produit inclinées ; texte qui bouge pendant la lecture.
QA:      0 ; 1,5 ; 2,95 (bascule) ; 4,5 ; 7,5 ; 10 ; 11,6 (impact) ; 13,5 ; 16,5 ; 19,5 s ; lisibilité à 360 px ; son mesuré.
