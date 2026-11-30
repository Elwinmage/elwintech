---
title: EMEC pH / Redox
layout: default
parent: Woda na zewnątrz
pole: eau
nav_order: 2
permalink: /projets/emec/
lang: pl
---

{% include retour.html %}

# EMEC pH / Redox
{: .no_toc }

Basenowy regulator pH i Redox, odczytywany i ustawiany z Home Assistant, bez
chmury i bez bramki.
{: .fs-5 .fw-300 }

`ha-esphome-emec` · zewnętrzny komponent ESPHome · [repozytorium GitHub](https://github.com/Elwinmage/ha-esphome-emec)

Zweryfikowany na symulowanym regulatorze, jeszcze nie na prawdziwym WDPHRH z
ESP32: najpierw sprawdź odczyty, zanim zaufasz zapisom.
{: .note }

## Co robi

ESP32 podłącza się do magistrali RS-485 regulatora **EMEC WDPHRH**, tak jak
robi to bramka BT ETH producenta, i może z nią współistnieć. Odczytuje na żywo
pH i Redox, alarmy i wszystkie ustawienia, a to, co da się ustawić — wartości
zadane, procenty dozowania, tryby pracy, alarmy, przepływ, wejścia cyfrowe —
udostępnia jako zwykłe encje ESPHome.

## Jak rozmawia

WDPHRH nie mówi w Modbus, lecz w protokole ASCII z rodziny ERMES, w którym ESP
jest urządzeniem nadrzędnym:

- **sygnał życia co 500 ms**, bez którego regulator przestaje odpowiadać;
- **cykl odczytu** w każdym interwale aktualizacji, publikujący tylko to, co
  się zmieniło;
- **zapis w trzech krokach**: ponownie odczytać grupę, zmienić jedno pole,
  zapisać całą grupę, a potem odczytać jeszcze raz. Encja pokazuje nową
  wartość dopiero po jej potwierdzeniu: odrzucony zapis nie zostawia błędnej
  wartości w Home Assistant.

## Nietypowe odczyty

Sonda albo długi kabel zwracają czasem absurdalną wartość przez jeden lub dwa
odczyty. pH i Redox są porównywane z ostatnim normalnym odczytem: pojedynczy
skok jest ignorowany, a utrzymujące się odchylenie wywołuje alarm, zamiast
zafałszowywać wykresy.

## Sprzęt

Dowolny ESP32 i transceiver RS-485, najlepiej z automatycznym przełączaniem
kierunku (typu MAX13487E): cztery przewody i żadnego pinu kierunku do
sterowania.

## Dwie drogi do tego samego regulatora

Ten komponent to bliźniak ESPHome obsługi EMEC w
[Moście Modbus](https://github.com/Elwinmage/ha-usr-modbus-bridge): ten sam
protokół, te same encje. Zmienia się tylko miejsce, w którym działa kod — na
ESP albo w integracji Home Assistant za konwerterem RS-485 na Ethernet.
