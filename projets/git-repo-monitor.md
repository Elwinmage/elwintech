---
title: Git Repo Monitor
layout: default
parent: Infrastructure
pole: infrastructure
nav_order: 3
permalink: /projets/git-repo-monitor/
lang: fr
---

{% include retour.html %}

# Git Repo Monitor
{: .no_toc }

L'état de tous ses dépôts git, sur un tableau de bord.
{: .fs-5 .fw-300 }

`ha-git-repo-monitor` · [dépôt GitHub](https://github.com/Elwinmage/ha-git-repo-monitor)

<img class="et-capture" src="{{ site.racine }}/assets/images/git-repo-monitor/carte.png" alt="La carte Git Repo Monitor : un dépôt déplié avec ses workflows, sa dernière release et ses pull requests" width="560">

## Pourquoi

Quand on tient une vingtaine de dépôts, l'oubli classique n'est pas la panne :
c'est la modification restée non commitée sur une machine, la branche jamais
poussée, ou le workflow en échec qu'on n'a pas vu passer.

## Les deux morceaux

- Un **démon** Python sur la machine où sont les copies de travail. Il publie
  tout en MQTT, avec la découverte automatique de Home Assistant.
- Une **carte** Lovelace, installée par le Marketplace.

## Ce que ça montre

| Origine | Données |
|:---|:---|
| Dépôt local | Branche, commits à pousser ou à récupérer, modifications non commitées, dernier tag, version, couverture de tests |
| GitHub | Dernier passage de chaque workflow, dernière release et commits depuis, pull requests ouvertes, issues, étoiles |
| Home Assistant | Installations actives, pour les dépôts qui contiennent une intégration |

## Rafraîchi quand quelque chose change

Pas d'interrogation en boucle : un changement dans `.git` est vu en deux
secondes, un webhook GitHub ou le flux d'activité déclenche le reste, et après
un *push* la carte suit les workflows jusqu'à la fin de leurs passages. Depuis
la carte, on peut relancer les workflows en échec.
