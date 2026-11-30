---
title: Pompa ciepła Hayward
layout: default
parent: Woda na zewnątrz
pole: eau
nav_order: 3
permalink: /projets/hayward/
lang: pl
---

{% include retour.html %}

# Pompa ciepła Hayward
{: .no_toc }

Basenowa pompa ciepła jako encja `climate`, bez chmury i bez bramki.
{: .fs-5 .fw-300 }

`ha-esphome-hayward` · zewnętrzny komponent ESPHome · [repozytorium GitHub](https://github.com/Elwinmage/ha-esphome-hayward)

## Co robi

ESP32 zajmuje na magistrali RS-485 miejsce modułu Wi-Fi pompy ciepła typu
*inverter* **Hayward / Silverline**. Odczytuje wszystko, co pompa rozgłasza, i
udostępnia pełną encję `climate` — włączanie i wyłączanie, grzanie, chłodzenie
lub tryb automatyczny, temperaturę zadaną — wraz z czujnikami.

| Encja | Co daje |
|:---|:---|
| Pompa ciepła | Praca, tryb, wartość zadana, temperatura wody, bieżące działanie |
| Woda | Temperatura na wejściu i na wyjściu |
| Powietrze | Temperatura otoczenia i temperatura tłoczenia |
| Sprężarka | Prąd |
| Wentylator | Prędkość |

## Dla jakich pomp

Nowsze modele z panelem dotykowym, których moduł Wi-Fi mówi protokołem o
ramkach takich jak Modbus, z prędkością 9600 bodów. Starsze sterowniki
jednoprzewodowe, PC1000 i PC1001, nie są objęte.

## Jak rozmawia

Na tej magistrali urządzeniem nadrzędnym jest płyta pompy: rozgłasza swoje
pomiary raz na sekundę i odpytuje każde urządzenie peryferyjne. Komponent
odpowiada zamiast modułu Wi-Fi, z właściwą tożsamością i lekkim opóźnieniem —
płyta trzyma linię jeszcze przez kilkadziesiąt milisekund po swoim pytaniu, a
natychmiastowa odpowiedź zostałaby zagłuszona.

Aby zmienić ustawienie, podnosi flagę w swojej odpowiedzi; płyta przychodzi
wtedy ponownie odczytać zmieniony blok i stosuje zmianę.

## Sprzęt

Dowolny ESP32 i transceiver RS-485, najlepiej z automatycznym przełączaniem
kierunku (typu MAX13487E), zasilany napięciem 3,3 V. Wspólna masa między ESP,
modułem i magistralą jest obowiązkowa.

## Z konwerterem sieciowym

[Most Modbus](https://github.com/Elwinmage/ha-usr-modbus-bridge) steruje tą
samą pompą ciepła przez konwerter RS-485 na Ethernet i integrację Home
Assistant, obok pompy filtracyjnej.
