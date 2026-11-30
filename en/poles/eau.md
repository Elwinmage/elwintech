---
title: Outdoor water
layout: default
nav_order: 30
has_children: true
permalink: /poles/eau/
lang: en
---

{% include retour.html %}

# Outdoor water
{: .no_toc }

Pool and well: the water that flows outside.
{: .fs-5 .fw-300 }

These projects share the same constraints: cheap hardware to get talking,
pumps to protect, and decisions that depend on the weather and the season
rather than on a fixed schedule.

Around the pool, three off-the-shelf devices are made local: the cover is
seen by the camera, the pH controller and the heat pump are driven over
RS-485 — by an ESP32, or by a network converter with the
[Modbus bridge](https://github.com/Elwinmage/ha-usr-modbus-bridge).

## The projects

{% include liste-projets.html pole="eau" %}
