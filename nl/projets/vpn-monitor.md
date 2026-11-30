---
title: VPN Monitor
layout: default
parent: Infrastructuur
pole: infrastructure
nav_order: 2
permalink: /projets/vpn-monitor/
lang: nl
---

{% include retour.html %}

# VPN Monitor
{: .no_toc }

Wie met de VPN verbonden is, sinds wanneer, en met hoeveel verkeer.
{: .fs-5 .fw-300 }

`ha-vpn-monitor-component` · domein `vpn_monitor` · [GitHub-repository](https://github.com/Elwinmage/ha-vpn-monitor-component)

<img class="et-capture" src="{{ site.racine }}/assets/images/captures/vpn-monitor.png" alt="De kaart VPN Monitor: de peers van een server, verbonden of niet, met hun verkeer" width="560">

Echte kaart, demonstratiegegevens.
{: .et-note-capture }

## Ondersteunde servers

| Connector | Wat hij leest | Wat hij ook kan |
|:---|:---|:---|
| **WireGuard**, via WGDashboard | Alle peers, verbonden of niet | Een interface starten en stoppen, een peer blokkeren, zijn tellers op nul zetten, de momentane snelheid meten |
| **OpenVPN**, beheerinterface | De verbonden clients | Een client loskoppelen |
| **OpenVPN**, statusbestand | De verbonden clients | — |

Entiteiten worden alleen gemaakt voor wat een connector echt kan: een
statusbestand geeft sensoren, en niets dat doet alsof het op de server kan
ingrijpen.

## Apparaten en entiteiten

Drie niveaus: de server, zijn tunnels, hun peers. Voor elke peer: verbonden of
niet, sinds wanneer, ontvangen en verzonden volumes, openbaar adres, en een
toegangsschakelaar wanneer de server dat toelaat.

Eén item per server; één kaart kan er meerdere tonen.
