---
title: Maintenance Hub
parent: Entretien
nav_order: 1
permalink: /projets/maintenance-hub/
lang: fr
---

# Maintenance Hub
{: .no_toc }

Les tâches d'entretien de la maison, par lieu et par équipement.
{: .fs-5 .fw-300 }

`ha-maintenance-hub` · domaine `maintenance_hub` · [dépôt GitHub](https://github.com/Elwinmage/ha-maintenance-hub)

## Le principe

Trois niveaux : un **lieu** que l'on nomme soi-même (maison principale,
résidence secondaire, piscine), un **équipement** — appareil connu de Home
Assistant ou simple ligne saisie à la main —, et ses **tâches**, chacune avec
sa fréquence.

Une tâche peut être saisonnière plutôt que périodique : certaines choses se
font à l'ouverture de la piscine ou avant l'hiver, pas tous les 90 jours.
Celles qui relèvent d'une obligation réglementaire sont signalées comme telles.

## Dans le tableau de bord

Une entité liste par lieu, et une carte qui affiche l'état de chaque tâche,
permet de la cocher, de changer son intervalle ou de reporter une échéance.
Cette carte montre aussi les tâches d'entretien de l'aquarium : une seule vue
pour tout ce qui est à faire.

## Catalogue

Les équipements du commerce et leurs tâches d'entretien habituelles viennent du
catalogue [`reeftech-catalog`]({{ '/poles/catalogues/' | relative_url }}),
téléchargé par l'intégration.

## Code partagé

Le rendu est partagé avec la carte de l'aquarium par le module
`ha-maintenance-ui` : une correction d'affichage profite aux deux.
