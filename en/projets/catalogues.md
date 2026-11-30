---
title: The catalogs
layout: default
parent: Shared catalogs
pole: catalogues
nav_order: 1
permalink: /projets/catalogues/
lang: en
---

{% include retour.html %}

# The catalogs
{: .no_toc }

Three data repositories, and the editor used to contribute to them.
{: .fs-5 .fw-300 }

<details open markdown="block">
  <summary>On this page</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

## `reeftech-catalog`

Consumed by several integrations, for the aquarium as well as the house:

- **equipment** — unconnected equipment: image, usual maintenance tasks, link
  with a controlled socket.
- **supplement** — dosing supplements, so that a card version no longer has
  to be released for each new product.
- **parameter** — water parameters, chemical and physical, with their unit,
  their category and their reference band.

{% include galerie.html dossier="catalogues/reeftech" taille="petite" images="pompe-de-brassage.webp|Wavemaker;eclairage.webp|Lighting;ecumeur.webp|Skimmer;sterilisateur-uv.webp|UV steriliser;chauffage.webp|Heater;supplement-ca.webp|Calcium;supplement-essential.webp|Trace elements;supplement-aragonite.webp|Aragonite" %}

## `reeftank-catalog`

The species records — fish, invertebrates, plants — used by the aquarium
view: name, needs, images, and a swimming animation built from a simple
photo.

{% include galerie.html dossier="catalogues/reeftank" taille="petite" images="chirurgien-poudre-bleu.webp|Blue tang;poisson-clown.webp|Clownfish;combattant.webp|Betta;apistogramma.webp|Apistogramma;etoile-de-sable.webp|Sand star;crevette.webp|Shrimp;anubias.webp|Anubias;bucephalandra.webp|Bucephalandra;anim-poisson-clown.webp|Swimming animation" %}

## `house-catalog`

What the house view draws: trees, objects, pond fish, path and terrace
surfaces, fence types, sprinkler models.

The records contain **data only**: no 3D model, no texture. A tree is a few
numbers and a few colours per season; an object is a list of boxes, cylinders
and spheres. The card draws them itself, in its own style, and a whole
section weighs a few kilobytes.

{% include galerie.html dossier="catalogues/house" taille="petite" images="pommier.webp|Apple tree, four seasons;cerisier-du-japon.webp|Japanese cherry;chene.webp|Oak;koi.webp|Koi carp;chaise.webp|Chair" %}

## The editor

`catalog-editor` · domain `catalog_editor` · [GitHub repository](https://github.com/Elwinmage/catalog-editor)

A Home Assistant card to add or fix a record: you pick the catalog, it offers
the matching fields, image included.

{% include galerie.html dossier="catalogues" taille="large" images="editeur-accueil.png|Pick a catalog, search for a record, create one;editeur-photo.png|A side-on photo on a plain background is enough for the animation;editeur-apercus.png|The animation, tried on several backgrounds;editeur-pr.png|Submit to the catalog, and follow your pull requests" %}

A saved record is written to a local layer, common to all the integrations
that read the catalog: it is usable at once, without waiting for a
publication. Submitting it to the public catalog — a *pull request*, after a
GitHub authentication — comes on top.

## The projects

{% include liste-projets.html pole="catalogues" %}
