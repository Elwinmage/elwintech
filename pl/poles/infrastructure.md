---
title: Infrastruktura
layout: default
nav_order: 50
has_children: true
permalink: /poles/infrastructure/
lang: pl
---

{% include retour.html %}

# Infrastruktura
{: .no_toc }

To, co utrzymuje całą resztę przy życiu i na co patrzy się dopiero, gdy się
zepsuje.
{: .fs-5 .fw-300 }

Serwery, kopie zapasowe, VPN, repozytoria git w trakcie zmian: tyle rzeczy,
które domyślnie nie mają encji w Home Assistant, a które jednak wygodnie jest
widzieć na tym samym pulpicie co resztę domu.

{% include galerie.html taille="large" images="captures/host-agent.png|Host Agent: dyski, kopie zapasowe i stan serwera (dane demonstracyjne);captures/vpn-monitor.png|VPN Monitor: peery serwera, połączone lub nie (dane demonstracyjne);git-repo-monitor/carte.png|Git Repo Monitor: rozwinięte repozytorium, jego workflow i ostatnie wydanie" %}

## Projekty

{% include liste-projets.html pole="infrastructure" %}
