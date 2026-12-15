# Père Noël & Cie : « Le Colis n°1 », pub en motion design 3D isométrique

GOAL:    en 40 s, le spectateur suit un seul cadeau de l'atelier au pied du sapin et retient que derrière la magie
         du Père Noël il y a un système ; une entreprise voit qu'on sait raconter un process en 3D.
OUTPUT:  HyperFrames, 1920 x 1080, 30 i/s, rendu renders/pere-noel-cie-40s.mp4.
TIME:    40,5 s = 1215 frames. Voix off = horloge. Musique Lyria A (124 bpm, 0,484 s par temps) :
         film = morceau − 0,70 s jusqu'à 31,35 s (respiration du morceau à 24,57 s, coups de timbale 28,42 → 30,36),
         coupe sur l'entrée du grand tutti (morceau 39,81 s) à 31,35 s = l'atterrissage sous le sapin ; fondu 39,3 → 40,5.

LOOK:    vraie 3D isométrique : caméra orthographique en direction (1,1,1) (35,26° / 45°), lacet ±6° au plus, jamais
         de perspective. Matière pâte à modeler mate (roughness 0,85, metalness 0), arêtes biseautées 4 % de la taille.
         Palette : neige #F3F6FA, neige à l'ombre #B8C6DA, encre #13233A, rouge Père Noël #D7263D (le paquet héros,
         le traîneau, le « & » du logo, rien d'autre), or #F2B64C (ruban, route, fenêtres #FFC35C), sapin #2F6B57,
         brique #A4553F, façades crème #EADBC8 / sauge #A9C5B4 / bleu-gris #9FB4CC / terracotta #D98C6A.
         Lumière : soir (0-6 s) soleil bas chaud #FFD2A1 à gauche + ciel #BFD3F2 ; nuit (dès 6,4 s) lune #AFC3FF à droite,
         ciel #5E74A8, fenêtres émissives, halos au sol des lampadaires (décalques, pas de bloom).
         Ombres portées nettes (carte 2048, flou PCF), décalques d'ombre de contact sous chaque objet à 35 %.
         Type : Outfit 800, -2 % d'interlettrage, titres 120-150 px ; Outfit 500 pour l'étiquette et la signature.
OBJECTS: le paquet héros (cube rouge biseauté, ruban or croisé, nœud à deux boucles, étiquette blanche nouée
         « Inès · 7 ans · Lyon ») ; tapis roulants (bande sombre qui défile, rouleaux, rambardes) ; presse-tampon ;
         arche d'emballage ; aiguillage avec pousseur et panneaux de villes (Lyon, Tokyo, Dakar, Montréal, Oslo, Rio) ;
         QG avec toit rouge enneigé et enseigne à ampoules « PÈRE NOËL & CIE » ; traîneau rouge à patins dorés, hotte,
         Père Noël assis ; 4 rennes au galop (le premier au nez rouge) ; piste de décollage à feux ; nuages ;
         ville enneigée (maisons, cheminées en brique qui fument, fenêtres, sapins, lampadaires, bonhomme de neige) ;
         maison d'Inès en coupe (conduit de cheminée, cheminée, sapin décoré, tapis, fauteuil, chaussette).
MOTION:  caméra : déplacements power2.inOut 0,5-0,9 s ; fouets 0,3 s power3.inOut ; plongée power3.in ;
         recul expo.out. Arrivées expo.out / power4.out. Rebonds seulement sur les objets (paquet, nœud, rennes),
         ressort amorti 0,5. Chiffres : roulement façon machine à sous, 0,1 s par chiffre, colonnes décalées de 0,05 s.
         Rennes : galop 2,4 cycles/s, pattes avant/arrière déphasées de 0,5, tête qui suit.
SHOTS:   0-3,3      frame 0 : paquet rouge sur le tapis, étiquette vierge ; le tampon frappe à 0,40 s → « Inès · 7 ans
                    · Lyon ». Voix « Ce soir, Inès attend un cadeau. » (0,5). Caméra serrée (champ 3,2 unités) qui suit.
         3,3-6,1    recul expo.out (champ 3,2 → 34) sur une mer de paquets sur 7 tapis ; « 2 000 000 000 » roule dans
                    le coin haut gauche (4,0). Voix « Comme deux milliards d'enfants. » (4,0).
         6,1-8,1    la nuit tombe en 0,8 s (lumière, fenêtres) ; les chiffres roulent jusqu'à « 1 » + « nuit ».
                    Voix « Et il n'y a qu'une seule nuit. » (6,1).
         8,1-13,1   la caméra glisse vers le QG ; l'enseigne s'allume lettre par lettre sur l'entrée du tutti (9,09) ;
                    puis retour au paquet qui avance. Voix « Alors, chez Père Noël et Compagnie, rien n'est laissé au hasard. »
         13,1-17,4  trois verbes, trois cadrages en fouet : emballé (le nœud jaillit, 15,3) ; trié (le pousseur envoie
                    le paquet dans la voie « Lyon », 15,87) ; chargé (il tombe dans la hotte du traîneau, 16,84).
         17,4-20,9  recul sur la piste ; les feux courent ; les rennes galopent ; décollage sur « décolle » (19,6) ;
                    le traîneau monte dans les nuages qui couvrent l'image (20,3-20,9) : passage vers la ville.
         20,9-24,6  la ville de nuit ; le traîneau la traverse en diagonale et lâche un cadeau dans 6 cheminées,
                    une par temps ; chaque cheminée souffle un anneau de fumée, ses fenêtres s'allument, la route d'or se
                    trace au sol. Voix « Toit après toit… cheminée après cheminée… » (20,9).
         24,6-28,4  respiration musicale : le traîneau ralentit au-dessus de la maison d'Inès, le paquet tombe dans la
                    cheminée (26,1) ; plongée power3.in sur la cheminée ; la maison s'ouvre en coupe (toit et façades
                    se rabattent, 26,8-27,8).
         28,4-31,35 le paquet descend le conduit en 5 rebonds, un par coup de timbale ; sort de l'âtre, glisse sur le tapis
                    et se pose au pied du sapin sur l'entrée du tutti (31,35) : guirlandes allumées, lumière chaude.
                    Voix « …jusqu'au pied du bon sapin. » (29,53).
         31,35-36,3 tenue 1 s sur l'étiquette, puis recul expo.out : la maison, la rue, toute la ville reliée par la
                    route d'or. Voix « Derrière la magie, il y a un système. » (32,7).
         36,3-40,5  carte de fin : le paquet monte au centre et devient le logo (cube isométrique) ; « Père Noël & Cie »
                    s'écrit à côté, « Livré avant le matin. » dessous (38,0), tenue jusqu'à 40,5.
                    Voix « Père Noël et Compagnie. » (37,1).
SOUND:   voix 0,85 ; musique en volume automatisé : 0,30 sous la voix, 0,55 dans les trous, 0,8 sur la respiration et
         le tutti ; bruitages sur une seule piste : tampon (impact-bass-2 coupé court), recul (whoosh-cinematic),
         enseigne (sparkle), nœud (pop), pousseur (click-soft), hotte (pop), décollage (whoosh), nuages (whoosh-short),
         chaque cheminée (pop, deux prises en alternance), plongée (whoosh-cinematic), atterrissage (sparkle),
         logo (impact-bass-1). Pas de bip ni de carillon synthétisé.
BANNED:  fond nuit vide avec petits objets flottant au milieu ; glow, bloom, flares ; particules décoratives (la neige
         ne tombe que dans la ville, 120 flocons, vraie chute) ; dégradés violets ; cartes en verre ; tout en fondu-montée ;
         titres qui bougent pendant la lecture ; logo dans un coin ; trois cartes en ligne ; labels HUD ; perspective.
QA:      0 ; 0,45 (tampon) ; 2,5 ; 5,0 (chiffres) ; 7,5 (nuit, « 1 nuit ») ; 9,5 (enseigne) ; 15,3 ; 15,9 ; 16,9 ; 19,7
         (décollage) ; 20,6 (nuages) ; 22,5 (cheminées) ; 26,2 ; 27,5 (coupe) ; 29,4 (conduit) ; 31,4 (atterrissage) ;
         34,5 (ville reliée) ; 38,5 et 40,4 (carte de fin) ; lisibilité à 640 px de large ; son mesuré.
