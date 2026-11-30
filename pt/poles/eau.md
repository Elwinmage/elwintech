---
title: Água exterior
layout: default
nav_order: 30
has_children: true
permalink: /poles/eau/
lang: pt
---

{% include retour.html %}

# Água exterior
{: .no_toc }

Piscina e poço: a água que circula lá fora.
{: .fs-5 .fw-300 }

Estes projetos partilham as mesmas limitações: hardware barato que é preciso
pôr a falar, bombas a proteger, e decisões que dependem do tempo e da estação
mais do que de um horário fixo.

À volta da piscina, três aparelhos comerciais tornam-se locais: a cobertura é
vista pela câmara, o regulador de pH e a bomba de calor são comandados por
RS-485 — por um ESP32, ou por um conversor de rede com a
[Ponte Modbus](https://github.com/Elwinmage/ha-usr-modbus-bridge).

## Os projetos

{% include liste-projets.html pole="eau" %}
