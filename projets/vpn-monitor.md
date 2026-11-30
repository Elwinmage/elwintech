---
title: VPN Monitor
layout: default
parent: Infrastructure
pole: infrastructure
nav_order: 2
permalink: /projets/vpn-monitor/
lang: fr
---

{% include retour.html %}

# VPN Monitor
{: .no_toc }

Qui est connecté au VPN, depuis quand, et avec quel trafic.
{: .fs-5 .fw-300 }

`ha-vpn-monitor-component` · domaine `vpn_monitor` · [dépôt GitHub](https://github.com/Elwinmage/ha-vpn-monitor-component)

<img class="et-capture" src="{{ site.racine }}/assets/images/captures/vpn-monitor.png" alt="La carte VPN Monitor : les pairs d'un serveur, connectés ou non, avec leur trafic" width="560">

Carte réelle, données de démonstration.
{: .et-note-capture }

## Serveurs pris en charge

| Connecteur | Ce qu'il lit | Ce qu'il sait aussi faire |
|:---|:---|:---|
| **WireGuard**, par WGDashboard | Tous les pairs, connectés ou non | Démarrer et arrêter une interface, bloquer un pair, remettre ses compteurs à zéro, mesurer le débit instantané |
| **OpenVPN**, interface de gestion | Les clients connectés | Déconnecter un client |
| **OpenVPN**, fichier d'état | Les clients connectés | — |

Les entités ne sont créées que pour ce qu'un connecteur sait réellement faire :
un fichier d'état donne des capteurs, et rien qui prétende agir sur le serveur.

## Appareils et entités

Trois niveaux : le serveur, ses tunnels, leurs pairs. Pour chaque pair :
connecté ou non, depuis quand, volumes reçus et envoyés, adresse publique, et
un interrupteur d'accès quand le serveur le permet.

Une entrée par serveur ; une même carte peut en afficher plusieurs.
