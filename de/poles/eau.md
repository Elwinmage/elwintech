---
title: Wasser im Außenbereich
layout: default
nav_order: 30
has_children: true
permalink: /poles/eau/
lang: de
---

{% include retour.html %}

# Wasser im Außenbereich
{: .no_toc }

Pool und Brunnen: das Wasser, das draußen fließt.
{: .fs-5 .fw-300 }

Diese Projekte teilen dieselben Zwänge: günstige Hardware, die man zum Reden
bringen muss, Pumpen, die zu schützen sind, und Entscheidungen, die eher vom
Wetter und von der Jahreszeit abhängen als von einem festen Zeitplan.

Rund um das Becken werden drei handelsübliche Geräte lokal gemacht: Die
Abdeckung wird von der Kamera gesehen, der pH-Regler und die Wärmepumpe werden
über RS-485 gesteuert — von einem ESP32 oder über einen Netzwerkkonverter mit
der [Modbus-Brücke](https://github.com/Elwinmage/ha-usr-modbus-bridge).

## Die Projekte

{% include liste-projets.html pole="eau" %}
