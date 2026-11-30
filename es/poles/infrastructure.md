---
title: Infraestructura
layout: default
nav_order: 50
has_children: true
permalink: /poles/infrastructure/
lang: es
---

{% include retour.html %}

# Infraestructura
{: .no_toc }

Lo que hace funcionar todo lo demás, y que nadie mira hasta que se rompe.
{: .fs-5 .fw-300 }

Servidores, copias de seguridad, una VPN, repositorios git en plena
modificación: otras tantas cosas que no tienen entidad en Home Assistant por
defecto, y que sin embargo resulta cómodo ver en el mismo panel que el resto de
la casa.

{% include galerie.html taille="large" images="captures/host-agent.png|Host Agent: discos, copias de seguridad y salud de un servidor (datos de demostración);captures/vpn-monitor.png|VPN Monitor: los pares de un servidor, conectados o no (datos de demostración);git-repo-monitor/carte.png|Git Repo Monitor: un repositorio desplegado, sus workflows y su última release" %}

## Los proyectos

{% include liste-projets.html pole="infrastructure" %}
