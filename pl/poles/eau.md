---
title: Woda na zewnątrz
layout: default
nav_order: 30
has_children: true
permalink: /poles/eau/
lang: pl
---

{% include retour.html %}

# Woda na zewnątrz
{: .no_toc }

Basen i studnia: woda, która krąży na zewnątrz.
{: .fs-5 .fw-300 }

Te projekty łączą te same ograniczenia: tani sprzęt, który trzeba nakłonić do
mówienia, pompy do ochrony i decyzje zależne bardziej od pogody i pory roku
niż od stałego harmonogramu.

Wokół basenu trzy sklepowe urządzenia stają się lokalne: przykrycie widzi
kamera, a regulator pH i pompa ciepła są sterowane przez RS-485 — z ESP32 albo
przez konwerter sieciowy z
[Mostem Modbus](https://github.com/Elwinmage/ha-usr-modbus-bridge).

## Projekty

{% include liste-projets.html pole="eau" %}
