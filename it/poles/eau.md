---
title: Acqua esterna
layout: default
nav_order: 30
has_children: true
permalink: /poles/eau/
lang: it
---

{% include retour.html %}

# Acqua esterna
{: .no_toc }

Piscina e pozzo: l'acqua che circola fuori.
{: .fs-5 .fw-300 }

Questi progetti condividono gli stessi vincoli: hardware economico da far
parlare, pompe da proteggere, e decisioni che dipendono dal meteo e dalla
stagione più che da un orario fisso.

Attorno alla vasca, tre apparecchi commerciali vengono resi locali: la
copertura è vista dalla telecamera, il regolatore di pH e la pompa di calore
sono comandati in RS-485 — da un ESP32, o da un convertitore di rete con il
[Bridge Modbus](https://github.com/Elwinmage/ha-usr-modbus-bridge).

## I progetti

{% include liste-projets.html pole="eau" %}
