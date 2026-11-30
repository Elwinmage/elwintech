---
title: House View
layout: default
parent: Huis
pole: maison
nav_order: 1
permalink: /projets/house-view/
lang: nl
---

{% include retour.html %}

# House View
{: .no_toc }

Een levende 3D-weergave van het huis en zijn terrein, in een dashboard van
Home Assistant.
{: .fs-5 .fw-300 }

`ha-house-view-component` · [GitHub-repository](https://github.com/Elwinmage/ha-house-view-component) · beschikbaar in de Marketplace

<img class="et-vitrine" src="{{ site.racine }}/assets/images/house-view/vitrine.jpg" alt="Een huis en zijn terrein als 3D-weergave: terras, zwembad, vijver, omheiningen en besproeiing aan de gang">

<details open markdown="block">
  <summary>Op deze pagina</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

## Het idee

Bestaande interactieve plattegronden steunen op afbeeldingen en maskers: bij
elke wijziging moet het uitsnijden opnieuw. Hier wordt de scène opnieuw
opgebouwd uit een plattegrond en openbare gegevens, en daarna in 3D getekend
door de kaart. Een lamp verplaatsen of een kamer toevoegen is een wijziging
van de configuratie, geen beeldbewerking.

## Wat je ziet

- **Het gebouw**, op meerdere niveaus, met zijn kamers gekoppeld aan de
  ruimtes van Home Assistant: een klik op een kamer opent haar weergave.
- **Het terrein**, automatisch opgehaald uit openbare hoogte- en
  kadastergegevens, met omheiningen die zijde per zijde getekend zijn (gaas,
  schutting, muur, muurafdekking) en bijgebouwen die op de juiste hoogte
  gezet zijn.
- **De lampen**, op hun plaats in de kamer, met hun echte kleur.
- **Het weer en het seizoen**: regen die schuin valt door de wind, sneeuw,
  lichtsterkte, bomen die bloeien, in blad komen en dan hun bladeren verliezen.
- **De entiteiten**, geplaatst waar je wilt — bolletje of pictogram, label op
  de grond of op de muur.
- **De alarmen**, vanzelf gedetecteerd — rook, gas, waterlek, inbraak: de
  betrokken kamer toont een rode bel.
- **De ramen die dicht moeten**, met
  [Window Airing]({{ '/projets/window-airing/' | relative_url }}): het raam
  dat te lang open is gebleven knippert rood, onder een pictogram.
- **Een aquarium**, dat van [ReefTank]({{ '/poles/aquarium/' | relative_url }}),
  live getoond op een rechthoek ter grootte van de bak.

{% include galerie.html dossier="house-view" images="vue-generale.jpg|Het algemene overzicht, met sensoren op het gebouw geplaatst;coupe.jpg|De benedenverdieping in doorsnede: elke kamer is een ruimte;hiver.jpg|Geforceerde voorvertoning: winter, sneeuw;soiree.jpg|'s Avonds: rolluiken omlaag, lampen in hun kleur;alarmes.jpg|Een afgegaan alarm, aangeduid op het huis" %}

## Wat er beweegt

Rolluiken, deuren, ramen, garagepoorten, een stofzuiger die door de kamers
rijdt, een zwembadrobot, druppelirrigatie en draaiende sproeiers, een vijver
met zijn vissen en zijn waterval.

{% include galerie.html dossier="house-view" images="anim-saisons.webp|Een boom door de seizoenen heen;anim-fenetres.webp|Ramen die opengaan;anim-volets.webp|Rolluiken;anim-aeration.webp|Een raam dat dicht moet, gemeld door Window Airing;anim-arrosage.webp|Sproeiers: besproeide sector en geanimeerde straal;aspirateur.jpg|De stofzuiger: huidige kamer en voortgang;etang.jpg|Een vijver, zijn eiland en zijn karpers" %}

## Bronnen voor de plattegrond

Vier mogelijke ingangen, geen enkele is verplicht:

| Bron | Gebruik |
|:---|:---|
| Sweet Home 3D | Een bestaande plattegrond, ongewijzigd geïmporteerd |
| Ingebouwde editor | Rechthoekige kamers rechtstreeks in de kaart tekenen |
| IFC | Export uit een programma voor gebouwmodellering |
| SVG | Een vectorplattegrond, of de kamers die een robotstofzuiger in kaart bracht |

<img class="et-capture" src="{{ site.racine }}/assets/images/house-view/plan-simple.jpg" alt="De eenvoudige plattegrondeditor: rechthoekige kamers getekend in de kaart" width="640">

## Prestaties

De scène is instelbaar: lichtere kwaliteit tijdens camerabewegingen, schaduwen
op aanvraag, scène in reserve gehouden wanneer je van dashboard wisselt.
Genoeg om vloeiend te blijven op kleine hardware zoals een Raspberry Pi.

## Demonstratie

Bij de integratie zit een demonstratieweergave, met een fictief huis en
terrein. Ze is bij de installatie standaard verborgen.

[Presentatievideo](https://youtu.be/MyXz5AVbtJI){: .btn }

## Catalogus

De bomen — tot vier weergaven per soort, één per seizoen —, de omheiningen, de
objecten en de vijvervissen komen uit de catalogus
[`house-catalog`]({{ '/projets/catalogues/' | relative_url }}).
