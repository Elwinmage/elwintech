---
title: VPN Monitor
layout: default
parent: Infrastructure
pole: infrastructure
nav_order: 2
permalink: /projets/vpn-monitor/
lang: en
---

{% include retour.html %}

# VPN Monitor
{: .no_toc }

Who is connected to the VPN, since when, and with how much traffic.
{: .fs-5 .fw-300 }

`ha-vpn-monitor-component` · domain `vpn_monitor` · [GitHub repository](https://github.com/Elwinmage/ha-vpn-monitor-component)

<img class="et-capture" src="{{ site.racine }}/assets/images/captures/vpn-monitor.png" alt="The VPN Monitor card: the peers of a server, connected or not, with their traffic" width="560">

Real card, demonstration data.
{: .et-note-capture }

## Supported servers

| Connector | What it reads | What it can also do |
|:---|:---|:---|
| **WireGuard**, through WGDashboard | All peers, connected or not | Start and stop an interface, block a peer, reset its counters, measure the instantaneous rate |
| **OpenVPN**, management interface | Connected clients | Disconnect a client |
| **OpenVPN**, status file | Connected clients | — |

Entities are only created for what a connector can really do: a status file
gives sensors, and nothing that pretends to act on the server.

## Devices and entities

Three levels: the server, its tunnels, their peers. For each peer: connected
or not, since when, volumes received and sent, public address, and an access
switch when the server allows it.

One entry per server; a single card can show several.
