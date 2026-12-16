# Mémoire · index

Mise à jour : 16 décembre 2026. Une fiche par projet dans `.claude/memory/` : n'ouvrir que celle du projet en cours.

## Projets

| Dossier | Sujet | Format | État | Fiche |
| --- | --- | --- | --- | --- |
| `gobot/` | GoBot × WeLovEya : le bracelet livré, sur le beat de « Moyo Piano » | 60 s 9:16 | Bible à valider ; son validé ; nouvelle direction (style des vidéos de référence, démo iPhone sur la vraie capture WhatsApp) : choisir l'ambiance a ou b | `gobot.md` |
| `zeroh/` | Film de marque Zeroh Mova, sur « FINIS-LES » | 30 s 9:16 et versions | Fin refaite en grille Instagram : à valider, puis livraison | `zeroh.md` |
| `jlog/` | JLOG FLY, Engine Bag World Tour, sur « Lonely at the Top » | 35 s 16:9 et versions | Rendu en 3 versions le 5 déc. ; retour client non noté | `jlog.md` |
| `wura/` | Promo de l'appli Wura (wura-pay.com), musique composée en code | 30 s 16:9 | Rendu le 5 déc. ; retour client non noté | `wura.md` |
| `fiverr/` | Lancement sur Fiverr : images du gig, vidéo du gig, démarchage | 16:9 | Images faites, storyboard de la vidéo à valider | `fiverr.md` |
| `showreel/`, `my-video/`, démos | Showreel 15 s, pub Fitness Park 20 s, essais | divers | Terminés | `autres.md` |

## Préférences durables de l'utilisateur

- Réponses en français. Avancer étape par étape et s'arrêter pour validation.
- Montrer de vraies images : le storyboard, c'est une vraie image du film par plan ; une retouche se propose en
  options illustrées, avec une recommandation.
- Chaque projet a sa bible : une page Claude privée (artifact) qui suit les étapes, avec storyboard, musique, film et
  versions à télécharger. Avant de republier : `list_files`, puis `publish_files`.
- Demander avant d'ouvrir un nouvel hôte réseau à l'environnement.

## Où sont les choses

- Rendus : `<projet>/renders/`, ignorés par git. Les vidéos avec une musique sous label ne vont jamais dans git,
  même copiées dans `<projet>/bible/`.
- Doctrine du mouvement et seam gate : `.claude/skills/motion-doctrine/`. CLI HyperFrames : `npx --yes hyperframes@0.10.15`.
