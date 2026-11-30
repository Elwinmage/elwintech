---
title: Host Agent
layout: default
parent: Infrastructure
pole: infrastructure
nav_order: 1
permalink: /projets/host-agent/
lang: fr
---

{% include retour.html %}

# Host Agent
{: .no_toc }

L'état des serveurs Linux et de leurs sauvegardes, dans Home Assistant.
{: .fs-5 .fw-300 }

`ha-host-agent` · domaine `host_agent` · [dépôt GitHub](https://github.com/Elwinmage/ha-host-agent)

<img class="et-capture" src="{{ site.racine }}/assets/images/captures/host-agent.png" alt="La carte Host Agent : disques, systèmes de fichiers, sauvegardes et santé d'un serveur" width="560">

Carte réelle, données de démonstration.
{: .et-note-capture }

## Les quatre morceaux

- Un **agent** Python sur chaque machine, qui publie ce qu'il voit en MQTT.
- Une **intégration** qui ajoute une machine à partir de son adresse et d'un
  accès SSH, y installe l'agent, le configure et le met à jour — avec retour
  arrière automatique si la nouvelle version ne remonte pas.
- Une **carte** dédiée, servie par l'intégration.
- Un **blueprint** d'alerte pour tout problème signalé par un agent.

## Ce qui remonte

| Domaine | Ce qui est surveillé |
|:---|:---|
| Disques | Santé SMART, températures, auto-tests planifiés |
| Systèmes de fichiers | Points de montage attendus, espace, inodes, passage en lecture seule |
| Sauvegardes | Coffres dirvish, âge de la dernière réussie, cohérence |
| Tâches | Fraîcheur d'un fichier ou rapport poussé par un script (rsync, cron…) |
| Système | Température, mémoire, horloge, alimentation d'un Raspberry Pi |
| Stockage | RAID et ZFS : capacité, âge du dernier *scrub* |
| Services | Unités systemd qui doivent tourner, mises à jour en attente |
| Noyau | Erreurs du journal, avec règles d'exclusion créées depuis la carte |
| Cartes graphiques | Température et mémoire vidéo, NVIDIA et AMD |

Une sauvegarde qui échoue en silence est le genre de panne qu'on découvre trop
tard : c'est d'abord pour elle que le projet existe.

## Ce que Home Assistant peut faire sur la machine

Volontairement peu. Les identifiants SSH ne servent qu'à l'installation et ne
sont pas conservés. Ensuite, Home Assistant ne dispose que d'un compte
restreint, autorisé à lancer une seule commande qui vérifie chaque argument :
il peut installer, redémarrer ou retirer l'agent, mais n'a ni shell ni accès en
écriture aux sauvegardes.
