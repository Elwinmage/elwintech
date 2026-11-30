---
title: Pool Cover
layout: default
parent: Woda na zewnątrz
pole: eau
nav_order: 1
permalink: /projets/pool-cover/
lang: pl
---

{% include retour.html %}

# Pool Cover
{: .no_toc }

Wiedzieć, czy przykrycie basenu jest rozłożone, dzięki kamerze, bez
montowania ani jednego czujnika.
{: .fs-5 .fw-300 }

`ha-pool-cover-component` · domena `pool_cover` · [repozytorium GitHub](https://github.com/Elwinmage/ha-pool-cover-component)

## Co robi

Jeden `binary_sensor`: przykrycie leży na wodzie albo jest schowane.
Integracja pobiera obraz z kamery, która i tak obserwuje basen, i decyduje na
podstawie koloru powierzchni wody, niczego więcej.

## Jak zapada decyzja

Każdy piksel strefy basenu jest porównywany z dwoma kolorami odniesienia
wyuczonymi podczas kalibracji — gołą wodą i przykryciem. Porównanie odbywa się
na odcieniu, niezależnie od jasności: te same odniesienia służą w dzień i w
nocy, w świetle reflektora kamery.

Piksel, który nie przypomina ani jednego, ani drugiego — liść, piana, odbicie
nieba — nie głosuje. Jeśli jest ich zbyt wiele, integracja odpowiada
*nieznany*, zamiast zgadywać.

Nawijarka nie jest punktem odniesienia: stoi na kółkach i może wyjechać z
kadru. Głosuje tylko woda.

## Kalibracja kliknięciem

Strefę basenu obrysowuje się w osobnej karcie, potem wystarczy jedno
kliknięcie na przykryciu. Kliknięcie niesie własną odpowiedź: jeśli trafia w
strefę basenu, przykrycie leży na wodzie; w przeciwnym razie jest schowane, a
oba odniesienia zostają wyuczone za jednym razem.

Nic nie jest związane z kolorem plandeki. Biała roleta lamelowa odróżnia się
od wody co najmniej tak dobrze jak niebieska folia bąbelkowa.

## Rytm

Domyślnie jedno sprawdzenie co pięć minut w dzień i co pół godziny w nocy:
plandeka prawie nigdy nie rusza się w nocy. Jeśli kamera ma reflektor, jest on
włączany na czas zdjęcia, a potem wyłączany — także wtedy, gdy przechwycenie
się nie powiedzie.
