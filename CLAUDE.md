# Motion-test- · films en motion design

Ce fichier est chargé à chaque session et chaque ligne coûte des tokens à chaque message : il reste court.
La mémoire du dépôt suit (index chargé d'office, une fiche par projet à ouvrir au besoin).

@.claude/memory/MEMORY.md

## Règles de travail

- Parler à l'utilisateur en français, en phrases simples.
- Une étape à la fois, puis s'arrêter pour validation : analyse → bible de style → storyboard → musique → aperçu
  → film → versions → livraison. Une retouche client commence par des options en images dans la bible.
- Avant de toucher un projet : lire sa fiche dans `.claude/memory/`, puis son `REVIEW.md`. Inutile de relire les
  compositions pour savoir où on en est.
- Après une validation, une décision ou un changement d'état : mettre la fiche à jour (skill `memoire`), dans le
  même commit que le travail.

## Le dépôt est public

Ne jamais committer : noms ou coordonnées de personnes, devis, prix, factures, clés, musiques sous label et MP4 qui
les contiennent. Ces fichiers restent dans des dossiers ignorés par git (`renders/`, `zeroh/devis/`, `assets/song/`…).

## Économiser les tokens

- Chercher avant de lire : `grep -n`, puis lire seulement les lignes utiles. Jamais en entier : les bibles
  (`*/bible/index.html`), `package-lock.json`, les `.jsonl` de session.
- Ne pas relire un fichier déjà lu ou qu'on vient de modifier.
- Contrôle d'un projet : `.claude/skills/economie-tokens/scripts/verif.sh <projet>` (check + seam gate en quelques
  lignes). Vidéos : `rendu.sh`. Images : `image.sh` (planche réduite) avant de les regarder.
- Sorties longues : `--quiet`, `| tail`, `| jq`. Jamais le JSON brut de `check` ou de `snapshot`.
- Recettes détaillées : skill `economie-tokens`.
