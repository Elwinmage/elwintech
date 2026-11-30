---
title: Infrastruktur
layout: default
nav_order: 50
has_children: true
permalink: /poles/infrastructure/
lang: de
---

{% include retour.html %}

# Infrastruktur
{: .no_toc }

Was alles Übrige am Laufen hält und was man erst ansieht, wenn es kaputtgeht.
{: .fs-5 .fw-300 }

Server, Backups, ein VPN, Git-Repositorys mitten in der Bearbeitung: lauter
Dinge, die in Home Assistant standardmäßig keine Entität haben und die man
trotzdem gern auf demselben Dashboard sieht wie den Rest des Hauses.

{% include galerie.html taille="large" images="captures/host-agent.png|Host Agent: Festplatten, Backups und Zustand eines Servers (Demonstrationsdaten);captures/vpn-monitor.png|VPN Monitor: die Peers eines Servers, verbunden oder nicht (Demonstrationsdaten);git-repo-monitor/carte.png|Git Repo Monitor: ein aufgeklapptes Repository, seine Workflows und sein letztes Release" %}

## Die Projekte

{% include liste-projets.html pole="infrastructure" %}
