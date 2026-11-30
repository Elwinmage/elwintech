---
title: Shared catalogs
layout: default
nav_order: 60
has_children: true
permalink: /poles/catalogues/
lang: en
---

{% include retour.html %}

# Shared catalogs
{: .no_toc }

The data several projects share, kept apart from the code.
{: .fs-5 .fw-300 }

A catalog is a git repository of records: one folder per item, with its
images. The integrations download it and cache it; the cards never fetch it
themselves. A useful consequence: adding a piece of equipment, a species or a
sprinkler model does not require releasing a new version of a card or of an
integration.

{% include galerie.html dossier="catalogues" taille="petite" images="reeftech/ecumeur.webp|Skimmer;reeftech/eclairage.webp|Lighting;reeftech/supplement-aragonite.webp|Supplement;reeftank/poisson-clown.webp|Clownfish;reeftank/etoile-de-sable.webp|Sand star;reeftank/anubias.webp|Anubias;house/cerisier-du-japon.webp|Japanese cherry;house/koi.webp|Koi carp" %}

Each integration also reads a local folder, common to all of them: what a
user adds at home does not have to go through the public repository.

## The catalogs

{% include liste-projets.html pole="catalogues" %}
