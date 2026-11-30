---
title: Window Airing
layout: default
parent: Maison
nav_order: 2
permalink: /projets/window-airing/
lang: fr
---

{% include retour.html %}

# Window Airing
{: .no_toc }

Surveille l'aération pièce par pièce, et prévient quand elle tourne mal.
{: .fs-5 .fw-300 }

`ha-window-airing` · domaine `window_airing` · [dépôt GitHub](https://github.com/Elwinmage/ha-window-airing)

## Ce que ça fait

Une entrée de configuration par pièce. L'intégration y découvre seule les
contacts de fenêtre, les sondes de température et le climatiseur de la zone,
puis elle suit l'aération en cours : écart entre l'intérieur et l'extérieur,
tendance de la température, mémoire de l'état d'une fenêtre d'un redémarrage à
l'autre, coupure et reprise de la climatisation pendant qu'une fenêtre est
ouverte.

Elle expose des entités — l'écart, la moyenne intérieure, et trois capteurs
binaires : *aération utile*, *ouvert sous la pluie*, *température qui monte* —
et émet des événements `window_airing_alert`, de type *airing*, *rain* ou
*season*. Elle s'arrête là.

## La notification est à côté

Le blueprint livré avec le composant décide du reste : quelle cible `notify`,
et à quelles heures il vaut mieux se taire. Changer sa politique de
notification ne demande pas de toucher à l'intégration.

## Été, hiver

| | Été | Hiver |
|:---|:---|:---|
| Alerte de fermeture | Écart de température et tendance | Durée d'ouverture seule, par fenêtre |
| Rappels | Aucun | Toutes les 10 min, 3 au plus |
| Climatiseurs coupés | Tous ceux qui tournent | Ceux qui savent refroidir |
| Heures de silence | Respectées | Ignorées |

Le mode hiver vient d'une entrée optionnelle « La maison », commune à toutes
les pièces. Le passage d'une saison à l'autre peut être automatique : vers
l'hiver quand le chauffage a tourné assez longtemps dans la journée, vers l'été
après plusieurs jours sans chauffer.

## Sans sonde extérieure

Un logement sans sonde de température extérieure utilise une entité `weather`
— Met.no, par exemple — comme source extérieure.

## Dans la vue de la maison

Les fenêtres sont dessinées et s'ouvrent dans
[House View]({{ '/projets/house-view/' | relative_url }}).

<img class="et-capture" src="{{ '/assets/images/house-view/anim-fenetres.webp' | relative_url }}" alt="Des fenêtres qui s'ouvrent dans la vue 3D de la maison" width="420">
