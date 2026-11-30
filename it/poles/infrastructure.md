---
title: Infrastruttura
layout: default
nav_order: 50
has_children: true
permalink: /poles/infrastructure/
lang: it
---

{% include retour.html %}

# Infrastruttura
{: .no_toc }

Ciò che fa funzionare tutto il resto, e che si guarda solo quando si rompe.
{: .fs-5 .fw-300 }

Server, backup, una VPN, repository git in corso di modifica: altrettante cose
che non hanno un'entità in Home Assistant per impostazione predefinita, e che
è comunque comodo vedere sulla stessa dashboard del resto della casa.

{% include galerie.html taille="large" images="captures/host-agent.png|Host Agent: dischi, backup e salute di un server (dati dimostrativi);captures/vpn-monitor.png|VPN Monitor: i peer di un server, connessi o no (dati dimostrativi);git-repo-monitor/carte.png|Git Repo Monitor: un repository espanso, i suoi workflow e la sua ultima release" %}

## I progetti

{% include liste-projets.html pole="infrastructure" %}
