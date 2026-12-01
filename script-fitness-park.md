# Fitness Park : script et prompt vidéo

Proposition de pub (spec ad) pour démarcher Fitness Park ou un de ses clubs franchisés. Fitness Park est une marque déposée : pour diffuser la vidéo, il faut leur accord, ainsi que leur logo, leur charte graphique et des photos de club fournies par eux.

## Brief

- **Format :** 30 s, vertical 9:16 (1080x1920), 30 i/s. Diffusion Instagram Reels, TikTok, Facebook.
- **Objectif :** faire venir des gens qui pensent ne pas avoir le temps de faire du sport, et les envoyer vers la page du club pour s'inscrire.
- **Cible :** 20-40 ans, actifs, horaires chargés.
- **Concept : « À ton heure ».** Un même club, quatre moments de la journée. De grands chiffres d'horloge qui basculent rythment la vidéo, et chaque heure montre un usage différent du club.
- **Ton :** énergique, complice, tutoiement.
- **Son :** musique électro ou hip-hop instrumentale autour de 125 bpm, libre de droits ou fournie par la marque. Un « clac » de chiffre mécanique à chaque changement d'heure.

## Script

| Temps | Visuel et animation | Texte à l'écran | Voix off (facultative) |
|---|---|---|---|
| 0-2 s | Fond noir. « 06:00 » arrive en chiffres géants, en bascule comme un vieux tableau d'aéroport | « 06:00 » | « Six heures. » |
| 2-6 s | Photo ou plan de la zone cardio, zoom lent. Les chiffres réduits restent en haut | « Avant le boulot. » | « Un peu de cardio avant le boulot. » |
| 6-10 s | Les chiffres basculent sur 12:30. Plan de la zone musculation | « 12:30 · Séance express. » | « Midi et demi, séance express. » |
| 10-14 s | Bascule sur 19:00. Plan d'un cours collectif | « 19:00 · Cours collectif. » | « Dix-neuf heures, cours collectif. » |
| 14-18 s | Bascule sur 22:30. Plan large du club presque vide, lumière plus sombre | « 22:30 · Le club rien que pour toi. » | « Et à vingt-deux heures trente, le club est presque à toi. » |
| 18-23 s | Les chiffres défilent très vite puis s'arrêtent. Fond aux couleurs de la marque | « Ouvert de {HEURE_OUVERTURE} à {HEURE_FERMETURE}, {JOURS_OUVERTURE} » | « Ton club est ouvert quand tu l'es. » |
| 23-27 s | Étiquette prix qui tombe et rebondit légèrement | « {OFFRE} » + petite ligne « {CONDITIONS} » | « {OFFRE_À_L'ORAL} » |
| 27-30 s | Logo, adresse du club, QR code vers la page d'inscription | « Trouve ton club sur {SITE} » + « {MENTIONS_LÉGALES} » en petit | « Fitness Park. À ton heure. » |

À vérifier avec la marque avant d'écrire la version finale :
- les horaires et jours d'ouverture du club visé (ils varient d'un club à l'autre) ;
- la présence de cours collectifs dans ce club (sinon, remplace la scène de 19:00 par une autre zone) ;
- l'offre, son prix et ses conditions : une promo affichée doit être accompagnée de ses conditions et de sa durée de validité ;
- les couleurs, la typographie et le logo, à prendre dans leur charte graphique.

## Prompt de production (HyperFrames)

À coller dans Claude Code depuis la racine du dépôt, une fois les champs remplis et les médias déposés dans `my-video/assets/fitness-park/`.

```text
Utilise /hyperframes pour produire la pub décrite dans script-fitness-park.md (section « Script »).

Format : 1080x1920, 30 i/s, durée exacte 30 secondes. Projet dans my-video/, rendu final dans my-video/out/fitness-park-30s.mp4.

Médias fournis dans my-video/assets/fitness-park/ :
- logo.svg (logo officiel)
- cardio.jpg, musculation.jpg, cours-collectif.jpg, club-soir.jpg
- musique.mp3 (environ 125 bpm)
N'utilise aucun autre logo ni aucune autre photo. Si un fichier manque, mets un aplat de couleur avec le nom du fichier écrit dessus et dis-le-moi à la fin.

Charte : couleur principale {COULEUR_PRINCIPALE}, couleur secondaire {COULEUR_SECONDAIRE}, fond noir. Police des titres {POLICE_TITRES}, très grasse, en capitales pour les heures.

Animation :
- Les heures (06:00, 12:30, 19:00, 22:30) basculent comme les chiffres d'un tableau d'affichage mécanique, avec un bruit sec à chaque bascule. Après la première scène, elles restent en haut de l'écran, plus petites.
- Chaque changement d'heure tombe sur un temps fort de la musique.
- Photos : zoom lent de 100 % à 108 % pendant la scène, et un fondu court entre les scènes.
- Étiquette prix : animation à ressort, avec un léger rebond à l'arrivée.
- Utilise des ressorts sans rebond pour tout le reste, et pas de flou de mouvement excessif.

Lisibilité :
- Garde le texte dans la zone sûre des Reels et TikTok : rien d'important dans les 250 px du haut ni les 400 px du bas.
- Texte blanc ou couleur principale, toujours lisible sans le son. Taille minimale 48 px, 90 px et plus pour les heures.
- Les conditions et mentions légales restent lisibles (au moins 28 px) et visibles au moins 3 secondes.

Textes exacts à afficher : reprends mot pour mot la colonne « Texte à l'écran » du script, champs remplis.

Pas de voix off pour cette version.

Quand c'est fait : lance la vérification HyperFrames, rends la vidéo, puis extrais une image à 1 s, 8 s, 16 s, 25 s et 29 s pour que je vérifie la mise en page.
```

## Variante 15 secondes

Pour une version plus courte, garde 06:00 (0-3 s), 22:30 (3-7 s), les horaires (7-10 s), l'offre (10-13 s) et le logo (13-15 s).
