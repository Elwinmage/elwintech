---
title: Infrastructure
layout: default
nav_order: 50
has_children: true
permalink: /poles/infrastructure/
lang: en
---

{% include retour.html %}

# Infrastructure
{: .no_toc }

What keeps everything else running, and that nobody looks at until it breaks.
{: .fs-5 .fw-300 }

Servers, backups, a VPN, git repositories being modified: so many things that
have no entity in Home Assistant by default, and that are nevertheless handy
to see on the same dashboard as the rest of the house.

{% include galerie.html taille="large" images="captures/host-agent.png|Host Agent: disks, backups and health of a server (demonstration data);captures/vpn-monitor.png|VPN Monitor: the peers of a server, connected or not (demonstration data);git-repo-monitor/carte.png|Git Repo Monitor: an unfolded repository, its workflows and its latest release" %}

## The projects

{% include liste-projets.html pole="infrastructure" %}
