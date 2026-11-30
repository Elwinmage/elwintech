---
title: Catalogues partagés
nav_order: 60
has_children: true
permalink: /poles/catalogues/
lang: fr
---

# Catalogues partagés
{: .no_toc }

Les données que plusieurs projets se partagent, tenues à part du code.
{: .fs-5 .fw-300 }

Un catalogue est un dépôt git de fiches : un fichier par élément, avec ses
images. Les intégrations le téléchargent et le mettent en cache ; les cartes
ne vont jamais le chercher elles-mêmes. Conséquence utile : ajouter un
équipement, une espèce ou un modèle d'arroseur ne demande pas de sortir une
nouvelle version d'une carte ou d'une intégration.

Chaque intégration lit aussi un dossier local, commun à toutes : ce qu'un
utilisateur ajoute chez lui n'a pas à passer par le dépôt public.

## Les catalogues

{% include liste-projets.html pole="catalogues" %}
