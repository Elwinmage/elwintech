---
title: Git Repo Monitor
layout: default
parent: Infrastruktura
pole: infrastructure
nav_order: 3
permalink: /projets/git-repo-monitor/
lang: pl
---

{% include retour.html %}

# Git Repo Monitor
{: .no_toc }

Stan wszystkich swoich repozytoriów git, na jednym pulpicie.
{: .fs-5 .fw-300 }

`ha-git-repo-monitor` · [repozytorium GitHub](https://github.com/Elwinmage/ha-git-repo-monitor)

<img class="et-capture" src="{{ site.racine }}/assets/images/git-repo-monitor/carte.png" alt="Karta Git Repo Monitor: rozwinięte repozytorium z jego workflow, ostatnim wydaniem i pull requestami" width="560">

## Dlaczego

Gdy opiekuje się około dwudziestoma repozytoriami, klasycznym przeoczeniem nie
jest awaria: jest nim zmiana pozostawiona bez commita na jakiejś maszynie,
gałąź nigdy niewypchnięta albo nieudany workflow, którego się nie zauważyło.

## Dwa elementy

- **Demon** w Pythonie na maszynie, na której są kopie robocze. Publikuje
  wszystko przez MQTT, z automatycznym wykrywaniem Home Assistant.
- **Karta** Lovelace, instalowana przez Marketplace.

## Co pokazuje

| Pochodzenie | Dane |
|:---|:---|
| Repozytorium lokalne | Gałąź, commity do wypchnięcia lub pobrania, zmiany bez commita, ostatni tag, wersja, pokrycie testami |
| GitHub | Ostatnie uruchomienie każdego workflow, ostatnie wydanie i commity od tego czasu, otwarte pull requesty, issues, gwiazdki |
| Home Assistant | Aktywne instalacje, dla repozytoriów zawierających integrację |

## Odświeżane, gdy coś się zmienia

Bez odpytywania w pętli: zmiana w `.git` jest widoczna w ciągu dwóch sekund,
webhook GitHuba albo strumień aktywności uruchamia resztę, a po *push* karta
śledzi workflow do końca ich przebiegów. Z poziomu karty można ponownie
uruchomić nieudane workflow.
