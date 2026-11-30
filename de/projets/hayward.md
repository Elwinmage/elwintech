---
title: Hayward-Wärmepumpe
layout: default
parent: Wasser im Außenbereich
pole: eau
nav_order: 3
permalink: /projets/hayward/
lang: de
---

{% include retour.html %}

# Hayward-Wärmepumpe
{: .no_toc }

Die Pool-Wärmepumpe als `climate`-Entität, ohne Cloud und ohne Gateway.
{: .fs-5 .fw-300 }

`ha-esphome-hayward` · externe ESPHome-Komponente · [GitHub-Repository](https://github.com/Elwinmage/ha-esphome-hayward)

## Was es tut

Ein ESP32 nimmt am RS-485-Bus den Platz des WLAN-Moduls einer
*Inverter*-Wärmepumpe **Hayward / Silverline** ein. Er liest alles, was die
Pumpe sendet, und stellt eine vollständige `climate`-Entität bereit — Ein und
Aus, Heizen, Kühlen oder Automatik, Solltemperatur — mit ihren Sensoren.

| Entität | Was sie liefert |
|:---|:---|
| Wärmepumpe | Betrieb, Modus, Sollwert, Wassertemperatur, aktuelle Aktion |
| Wasser | Temperatur am Einlass und am Auslass |
| Luft | Umgebungstemperatur und Ausblastemperatur |
| Kompressor | Strom |
| Lüfter | Drehzahl |

## Für welche Pumpen

Die neueren Modelle mit Touch-Bedienfeld, deren WLAN-Modul ein wie Modbus
gerahmtes Protokoll mit 9600 Baud spricht. Die älteren Eindraht-Steuerungen
PC1000 und PC1001 werden nicht abgedeckt.

## Wie es spricht

Auf diesem Bus ist die Platine der Pumpe der Master: Sie sendet ihre Messwerte
einmal pro Sekunde und fragt jedes Peripheriegerät ab. Die Komponente antwortet
anstelle des WLAN-Moduls, mit der richtigen Identität und einer leichten
Verzögerung — die Platine hält die Leitung nach ihrer Frage noch einige zehn
Millisekunden, und eine sofortige Antwort würde überlagert.

Um eine Einstellung zu ändern, setzt sie ein Flag in ihrer Antwort; die
Platine liest daraufhin den geänderten Block zurück und übernimmt die Änderung.

## Hardware

Ein beliebiger ESP32 und ein RS-485-Transceiver, vorzugsweise mit
automatischer Richtungsumschaltung (Typ MAX13487E), mit 3,3 V versorgt. Die
gemeinsame Masse zwischen ESP, Modul und Bus ist Pflicht.

## Mit einem Netzwerkkonverter

Die [Modbus-Brücke](https://github.com/Elwinmage/ha-usr-modbus-bridge) steuert
dieselbe Wärmepumpe über einen Konverter von RS-485 auf Ethernet und eine
Home-Assistant-Integration, neben der Filterpumpe.
