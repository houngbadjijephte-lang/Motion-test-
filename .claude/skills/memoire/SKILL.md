---
name: memoire
description: "Mémoire du dépôt entre les sessions (.claude/memory). À ouvrir avant de reprendre un projet, et à mettre à jour dès qu'une étape est validée, qu'une décision ou une préférence tombe, ou avant de finir une tâche. Aussi /memoire pour faire le point."
---

# Mémoire

Chaque session part d'un conteneur neuf : ce qui n'est pas dans git est perdu. La mémoire vit donc dans le dépôt,
dans `.claude/memory/` :

- `MEMORY.md` : l'index. `CLAUDE.md` l'importe, il est donc chargé à chaque message. Le garder sous 40 lignes.
- Une fiche par projet (`zeroh.md`, `jlog.md`…) : lue seulement quand on travaille sur ce projet.

## Quand lire

Au début d'une tâche sur un projet : sa fiche, puis son `REVIEW.md` si on touche au film. C'est souvent assez pour
reprendre sans relire les compositions, la bible ou l'historique.

## Quand écrire

Dans le même commit que le travail, dès que l'un de ces faits change :

- l'état d'un projet (étape validée, rendu livré, retour du client, ce qui reste à faire) ;
- une décision créative ou du client, et ce qu'elle remplace ;
- une préférence durable de l'utilisateur (« toujours », « jamais », « à partir de maintenant ») : dans l'index ;
- un piège qui a coûté du temps, avec la parade ;
- un lien ou un identifiant utile (bible, slug d'artifact, commande).

## Comment écrire

- Des faits, au présent, une ligne chacun, avec la date quand l'état change. Pas de récit de séance.
- Ne pas recopier ce que `git log`, `REVIEW.md` ou `SPEC.md` disent déjà : renvoyer vers eux.
- Une fiche reste sous 60 lignes : remplacer ce qui est périmé au lieu d'empiler.
- Mettre à jour la ligne du projet dans le tableau de l'index et la date en tête.

## Ce qui n'y va jamais

Le dépôt est public. Pas de noms ni de coordonnées de personnes, pas de prix, de devis ni de factures, pas de clés.
Écrire « le client », « le devis est réglé », « en attente de paiement », sans montant ni nom.

## /memoire

Pour faire le point : lire l'index, `git log --oneline -10` et `git status --short`, mettre à jour les fiches
concernées, puis dire à l'utilisateur en deux ou trois lignes ce qui a changé.
