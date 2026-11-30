---
title: VPN Monitor
layout: default
parent: Infrastruktura
pole: infrastructure
nav_order: 2
permalink: /projets/vpn-monitor/
lang: pl
---

{% include retour.html %}

# VPN Monitor
{: .no_toc }

Kto jest połączony z VPN, od kiedy i z jakim ruchem.
{: .fs-5 .fw-300 }

`ha-vpn-monitor-component` · domena `vpn_monitor` · [repozytorium GitHub](https://github.com/Elwinmage/ha-vpn-monitor-component)

<img class="et-capture" src="{{ site.racine }}/assets/images/captures/vpn-monitor.png" alt="Karta VPN Monitor: peery serwera, połączone lub nie, z ich ruchem" width="560">

Prawdziwa karta, dane demonstracyjne.
{: .et-note-capture }

## Obsługiwane serwery

| Konektor | Co odczytuje | Co jeszcze potrafi |
|:---|:---|:---|
| **WireGuard**, przez WGDashboard | Wszystkie peery, połączone lub nie | Uruchomić i zatrzymać interfejs, zablokować peera, wyzerować jego liczniki, zmierzyć chwilową przepustowość |
| **OpenVPN**, interfejs zarządzania | Połączonych klientów | Rozłączyć klienta |
| **OpenVPN**, plik stanu | Połączonych klientów | — |

Encje są tworzone tylko dla tego, co konektor naprawdę potrafi: plik stanu
daje czujniki i nic, co udawałoby działanie na serwerze.

## Urządzenia i encje

Trzy poziomy: serwer, jego tunele, ich peery. Dla każdego peera: połączony
lub nie, od kiedy, ilość danych odebranych i wysłanych, adres publiczny oraz
przełącznik dostępu, gdy serwer na to pozwala.

Jeden wpis na serwer; jedna karta może pokazywać kilka.
