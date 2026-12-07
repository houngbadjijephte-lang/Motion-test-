# Zeroh Mova · film de marque

- Marque de streetwear Zeroh Mova (Timeless Store) : zerohmova.com, Instagram @zeroh_mova.
- Bible : https://claude.ai/artifact/MrtxB85MwsF6Jt3YpKswvc (slug `a8ee3bea-79e5-491b-a88c-dba55faa18cd`),
  fichiers dans `zeroh/bible/`.
- Musique : « FINIS-LES » (La Fève), coupée à 30 s. Le morceau et tout MP4 qui le contient restent hors de git.

## État · 7 déc. 2026

- Validé : analyse, bible, storyboard, musique, aperçu, film 30 s, versions (15 s, 6 s, sans musique, boucle 16:9).
- Retouche du client : fin en grille Instagram plein cadre, @zeroh_mova en haut, zerohmova.com en bas. Faite,
  rendue, publiée dans la bible (commit d9679c6). En attente de validation.
- Ensuite : livraison des fichiers finaux, une fois le devis réglé (le devis n'est pas dans git).

## Décisions

- Le logo et les huit figures sont toujours orange.
- Fin : les neuf photos du profil dans l'ordre d'Instagram, cases 3:4, filet orange. Les rangées arrivent par la
  droite, une par temps (le sens du film). zerohmova.com s'enfonce sur le clic à 28,17 s et se souligne.
- La fin « en-tête de profil » (option A) a d'abord été choisie, puis remplacée par la grille plein cadre.

## Construire

- Les scènes sont générées : modifier `tools/gen/*.py`, jamais `compositions/*.html` à la main, puis
  `python3 tools/stamp_engine.py`.
- Temps du morceau : b(k) = 19 + (k − 64) × 0,41665 s. Le clic tombe sur b(86) = 28,17 s.
- Versions : `tools/versions.sh`. Rendus dans `renders/`, copiés dans `bible/` pour la page.
- Contrôle attendu avec `verif.sh zeroh` : ok=true, 20 `outside_safe_zone` acceptés (voir REVIEW.md), seam gate PASSED.

## Pièges

- La bible mélange espaces normales et U+202F (avant s, Mo, €) : remplacer avec le motif Python `"[ \u202f]".join(...)`, jamais une
  chaîne exacte.
- `json.dump` reformate tout `ledger.json` : l'éditer par remplacement de texte.
- Les captures de contrôle vont dans le scratchpad, pas dans `zeroh/`.
