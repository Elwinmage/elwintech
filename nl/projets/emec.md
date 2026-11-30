---
title: EMEC pH / Redox
layout: default
parent: Water buiten
pole: eau
nav_order: 2
permalink: /projets/emec/
lang: nl
---

{% include retour.html %}

# EMEC pH / Redox
{: .no_toc }

De pH- en Redox-regelaar van het zwembad, uitgelezen en ingesteld vanuit Home
Assistant, zonder cloud en zonder gateway.
{: .fs-5 .fw-300 }

`ha-esphome-emec` · extern ESPHome-component · [GitHub-repository](https://github.com/Elwinmage/ha-esphome-emec)

Gevalideerd op een gesimuleerde regelaar, nog niet op een echte WDPHRH vanaf
een ESP32: controleer eerst de metingen voor je op het schrijven vertrouwt.
{: .note }

## Wat het doet

Een ESP32 wordt aangesloten op de RS-485-bus van de regelaar **EMEC WDPHRH**,
zoals de BT ETH-gateway van de fabrikant dat doet, en kan ernaast bestaan. Hij
leest de pH en de Redox live uit, de alarmen en alle instellingen, en biedt
wat instelbaar is — setpoints, doseerpercentages, werkingsmodi, alarmen,
debiet, digitale ingangen — aan als gewone ESPHome-entiteiten.

## Hoe het praat

De WDPHRH spreekt geen Modbus, maar een ASCII-protocol van de ERMES-familie
waarin de ESP de master is:

- een **hartslag om de 500 ms**, zonder dewelke de regelaar niet meer
  antwoordt;
- een **leescyclus** bij elk update-interval, die alleen publiceert wat er
  veranderd is;
- een **schrijfactie in drie stappen**: de groep opnieuw lezen, één veld
  wijzigen, de hele groep terugschrijven, en dan opnieuw lezen. De entiteit
  toont de nieuwe waarde pas als ze bevestigd is: een geweigerde schrijfactie
  laat geen foute waarde achter in Home Assistant.

## Afwijkende metingen

Een sonde of een lange kabel geeft soms één of twee metingen lang een absurde
waarde. De pH en de Redox worden vergeleken met de laatste normale meting: een
alleenstaande piek wordt genegeerd, en een afwijking die aanhoudt doet een
alarm afgaan in plaats van de grafieken te vertekenen.

## Hardware

Om het even welke ESP32 en een RS-485-transceiver, bij voorkeur met
automatische richtingsomschakeling (type MAX13487E): vier draden, en geen
richtingspin om aan te sturen.

## Twee wegen naar dezelfde regelaar

Dit component is de ESPHome-tweeling van de EMEC-ondersteuning van de
[Modbus-brug](https://github.com/Elwinmage/ha-usr-modbus-bridge): hetzelfde
protocol, dezelfde entiteiten. Alleen de plaats waar de code draait verandert
— op de ESP, of in een Home Assistant-integratie achter een converter van
RS-485 naar Ethernet.
