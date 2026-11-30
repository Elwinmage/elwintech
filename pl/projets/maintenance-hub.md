---
title: Maintenance Hub
layout: default
parent: Konserwacja
pole: entretien
nav_order: 1
permalink: /projets/maintenance-hub/
lang: pl
---

{% include retour.html %}

# Maintenance Hub
{: .no_toc }

Zadania konserwacyjne w domu, według miejsca i urządzenia.
{: .fs-5 .fw-300 }

`ha-maintenance-hub` · domena `maintenance_hub` · [repozytorium GitHub](https://github.com/Elwinmage/ha-maintenance-hub)

<img class="et-capture" src="{{ site.racine }}/assets/images/captures/maintenance-hub.png" alt="Karta Maintenance Hub: zadania pogrupowane według urządzenia, z terminem" width="560">

Prawdziwa karta, dane demonstracyjne.
{: .et-note-capture }

## Zasada

Trzy poziomy: **miejsce**, które nazywa się samemu (dom główny, drugi dom,
basen), **urządzenie** — sprzęt znany Home Assistant albo zwykła pozycja
wpisana ręcznie — oraz jego **zadania**, każde ze swoją częstotliwością.

Zadanie jest kroczące — „co dwa tygodnie od ostatniego razu” — albo sezonowe
— „co roku 15 października”: zimowania czy przeglądu kotła nie robi się co 90
dni. Te, które wynikają z obowiązku prawnego, są odpowiednio oznaczone.

## W Home Assistant

- **Jeden czujnik na zadanie**, którego stanem jest termin: wystarczy prosty
  wyzwalacz czasowy, by na nim automatyzować.
- **Jedna lista zadań na miejsce**, z tym, co wkrótce nadejdzie; odhaczenie
  pozycji zapisuje wykonanie konserwacji.
- **Karta**, dostarczana przez integrację, która pokazuje stan każdego
  zadania i pozwala je zatwierdzić, zmienić jego interwał albo wyciszyć jego
  przypomnienia. Pokazuje też zadania akwarium: jeden widok na wszystko, co
  jest do zrobienia.

Trzy usługi — `reset`, `set_frequency`, `set_notify` — załatwiają resztę: na
przykład zatwierdzenie konserwacji z etykiety NFC naklejonej na pompie.

## Katalog

Około czterdziestu typów urządzeń i ponad sto gotowych zadań — pompa
basenowa, elektrolizer, pompa ciepła, kocioł, klimatyzator, czujniki dymu,
podlewanie — pochodzi z katalogu
[`reeftech-catalog`]({{ '/projets/catalogues/' | relative_url }}),
pobieranego i aktualizowanego przez integrację.

{% include galerie.html dossier="catalogues" taille="petite" images="reeftech/pompe-de-brassage.webp|Pompa;reeftech/chauffage.webp|Grzałka;reeftech/sterilisateur-uv.webp|Sterylizator UV;reeftech/ecumeur.webp|Odpieniacz" %}

## Wspólny kod

Renderowanie jest współdzielone z kartą akwarium przez moduł
`ha-maintenance-ui`: poprawka wyświetlania służy obu.
