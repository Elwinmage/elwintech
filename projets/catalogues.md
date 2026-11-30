---
title: Les catalogues
layout: default
parent: Catalogues partagés
pole: catalogues
nav_order: 1
permalink: /projets/catalogues/
lang: fr
---

{% include retour.html %}

# Les catalogues
{: .no_toc }

Trois dépôts de données, et l'éditeur qui permet d'y contribuer.
{: .fs-5 .fw-300 }

<details open markdown="block">
  <summary>Sur cette page</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

## `reeftech-catalog`

Consommé par plusieurs intégrations, de l'aquarium comme de la maison :

- **equipment** — les équipements non connectés : image, tâches d'entretien
  habituelles, lien avec une prise commandée.
- **supplement** — les suppléments de dosage, pour ne plus sortir une version
  de carte à chaque nouveau produit.
- **parameter** — les paramètres de l'eau, chimiques et physiques, avec leur
  unité, leur catégorie et leur bande de référence.

{% include galerie.html dossier="catalogues/reeftech" taille="petite" images="pompe-de-brassage.webp|Pompe de brassage;eclairage.webp|Éclairage;ecumeur.webp|Écumeur;sterilisateur-uv.webp|Stérilisateur UV;chauffage.webp|Chauffage;supplement-ca.webp|Calcium;supplement-essential.webp|Oligo-éléments;supplement-aragonite.webp|Aragonite" %}

## `reeftank-catalog`

Les fiches d'espèces — poissons, invertébrés, plantes — utilisées par la vue
aquarium : nom, besoins, images, et une animation de nage construite à partir
d'une simple photo.

{% include galerie.html dossier="catalogues/reeftank" taille="petite" images="chirurgien-poudre-bleu.webp|Chirurgien bleu;poisson-clown.webp|Poisson-clown;combattant.webp|Combattant;apistogramma.webp|Apistogramma;etoile-de-sable.webp|Étoile de sable;crevette.webp|Crevette;anubias.webp|Anubias;bucephalandra.webp|Bucephalandra;anim-poisson-clown.webp|Animation de nage" %}

## `house-catalog`

Ce que dessine la vue de la maison : les arbres, les objets, les poissons de
bassin, les revêtements de chemins et de terrasses, les types de clôtures, les
modèles d'arroseurs.

Les fiches ne contiennent **que des données** : ni modèle 3D, ni texture. Un
arbre, c'est quelques nombres et quelques couleurs par saison ; un objet, une
liste de boîtes, de cylindres et de sphères. La carte les dessine elle-même,
dans son style, et une section entière pèse quelques kilo-octets.

{% include galerie.html dossier="catalogues/house" taille="petite" images="pommier.webp|Pommier, quatre saisons;cerisier-du-japon.webp|Cerisier du Japon;chene.webp|Chêne;koi.webp|Carpes koï;chaise.webp|Chaise" %}

## L'éditeur

`catalog-editor` · domaine `catalog_editor` · [dépôt GitHub](https://github.com/Elwinmage/catalog-editor)

Une carte Home Assistant pour ajouter ou corriger une fiche : on choisit le
catalogue, elle propose les champs adaptés, image comprise.

{% include galerie.html dossier="catalogues" taille="large" images="editeur-accueil.png|Choisir un catalogue, chercher une fiche, en créer une;editeur-photo.png|Une photo de profil sur fond uni suffit pour l'animation;editeur-apercus.png|L'animation, essayée sur plusieurs fonds;editeur-pr.png|Proposer au catalogue, et suivre ses pull requests" %}

Une fiche enregistrée est écrite dans une couche locale, commune à toutes les
intégrations qui lisent le catalogue : elle sert immédiatement, sans attendre
une publication. La proposer au catalogue public — une *pull request*, après
une authentification GitHub — vient en plus.

## Les projets

{% include liste-projets.html pole="catalogues" %}
