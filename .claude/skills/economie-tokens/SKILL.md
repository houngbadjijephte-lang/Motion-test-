---
name: economie-tokens
description: "Recettes pour travailler dans ce dépôt en lisant le moins possible : gros fichiers (bibles, compositions, transcript), contrôles check et seam gate, vérification des rendus, images réduites. À suivre avant de lire un gros fichier, de regarder des images ou des vidéos, ou de lancer un contrôle ou un rendu."
---

# Économiser les tokens

Tout ce qui entre dans la conversation y reste et se paie à chaque message suivant. Une capture en pleine
résolution, un JSON de contrôle brut ou une bible lue en entier coûtent plus que le travail lui-même.

## Lire

- `grep -n "motif" fichier` d'abord, puis lire seulement les lignes trouvées (offset et limit). Pour le texte
  visible d'une page HTML : `sed 's/<[^>]*>/ /g' fichier | grep -n "mot"`.
- À ne jamais lire en entier : `*/bible/index.html` (50 à 110 Ko), `package-lock.json`, `skills-lock.json`, les
  `.jsonl` de session (plusieurs centaines de Mo), les compositions générées de Zeroh (modifier le générateur).
- Ne pas relire un fichier qu'on vient de modifier : l'outil d'édition échoue s'il n'a pas pu l'appliquer.
- Pour savoir où en est un projet : sa fiche dans `.claude/memory/`, puis `REVIEW.md`. Pas les compositions.

## Contrôler

Les scripts sont dans `.claude/skills/economie-tokens/scripts/`. Ils affichent quelques lignes et gardent les
détails dans un dossier temporaire dont ils donnent le chemin.

- `verif.sh <projet>` : `hyperframes check` et seam gate. Exemple de sortie :
  `check : ok=true · 1 info, 20 warning`, puis les codes, les erreurs et le verdict du seam gate.
- `rendu.sh fichier.mp4 [...]` : une ligne par vidéo (durée, taille, i/s, images, son, sonie en LUFS, poids).
- Rendu HyperFrames : toujours `--quiet`. Snapshots : seulement les instants utiles (`--at`), pas `--review` pour
  une petite retouche.

## Regarder

- Une image : `image.sh photo.png [largeur]` réduit l'image (720 px par défaut). Regarder ce fichier, pas
  l'original.
- Une vidéo : `image.sh film.mp4 "2,14.5,29" [largeur]` assemble une planche de ces instants (360 px par image).
  Une planche de trois instants coûte à peu près une image.
- Les images vont dans `$APERCU_DIR` : la régler sur le scratchpad de la session.
- Regarder une fois, décrire ce qu'on voit, puis ne regarder à nouveau qu'après un changement.

## Sorties de commandes

- Couper : `| tail -5`, `| head -20`, `| grep -E "FAIL|ERREUR|error"`, `jq` pour le JSON.
- `git log --oneline -10`, `git diff --stat` avant tout `git diff` complet.
- Une recherche large dans beaucoup de fichiers : `grep -rl` pour la liste, puis lire seulement les fichiers utiles.
