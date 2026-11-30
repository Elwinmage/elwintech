---
title: Water buiten
layout: default
nav_order: 30
has_children: true
permalink: /poles/eau/
lang: nl
---

{% include retour.html %}

# Water buiten
{: .no_toc }

Zwembad en put: het water dat buiten stroomt.
{: .fs-5 .fw-300 }

Deze projecten delen dezelfde beperkingen: goedkope hardware die je aan het
praten moet krijgen, pompen die beschermd moeten worden, en beslissingen die
eerder van het weer en het seizoen afhangen dan van een vast schema.

Rond het zwembad worden drie apparaten uit de winkel lokaal gemaakt: de
afdekking wordt door de camera gezien, de pH-regelaar en de warmtepomp worden
via RS-485 aangestuurd — door een ESP32, of door een netwerkconverter met de
[Modbus-brug](https://github.com/Elwinmage/ha-usr-modbus-bridge).

## De projecten

{% include liste-projets.html pole="eau" %}
