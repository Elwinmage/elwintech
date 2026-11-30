---
title: VPN Monitor
layout: default
parent: Infraestructura
pole: infrastructure
nav_order: 2
permalink: /projets/vpn-monitor/
lang: es
---

{% include retour.html %}

# VPN Monitor
{: .no_toc }

Quién está conectado a la VPN, desde cuándo, y con qué tráfico.
{: .fs-5 .fw-300 }

`ha-vpn-monitor-component` · dominio `vpn_monitor` · [repositorio GitHub](https://github.com/Elwinmage/ha-vpn-monitor-component)

<img class="et-capture" src="{{ site.racine }}/assets/images/captures/vpn-monitor.png" alt="La tarjeta VPN Monitor: los pares de un servidor, conectados o no, con su tráfico" width="560">

Tarjeta real, datos de demostración.
{: .et-note-capture }

## Servidores compatibles

| Conector | Lo que lee | Lo que también sabe hacer |
|:---|:---|:---|
| **WireGuard**, mediante WGDashboard | Todos los pares, conectados o no | Arrancar y detener una interfaz, bloquear un par, poner a cero sus contadores, medir el caudal instantáneo |
| **OpenVPN**, interfaz de gestión | Los clientes conectados | Desconectar un cliente |
| **OpenVPN**, archivo de estado | Los clientes conectados | — |

Las entidades solo se crean para lo que un conector sabe hacer realmente: un
archivo de estado da sensores, y nada que pretenda actuar sobre el servidor.

## Dispositivos y entidades

Tres niveles: el servidor, sus túneles, sus pares. Para cada par: conectado o
no, desde cuándo, volúmenes recibidos y enviados, dirección pública, y un
interruptor de acceso cuando el servidor lo permite.

Una entrada por servidor; una misma tarjeta puede mostrar varios.
