---
title: Les catalogues
parent: Catalogues partagés
nav_order: 1
permalink: /projets/catalogues/
lang: fr
---

# Les catalogues
{: .no_toc }

Quatre dépôts de données, et l'éditeur qui permet d'y contribuer.
{: .fs-5 .fw-300 }

## `reeftech-catalog`

Trois sections, consommées par plusieurs intégrations :

- **equipment** — les équipements non connectés : image, tâches d'entretien
  habituelles, lien avec une prise commandée.
- **supplement** — les suppléments de dosage, pour ne plus sortir une version
  de carte à chaque nouveau produit.
- **parameter** — les paramètres de l'eau, chimiques et physiques, avec leur
  unité, leur catégorie et leur bande de référence.

## `reeftank-catalog`

Les fiches d'espèces — poissons et coraux — utilisées par la vue aquarium :
nom, besoins, images, et parfois une courte vidéo.

## `house-catalog`

Ce que dessine la vue de la maison : les arbres avec un rendu par saison, les
objets de jardin, et les poissons de bassin regroupés par variété et par
couleur.

## L'éditeur

Une carte Home Assistant pour ajouter ou corriger une fiche : on choisit le
catalogue, elle propose les champs adaptés, image comprise. La validation crée
une *pull request* sur le dépôt concerné, après une authentification GitHub.

Chaque intégration lit aussi un dossier local commun : ce qu'on ajoute chez
soi fonctionne immédiatement, sans attendre la fusion d'une contribution.

## Les projets

{% include liste-projets.html pole="catalogues" %}
