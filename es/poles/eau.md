---
title: Agua exterior
layout: default
nav_order: 30
has_children: true
permalink: /poles/eau/
lang: es
---

{% include retour.html %}

# Agua exterior
{: .no_toc }

Piscina y pozo: el agua que circula fuera.
{: .fs-5 .fw-300 }

Estos proyectos comparten las mismas limitaciones: hardware barato al que hay
que hacer hablar, bombas que proteger, y decisiones que dependen del tiempo y
de la estación más que de un horario fijo.

Alrededor de la piscina, tres aparatos comerciales pasan a ser locales: la
cubierta la ve la cámara, y el regulador de pH y la bomba de calor se
controlan por RS-485 — con un ESP32, o con un conversor de red mediante el
[Puente Modbus](https://github.com/Elwinmage/ha-usr-modbus-bridge).

## Los proyectos

{% include liste-projets.html pole="eau" %}
