---
title: House View
parent: Maison
nav_order: 1
permalink: /projets/house-view/
lang: fr
---

# House View
{: .no_toc }

Une vue 3D vivante de la maison et de son terrain, dans un tableau de bord
Home Assistant.
{: .fs-5 .fw-300 }

`ha-house-view-component` · [dépôt GitHub](https://github.com/Elwinmage/ha-house-view-component) · présent dans le Marketplace

<details open markdown="block">
  <summary>Sur cette page</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

## L'idée

Les plans interactifs existants reposent sur des images et des masques : à
chaque changement, il faut reprendre le découpage. Ici, la scène est
reconstruite à partir d'un plan et de données publiques, puis dessinée en 3D
par la carte. Déplacer une lumière ou ajouter une pièce est une modification de
configuration, pas un travail de retouche d'image.

## Ce qu'on y voit

- **Le bâtiment**, sur plusieurs niveaux, avec ses pièces reliées aux zones de
  Home Assistant : un clic sur une pièce ouvre sa vue.
- **Le terrain**, récupéré automatiquement depuis des données publiques
  d'altimétrie et de cadastre, avec ses clôtures tracées côté par côté
  (grillage, palissade, mur, couvertine) et ses annexes recalées en hauteur.
- **Les lumières**, à leur place dans la pièce, avec leur couleur réelle.
- **La météo et la saison** : pluie orientée par le vent, neige, intensité
  lumineuse, arbres qui fleurissent, se couvrent puis perdent leurs feuilles.
- **Les entités**, posées où l'on veut — pastille ou icône, étiquette au sol ou
  au mur.
- **Ce qui bouge** : volets, portes, portes de garage, aspirateur qui parcourt
  les pièces, robot de piscine, arrosage goutte-à-goutte et arroseurs
  rotatifs, bassin avec ses poissons et sa cascade.

## Sources de plan

Quatre entrées possibles, aucune n'est obligatoire :

| Source | Usage |
|:---|:---|
| Sweet Home 3D | Un plan existant, importé tel quel |
| Éditeur intégré | Dessiner des pièces rectangulaires directement dans la carte |
| IFC | Export d'un logiciel de modélisation du bâtiment |
| SVG | Un plan vectoriel, ou les pièces relevées par un aspirateur robot |

## Performances

La scène est réglable : qualité allégée pendant les mouvements de caméra,
ombres à la demande, scène gardée en réserve quand on change de tableau de
bord. De quoi rester fluide sur un petit matériel comme un Raspberry Pi.

## Démonstration

Une vue de démonstration, avec une maison et un terrain fictifs, est fournie
avec l'intégration. Elle est masquée par défaut à l'installation.

[Vidéo de présentation](https://youtu.be/MyXz5AVbtJI){: .btn }

## Catalogue

Les arbres — jusqu'à quatre rendus par essence, un par saison —, les objets de
jardin et les poissons de bassin viennent du catalogue
[`house-catalog`]({{ '/poles/catalogues/' | relative_url }}).
