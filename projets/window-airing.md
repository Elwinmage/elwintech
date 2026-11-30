---
title: Window Airing
parent: Maison
nav_order: 2
permalink: /projets/window-airing/
lang: fr
---

# Window Airing
{: .no_toc }

Surveille l'aération pièce par pièce, et prévient quand elle tourne mal.
{: .fs-5 .fw-300 }

`ha-window-airing` · [dépôt GitHub](https://github.com/Elwinmage/ha-window-airing)

## Ce que ça fait

Une entrée de configuration par pièce. L'intégration y découvre seule les
contacts de fenêtre, les sondes de température et le climatiseur de la zone,
puis elle suit l'aération en cours : écart entre l'intérieur et l'extérieur,
tendance de la température, mémoire de l'état d'une fenêtre d'un redémarrage à
l'autre, coupure et reprise de la climatisation pendant qu'une fenêtre est
ouverte.

Elle émet des événements `window_airing_alert` — type *airing* ou *rain* — et
s'arrête là.

## La notification est à côté

Le blueprint livré avec le composant décide du reste : quelle cible `notify`,
et à quelles heures il vaut mieux se taire. Changer sa politique de
notification ne demande pas de toucher à l'intégration.

## Sans sonde extérieure

Un logement sans sonde de température extérieure utilise la météo Met.no de
Home Assistant comme source extérieure.
