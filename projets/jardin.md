---
title: Jardin
parent: Eau extérieure
nav_order: 3
permalink: /projets/jardin/
lang: fr
---

# Jardin
{: .no_toc }

Le contrôleur d'arrosage, et ce qu'il raconte à Home Assistant.
{: .fs-5 .fw-300 }

## Le matériel

Une carte ESPHome à huit entrées et huit relais, sur Ethernet, qui commande les
électrovannes des circuits d'arrosage.

## Deux types d'arrosage

| Type | Ce qui est piloté |
|:---|:---|
| Goutte-à-goutte | Des lignes posées par segments, liées à un interrupteur |
| Arroseurs rotatifs | Des arroseurs regroupés en circuits, avec portée, orientation et angle |

Les deux sont représentés dans la
[vue de la maison]({{ '/projets/house-view/' | relative_url }}) : la bande
humide d'un goutte-à-goutte grandit avec le temps d'ouverture, et le secteur
arrosé par un arroseur est estimé d'après son modèle.

## Source d'eau

L'arrosage tire sur le puits — voir
[Puits]({{ '/projets/puits/' | relative_url }}) pour la pression et la
détection de fuite.
