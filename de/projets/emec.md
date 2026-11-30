---
title: EMEC pH / Redox
layout: default
parent: Wasser im Außenbereich
pole: eau
nav_order: 2
permalink: /projets/emec/
lang: de
---

{% include retour.html %}

# EMEC pH / Redox
{: .no_toc }

Der pH- und Redox-Regler des Pools, von Home Assistant aus gelesen und
eingestellt, ohne Cloud und ohne Gateway.
{: .fs-5 .fw-300 }

`ha-esphome-emec` · externe ESPHome-Komponente · [GitHub-Repository](https://github.com/Elwinmage/ha-esphome-emec)

An einem simulierten Regler validiert, noch nicht an einem echten WDPHRH von
einem ESP32 aus: Prüfen Sie zuerst die Messwerte, bevor Sie sich auf die
Schreibvorgänge verlassen.
{: .note }

## Was es tut

Ein ESP32 wird an den RS-485-Bus des Reglers **EMEC WDPHRH** angeschlossen,
wie es das BT-ETH-Gateway des Herstellers tut, und kann neben diesem bestehen.
Er liest pH und Redox live, die Alarme und alle Einstellungen und stellt das
Einstellbare — Sollwerte, Dosierprozente, Betriebsarten, Alarme, Durchfluss,
digitale Eingänge — als gewöhnliche ESPHome-Entitäten bereit.

## Wie es spricht

Der WDPHRH spricht kein Modbus, sondern ein ASCII-Protokoll der ERMES-Familie,
in dem der ESP der Master ist:

- ein **Herzschlag alle 500 ms**, ohne den der Regler nicht mehr antwortet;
- ein **Lesezyklus** bei jedem Aktualisierungsintervall, der nur
  veröffentlicht, was sich geändert hat;
- ein **Schreiben in drei Schritten**: die Gruppe erneut lesen, ein Feld
  ändern, die ganze Gruppe zurückschreiben, dann erneut lesen. Die Entität
  zeigt den neuen Wert erst, wenn er bestätigt ist: Ein abgelehnter
  Schreibvorgang hinterlässt keinen falschen Wert in Home Assistant.

## Ausreißer bei den Messwerten

Eine Sonde oder ein langes Kabel liefert manchmal für ein oder zwei Messungen
einen absurden Wert. pH und Redox werden mit dem letzten normalen Messwert
verglichen: Eine einzelne Spitze wird ignoriert, und eine anhaltende
Abweichung löst einen Alarm aus, statt die Kurven zu verfälschen.

## Hardware

Ein beliebiger ESP32 und ein RS-485-Transceiver, vorzugsweise mit
automatischer Richtungsumschaltung (Typ MAX13487E): vier Drähte und kein
Richtungspin, der anzusteuern wäre.

## Zwei Wege zum selben Regler

Diese Komponente ist der ESPHome-Zwilling der EMEC-Unterstützung der
[Modbus-Brücke](https://github.com/Elwinmage/ha-usr-modbus-bridge): dasselbe
Protokoll, dieselben Entitäten. Es ändert sich nur der Ort, an dem der Code
läuft — auf dem ESP oder in einer Home-Assistant-Integration hinter einem
Konverter von RS-485 auf Ethernet.
