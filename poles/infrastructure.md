---
title: Infrastructure
layout: default
nav_order: 50
has_children: true
permalink: /poles/infrastructure/
lang: fr
---

{% include retour.html %}

# Infrastructure
{: .no_toc }

Ce qui fait tourner tout le reste, et qu'on ne regarde que quand ça casse.
{: .fs-5 .fw-300 }

Des serveurs, des sauvegardes, un VPN, des dépôts git en cours de
modification : autant de choses qui n'ont pas d'entité dans Home Assistant par
défaut, et qu'il est pourtant commode de voir sur le même tableau de bord que
le reste de la maison.

{% include galerie.html taille="large" images="captures/host-agent.png|Host Agent : disques, sauvegardes et santé d'un serveur (données de démonstration);captures/vpn-monitor.png|VPN Monitor : les pairs d'un serveur, connectés ou non (données de démonstration);git-repo-monitor/carte.png|Git Repo Monitor : un dépôt déplié, ses workflows et sa dernière release" %}

## Les projets

{% include liste-projets.html pole="infrastructure" %}
