---
title: Git Repo Monitor
parent: Infrastructure
nav_order: 3
permalink: /projets/git-repo-monitor/
lang: fr
---

# Git Repo Monitor
{: .no_toc }

L'état de tous ses dépôts git, sur un tableau de bord.
{: .fs-5 .fw-300 }

`ha-git-repo-monitor`

## Pourquoi

Quand on tient une vingtaine de dépôts, l'oubli classique n'est pas la panne :
c'est la modification restée non commitée sur une machine, ou la branche
jamais poussée. Un script le disait déjà en ligne de commande ; autant le voir
sur le même écran que le reste.

## Ce que ça montre

Par dépôt : branche courante, fichiers modifiés, commits en avance ou en
retard sur le dépôt distant, et date du dernier changement. Un démon publie
l'ensemble en MQTT, une carte le présente.
