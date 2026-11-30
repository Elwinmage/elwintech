---
title: Host Agent
parent: Infrastructure
nav_order: 1
permalink: /projets/host-agent/
lang: fr
---

# Host Agent
{: .no_toc }

L'état des serveurs et de leurs sauvegardes, dans Home Assistant.
{: .fs-5 .fw-300 }

`ha-host-agent` · [dépôt GitHub](https://github.com/Elwinmage/ha-host-agent)

## Les trois morceaux

Un **agent** installé sur chaque machine, qui publie ce qu'il voit en MQTT.
Une **intégration** qui en fait des entités. Une **carte** qui les présente
machine par machine.

## Ce qui remonte

Charge, mémoire, disques, température, services attendus, et surtout l'état des
sauvegardes : la dernière a-t-elle réussi, quand, et combien de temps a-t-elle
pris. Une sauvegarde qui échoue en silence est le genre de panne qu'on découvre
trop tard.
