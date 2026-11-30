---
title: Infraestrutura
layout: default
nav_order: 50
has_children: true
permalink: /poles/infrastructure/
lang: pt
---

{% include retour.html %}

# Infraestrutura
{: .no_toc }

O que faz funcionar tudo o resto, e para que só se olha quando avaria.
{: .fs-5 .fw-300 }

Servidores, cópias de segurança, uma VPN, repositórios git em plena
modificação: outras tantas coisas que não têm entidade no Home Assistant por
omissão, e que no entanto dá jeito ver no mesmo painel que o resto da casa.

{% include galerie.html taille="large" images="captures/host-agent.png|Host Agent: discos, cópias de segurança e saúde de um servidor (dados de demonstração);captures/vpn-monitor.png|VPN Monitor: os pares de um servidor, ligados ou não (dados de demonstração);git-repo-monitor/carte.png|Git Repo Monitor: um repositório expandido, os seus workflows e a sua última release" %}

## Os projetos

{% include liste-projets.html pole="infrastructure" %}
