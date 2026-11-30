---
title: Hayward-warmtepomp
layout: default
parent: Water buiten
pole: eau
nav_order: 3
permalink: /projets/hayward/
lang: nl
---

{% include retour.html %}

# Hayward-warmtepomp
{: .no_toc }

De warmtepomp van het zwembad als een `climate`-entiteit, zonder cloud en
zonder gateway.
{: .fs-5 .fw-300 }

`ha-esphome-hayward` · extern ESPHome-component · [GitHub-repository](https://github.com/Elwinmage/ha-esphome-hayward)

## Wat het doet

Een ESP32 neemt op de RS-485-bus de plaats in van de wifi-module van een
*inverter*-warmtepomp **Hayward / Silverline**. Hij leest alles wat de pomp
uitzendt en biedt een volledige `climate`-entiteit aan — aan en uit,
verwarmen, koelen of automatisch, doeltemperatuur — met haar sensoren.

| Entiteit | Wat ze geeft |
|:---|:---|
| Warmtepomp | Werking, modus, setpoint, watertemperatuur, huidige actie |
| Water | Temperatuur aan de ingang en aan de uitgang |
| Lucht | Omgevingstemperatuur en uitblaastemperatuur |
| Compressor | Stroom |
| Ventilator | Snelheid |

## Voor welke pompen

De recente modellen met aanraakscherm, waarvan de wifi-module een protocol
spreekt met frames zoals Modbus, op 9600 baud. De oudere eendraadsregelaars,
PC1000 en PC1001, vallen er niet onder.

## Hoe het praat

Op deze bus is de printplaat van de pomp de master: ze zendt haar metingen één
keer per seconde uit en bevraagt elk randapparaat. Het component antwoordt in
de plaats van de wifi-module, met de juiste identiteit en een lichte
vertraging — de printplaat houdt de lijn nog enkele tientallen milliseconden
vast na haar vraag, en een onmiddellijk antwoord zou worden weggedrukt.

Om een instelling te wijzigen, zet het een vlag in zijn antwoord; de
printplaat komt dan het gewijzigde blok teruglezen en past de wijziging toe.

## Hardware

Om het even welke ESP32 en een RS-485-transceiver, bij voorkeur met
automatische richtingsomschakeling (type MAX13487E), gevoed op 3,3 V. De
gemeenschappelijke massa tussen de ESP, de module en de bus is verplicht.

## Met een netwerkconverter

De [Modbus-brug](https://github.com/Elwinmage/ha-usr-modbus-bridge) stuurt
dezelfde warmtepomp aan via een converter van RS-485 naar Ethernet en een Home
Assistant-integratie, naast de filterpomp.
