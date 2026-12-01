# Fitness Park : « À ton heure » (maquette)

GOAL:    le spectateur comprend que le club s'adapte à ses horaires et retient l'offre et l'endroit où s'inscrire.
OUTPUT:  HyperFrames, 1080 x 1920, 30 fps. Maquette de démarchage : photos, logo, prix et horaires provisoires.
TIME:    30 s x 30 fps = 900 frames. Pas de musique (aucune source disponible) : rendu muet.

LOOK:    fond jaune #FFD100 plein, sans texture ; encre #141414 pour tout texte lu sur le jaune.
         Nuit (14-18 s) : le fond baisse comme une lumière, #FFD100 -> #3A3307 ; le texte passe en jaune.
         Médium : tableau d'affichage à palettes mécaniques. Palette 150 x 220 px, rayon 16 px,
         haut #2C2C30 -> #232326, bas #202023 -> #19191B, charnière 3 px #0C0C0D, ombre 0 12 px 24 px à 28 %.
         Chiffres League Gothic 200 px, #F3EFE4. Légendes League Gothic 104 px capitales, interligne 0,95.
         Petits textes Inter 600, 28-34 px.
         Photos provisoires : panneaux 660 x 460 px, rayon 28 px, ombre 0 14 px 30 px à 22 %, illustration à plat.
OBJECTS: horloge à palettes (4 palettes + deux-points) ; tapis de course avec console ; rack et barre chargée ;
         step et trois kettlebells ; rack d'haltères sous des suspensions ; étiquette prix noire percée d'un trou ;
         emplacement de logo en pointillés ; emplacement de QR code.
MOTION:  bascule de palette : moitié haute qui tombe 0,13 s power2.in, moitié basse 0,2 s back.out(1.6),
         palettes décalées de 0,06 s. Défilement rapide : 0,06 + 0,08 s, un pas toutes les 0,19 s.
         Arrivées expo.out ou power4.out ; sorties power2.in / power3.in, 40-50 % plus courtes.
         Échange de photo : sortie flou 0 -> 10 px + opacité en 0,16 s, entrée flou 10 -> 0 en 0,2 s.
         Étiquette prix : chute y -1150 -> 0, rotation -14 -> -4°, 0,8 s back.out(1.4).
SHOTS:   0-6 s    06:00 déjà affiché à la frame 0 ; à 1 s le panneau cardio monte (clip-path) ; 1,6 s « Avant le boulot. »
         6-10 s   bascule 12:30 ; panneau musculation en échange flou ; « Séance express. »
         10-14 s  bascule 19:00 ; panneau cours collectif ; « Cours collectif. »
         14-18 s  bascule 22:30 + baisse de lumière du fond ; panneau club le soir ; « Le club rien que pour toi. »
         18-23 s  fond qui remonte au jaune ; les palettes défilent et retombent sur 06:00 ; « Ouvert de XX h à XX h. »
         23-27 s  l'horloge part vers le haut ; l'étiquette prix tombe ; conditions en dessous.
         27-30 s  emplacement logo, « À ton heure. » (tenu 2,5 s), site, QR, mentions légales.
         Mise en page alignée à gauche sur x = 120 px, dans la zone sûre Reels/TikTok (y 288-1248, x 120-780 sous y 840).
BANNED:  fond vide sombre avec éléments flottants ; lueurs, néons, particules ; dégradés violet/bleu, cartes en verre ;
         tout centré ; tout en fondu-montée ; titres qui bougent pendant la lecture ; logo dans un coin ;
         étiquettes en petites capitales monospace ; méta-textes séparés par des points médians.
QA:      0 s (vignette : horloge lisible), 3 s, 7 s, 12 s, 16 s, 20 s, 25 s, 29 s ; chaque bascule à mi-course (6,1 s, 14,1 s) ;
         lisibilité à 360 px de large.
