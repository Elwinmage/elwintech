---
title: Infrastructuur
layout: default
nav_order: 50
has_children: true
permalink: /poles/infrastructure/
lang: nl
---

{% include retour.html %}

# Infrastructuur
{: .no_toc }

Wat al de rest draaiende houdt, en waar je pas naar kijkt als het stukgaat.
{: .fs-5 .fw-300 }

Servers, back-ups, een VPN, git-repository's die volop gewijzigd worden:
allemaal dingen die standaard geen entiteit hebben in Home Assistant, en die
je toch graag op hetzelfde dashboard ziet als de rest van het huis.

{% include galerie.html taille="large" images="captures/host-agent.png|Host Agent: schijven, back-ups en gezondheid van een server (demonstratiegegevens);captures/vpn-monitor.png|VPN Monitor: de peers van een server, verbonden of niet (demonstratiegegevens);git-repo-monitor/carte.png|Git Repo Monitor: een uitgeklapte repository, haar workflows en haar laatste release" %}

## De projecten

{% include liste-projets.html pole="infrastructure" %}
