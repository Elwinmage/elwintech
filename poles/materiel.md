---
title: Matériel et appareils
layout: default
nav_order: 70
has_children: false
permalink: /poles/materiel/
lang: fr
---

{% include retour.html %}

# Matériel et appareils
{: .no_toc }

Les cartes, les ponts et les appareils du commerce qu'on fait rentrer dans le
rang.
{: .fs-5 .fw-300 }

Deux familles ici. D'un côté les interfaces génériques — relais réseau, pont
RS485/Modbus, carte de mesure — qui servent à plusieurs pôles. De l'autre les
appareils du commerce dont le cloud est la seule porte d'entrée officielle, et
qu'on rend locaux en remplaçant leur firmware.

{% include galerie.html dossier="materiel" taille="large" images="usr-r16.png|USR-R16 : seize relais sur le réseau, pilotés comme des interrupteurs;pont-modbus.png|Pont Modbus : un convertisseur RS485 vers Ethernet, pour les pompes et les pompes à chaleur" %}

## Les projets

{% include liste-projets.html pole="materiel" %}
