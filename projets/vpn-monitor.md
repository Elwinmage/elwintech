---
title: VPN Monitor
parent: Infrastructure
nav_order: 2
permalink: /projets/vpn-monitor/
lang: fr
---

# VPN Monitor
{: .no_toc }

Qui est connecté au VPN, depuis quand, et avec quel trafic.
{: .fs-5 .fw-300 }

`ha-vpn-monitor-component` · domaine `vpn_monitor`

## Ce que ça fait

Une entité par client déclaré : connecté ou non, dernière poignée de main,
volumes échangés, adresse utilisée. De quoi voir d'un coup d'œil qu'un accès
distant est bien monté, ou qu'un client ne s'est pas reconnecté depuis des
semaines.

## Deux sources

| Serveur | Accès |
|:---|:---|
| WireGuard | Par l'API de WGDashboard |
| OpenVPN | Par l'interface de gestion du serveur |

Une carte dédiée présente les clients regroupés par serveur.
