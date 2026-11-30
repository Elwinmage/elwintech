---
title: VPN Monitor
layout: default
parent: Infrastruttura
pole: infrastructure
nav_order: 2
permalink: /projets/vpn-monitor/
lang: it
---

{% include retour.html %}

# VPN Monitor
{: .no_toc }

Chi è connesso alla VPN, da quando, e con quale traffico.
{: .fs-5 .fw-300 }

`ha-vpn-monitor-component` · dominio `vpn_monitor` · [repository GitHub](https://github.com/Elwinmage/ha-vpn-monitor-component)

<img class="et-capture" src="{{ site.racine }}/assets/images/captures/vpn-monitor.png" alt="La card VPN Monitor: i peer di un server, connessi o no, con il loro traffico" width="560">

Card reale, dati dimostrativi.
{: .et-note-capture }

## Server supportati

| Connettore | Che cosa legge | Che cosa sa anche fare |
|:---|:---|:---|
| **WireGuard**, tramite WGDashboard | Tutti i peer, connessi o no | Avviare e fermare un'interfaccia, bloccare un peer, azzerarne i contatori, misurare la velocità istantanea |
| **OpenVPN**, interfaccia di gestione | I client connessi | Disconnettere un client |
| **OpenVPN**, file di stato | I client connessi | — |

Le entità vengono create solo per ciò che un connettore sa fare davvero: un
file di stato dà dei sensori, e nulla che pretenda di agire sul server.

## Dispositivi ed entità

Tre livelli: il server, i suoi tunnel, i loro peer. Per ogni peer: connesso o
no, da quando, volumi ricevuti e inviati, indirizzo pubblico, e un interruttore
di accesso quando il server lo consente.

Una voce per server; una stessa card può mostrarne diversi.
