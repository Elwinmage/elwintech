---
title: Catalogues partagés
layout: default
nav_order: 60
has_children: true
permalink: /poles/catalogues/
lang: fr
---

{% include retour.html %}

# Catalogues partagés
{: .no_toc }

Les données que plusieurs projets se partagent, tenues à part du code.
{: .fs-5 .fw-300 }

Un catalogue est un dépôt git de fiches : un dossier par élément, avec ses
images. Les intégrations le téléchargent et le mettent en cache ; les cartes
ne vont jamais le chercher elles-mêmes. Conséquence utile : ajouter un
équipement, une espèce ou un modèle d'arroseur ne demande pas de sortir une
nouvelle version d'une carte ou d'une intégration.

{% include galerie.html dossier="catalogues" taille="petite" images="reeftech/ecumeur.webp|Écumeur;reeftech/eclairage.webp|Éclairage;reeftech/supplement-aragonite.webp|Supplément;reeftank/poisson-clown.webp|Poisson-clown;reeftank/etoile-de-sable.webp|Étoile de sable;reeftank/anubias.webp|Anubias;house/cerisier-du-japon.webp|Cerisier du Japon;house/koi.webp|Carpes koï" %}

Chaque intégration lit aussi un dossier local, commun à toutes : ce qu'un
utilisateur ajoute chez lui n'a pas à passer par le dépôt public.

## Les catalogues

{% include liste-projets.html pole="catalogues" %}
