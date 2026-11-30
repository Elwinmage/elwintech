---
title: VPN Monitor
layout: default
parent: Infrastruktur
pole: infrastructure
nav_order: 2
permalink: /projets/vpn-monitor/
lang: de
---

{% include retour.html %}

# VPN Monitor
{: .no_toc }

Wer mit dem VPN verbunden ist, seit wann und mit welchem Datenverkehr.
{: .fs-5 .fw-300 }

`ha-vpn-monitor-component` · Domain `vpn_monitor` · [GitHub-Repository](https://github.com/Elwinmage/ha-vpn-monitor-component)

<img class="et-capture" src="{{ site.racine }}/assets/images/captures/vpn-monitor.png" alt="Die Karte VPN Monitor: die Peers eines Servers, verbunden oder nicht, mit ihrem Datenverkehr" width="560">

Echte Karte, Demonstrationsdaten.
{: .et-note-capture }

## Unterstützte Server

| Konnektor | Was er liest | Was er außerdem kann |
|:---|:---|:---|
| **WireGuard**, über WGDashboard | Alle Peers, verbunden oder nicht | Eine Schnittstelle starten und stoppen, einen Peer sperren, seine Zähler zurücksetzen, die momentane Datenrate messen |
| **OpenVPN**, Management-Schnittstelle | Die verbundenen Clients | Einen Client trennen |
| **OpenVPN**, Statusdatei | Die verbundenen Clients | — |

Entitäten werden nur für das angelegt, was ein Konnektor wirklich kann: Eine
Statusdatei liefert Sensoren und nichts, das vorgibt, auf den Server
einzuwirken.

## Geräte und Entitäten

Drei Ebenen: der Server, seine Tunnel, deren Peers. Für jeden Peer: verbunden
oder nicht, seit wann, empfangene und gesendete Datenmengen, öffentliche
Adresse und ein Zugangsschalter, wenn der Server es erlaubt.

Ein Eintrag je Server; eine einzige Karte kann mehrere anzeigen.
