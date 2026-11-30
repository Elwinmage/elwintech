---
title: Pool Cover
parent: Eau extérieure
nav_order: 1
permalink: /projets/pool-cover/
lang: fr
---

# Pool Cover
{: .no_toc }

Savoir si la couverture de la piscine est déployée, à la caméra, sans poser un
seul capteur.
{: .fs-5 .fw-300 }

`ha-pool-cover-component` · domaine `pool_cover`

## Ce que ça fait

Un `binary_sensor` : la couverture est sur l'eau, ou elle est rangée.
L'intégration prend une image de la caméra qui surveille le bassin, cherche la
couleur de la couverture sur la seule zone de la piscine, et conclut selon la
part de surface reconnue.

L'enrouleur n'est pas un repère fiable — il se déplace. Seule la zone du bassin
est observée.

## Configuration

La zone de la piscine se détoure soi-même, dans une carte dédiée. Un
« récupérateur de couleur » complète le réglage : un clic sur la couverture
donne sa couleur de référence, et si la zone est déjà définie, le clic indique
de lui-même si la couverture est rangée ou sur l'eau.

La méthode vaut pour une bâche à bulles comme pour un volet roulant de piscine,
généralement blanc.

## Cadence

Une vérification toutes les X minutes le jour, toutes les Y minutes la nuit. La
nuit, l'éclairage de la caméra est allumé le temps de la prise de vue, puis
éteint.
