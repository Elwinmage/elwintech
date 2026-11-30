---
title: Pool Cover
layout: default
parent: Eau extérieure
pole: eau
nav_order: 1
permalink: /projets/pool-cover/
lang: fr
---

{% include retour.html %}

# Pool Cover
{: .no_toc }

Savoir si la couverture de la piscine est déployée, à la caméra, sans poser un
seul capteur.
{: .fs-5 .fw-300 }

`ha-pool-cover-component` · domaine `pool_cover` · [dépôt GitHub](https://github.com/Elwinmage/ha-pool-cover-component)

## Ce que ça fait

Un `binary_sensor` : la couverture est sur l'eau, ou elle est rangée.
L'intégration prend une image de la caméra qui surveille déjà le bassin et
décide sur la couleur de la surface de l'eau, rien d'autre.

## Comment la décision est prise

Chaque pixel de la zone du bassin est comparé à deux couleurs de référence
apprises à la calibration — l'eau nue et la couverture. La comparaison se fait
sur la teinte, indépendamment de la luminosité : les mêmes références servent
de jour et de nuit, sous le projecteur de la caméra.

Un pixel qui ne ressemble ni à l'une ni à l'autre — feuille, mousse, reflet du
ciel — ne vote pas. S'il y en a trop, l'intégration répond *inconnu* plutôt que
de deviner.

L'enrouleur n'est pas un repère : il est sur roues et peut sortir du cadre.
Seule l'eau vote.

## Calibrer en cliquant

La zone du bassin se détoure dans une carte dédiée, puis un clic sur la
couverture suffit. Le clic porte sa propre réponse : s'il tombe dans la zone du
bassin, la couverture est sur l'eau ; sinon, elle est rangée, et les deux
références sont apprises d'un coup.

Rien n'est propre à une couleur de bâche. Un volet roulant blanc se distingue
de l'eau au moins aussi bien qu'une bâche à bulles bleue.

## Cadence

Par défaut, une vérification toutes les cinq minutes le jour et toutes les
demi-heures la nuit : une bâche ne bouge presque jamais la nuit. Si la caméra a
un projecteur, il est allumé le temps de la prise de vue, puis éteint — y
compris quand la capture échoue.
