---
title: Eau extérieure
layout: default
nav_order: 30
has_children: true
permalink: /poles/eau/
lang: fr
---

{% include retour.html %}

# Eau extérieure
{: .no_toc }

Piscine et puits : l'eau qui circule dehors.
{: .fs-5 .fw-300 }

Ces projets partagent les mêmes contraintes : du matériel bon marché à faire
parler, des pompes à protéger, et des décisions qui dépendent de la météo et
de la saison plutôt que d'un horaire fixe.

Autour du bassin, trois appareils du commerce sont rendus locaux : la
couverture est vue par la caméra, le régulateur de pH et la pompe à chaleur
sont pilotés en RS-485 — par un ESP32, ou par un convertisseur réseau avec le
[Pont Modbus](https://github.com/Elwinmage/ha-usr-modbus-bridge).

## Les projets

{% include liste-projets.html pole="eau" %}
