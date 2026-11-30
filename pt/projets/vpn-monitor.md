---
title: VPN Monitor
layout: default
parent: Infraestrutura
pole: infrastructure
nav_order: 2
permalink: /projets/vpn-monitor/
lang: pt
---

{% include retour.html %}

# VPN Monitor
{: .no_toc }

Quem está ligado à VPN, desde quando, e com que tráfego.
{: .fs-5 .fw-300 }

`ha-vpn-monitor-component` · domínio `vpn_monitor` · [repositório GitHub](https://github.com/Elwinmage/ha-vpn-monitor-component)

<img class="et-capture" src="{{ site.racine }}/assets/images/captures/vpn-monitor.png" alt="O cartão VPN Monitor: os pares de um servidor, ligados ou não, com o seu tráfego" width="560">

Cartão real, dados de demonstração.
{: .et-note-capture }

## Servidores suportados

| Conector | O que lê | O que também sabe fazer |
|:---|:---|:---|
| **WireGuard**, através do WGDashboard | Todos os pares, ligados ou não | Arrancar e parar uma interface, bloquear um par, repor os seus contadores a zero, medir o débito instantâneo |
| **OpenVPN**, interface de gestão | Os clientes ligados | Desligar um cliente |
| **OpenVPN**, ficheiro de estado | Os clientes ligados | — |

As entidades só são criadas para o que um conector sabe realmente fazer: um
ficheiro de estado dá sensores, e nada que pretenda agir sobre o servidor.

## Dispositivos e entidades

Três níveis: o servidor, os seus túneis, os pares destes. Para cada par:
ligado ou não, desde quando, volumes recebidos e enviados, endereço público, e
um interruptor de acesso quando o servidor o permite.

Uma entrada por servidor; um mesmo cartão pode mostrar vários.
