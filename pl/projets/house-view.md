---
title: House View
layout: default
parent: Dom
pole: maison
nav_order: 1
permalink: /projets/house-view/
lang: pl
---

{% include retour.html %}

# House View
{: .no_toc }

Żywy widok 3D domu i jego działki, na pulpicie Home Assistant.
{: .fs-5 .fw-300 }

`ha-house-view-component` · [repozytorium GitHub](https://github.com/Elwinmage/ha-house-view-component) · dostępny w Marketplace

<img class="et-vitrine" src="{{ site.racine }}/assets/images/house-view/vitrine.jpg" alt="Dom i jego działka w widoku 3D: taras, basen, staw, ogrodzenia i trwające podlewanie">

<details open markdown="block">
  <summary>Na tej stronie</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

## Pomysł

Istniejące interaktywne plany opierają się na obrazach i maskach: przy każdej
zmianie trzeba od nowa robić wycinanie. Tutaj scena jest odtwarzana z planu i
danych publicznych, a następnie rysowana w 3D przez kartę. Przesunięcie światła
czy dodanie pomieszczenia to zmiana konfiguracji, a nie retusz obrazu.

## Co widać

- **Budynek**, na kilku poziomach, z pomieszczeniami powiązanymi z obszarami
  Home Assistant: kliknięcie pomieszczenia otwiera jego widok.
- **Działkę**, pobieraną automatycznie z publicznych danych wysokościowych i
  katastralnych, z ogrodzeniami rysowanymi bok po boku (siatka, palisada, mur,
  daszek muru) i budynkami gospodarczymi ustawionymi na właściwej wysokości.
- **Światła**, na swoim miejscu w pomieszczeniu, w swoim prawdziwym kolorze.
- **Pogodę i porę roku**: deszcz pochylony przez wiatr, śnieg, natężenie
  światła, drzewa, które kwitną, okrywają się liśćmi, a potem je tracą.
- **Encje**, ustawione tam, gdzie się chce — znaczek lub ikona, etykieta na
  ziemi lub na ścianie.
- **Alarmy**, wykrywane samodzielnie — dym, gaz, wyciek wody, włamanie:
  pomieszczenie, którego to dotyczy, pokazuje czerwony dzwonek.
- **Okna do zamknięcia**, z
  [Window Airing]({{ '/projets/window-airing/' | relative_url }}): to, które
  zbyt długo pozostało otwarte, miga na czerwono, pod piktogramem.
- **Akwarium**, to z [ReefTank]({{ '/poles/aquarium/' | relative_url }}),
  pokazywane na żywo na prostokącie wielkości zbiornika.

{% include galerie.html dossier="house-view" images="vue-generale.jpg|Widok ogólny, czujniki ustawione na budynku;coupe.jpg|Parter w przekroju: każde pomieszczenie to obszar;hiver.jpg|Wymuszony podgląd: zima, śnieg;soiree.jpg|Wieczorem: rolety opuszczone, światła w swoim kolorze;alarmes.jpg|Wywołany alarm, zaznaczony na domu" %}

## Co się rusza

Rolety, drzwi, okna, bramy garażowe, odkurzacz przejeżdżający przez
pomieszczenia, robot basenowy, nawadnianie kropelkowe i zraszacze obrotowe,
staw z rybami i kaskadą.

{% include galerie.html dossier="house-view" images="anim-saisons.webp|Drzewo w kolejnych porach roku;anim-fenetres.webp|Otwierające się okna;anim-volets.webp|Rolety;anim-aeration.webp|Okno do zamknięcia, zgłoszone przez Window Airing;anim-arrosage.webp|Zraszacze: podlewany sektor i animowany strumień;aspirateur.jpg|Odkurzacz: bieżące pomieszczenie i postęp;etang.jpg|Staw, jego wyspa i karpie" %}

## Źródła planu

Cztery możliwe wejścia, żadne nie jest obowiązkowe:

| Źródło | Zastosowanie |
|:---|:---|
| Sweet Home 3D | Istniejący plan, zaimportowany bez zmian |
| Wbudowany edytor | Rysowanie prostokątnych pomieszczeń bezpośrednio w karcie |
| IFC | Eksport z programu do modelowania budynków |
| SVG | Plan wektorowy albo pomieszczenia zmapowane przez robota odkurzającego |

<img class="et-capture" src="{{ site.racine }}/assets/images/house-view/plan-simple.jpg" alt="Edytor prostego planu: prostokątne pomieszczenia narysowane w karcie" width="640">

## Wydajność

Scenę można dostroić: lżejsza jakość podczas ruchów kamery, cienie na
żądanie, scena trzymana w zapasie przy zmianie pulpitu. Wystarczy, by działała
płynnie na małym sprzęcie, takim jak Raspberry Pi.

## Demonstracja

Z integracją dostarczany jest widok demonstracyjny, z fikcyjnym domem i
działką. Po instalacji jest domyślnie ukryty.

[Film prezentacyjny](https://youtu.be/MyXz5AVbtJI){: .btn }

## Katalog

Drzewa — do czterech wyglądów na gatunek, po jednym na porę roku —,
ogrodzenia, obiekty i ryby stawowe pochodzą z katalogu
[`house-catalog`]({{ '/projets/catalogues/' | relative_url }}).
