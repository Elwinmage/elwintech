---
title: House View
layout: default
parent: Haus
pole: maison
nav_order: 1
permalink: /projets/house-view/
lang: de
---

{% include retour.html %}

# House View
{: .no_toc }

Eine lebendige 3D-Ansicht des Hauses und seines Grundstücks, in einem
Home-Assistant-Dashboard.
{: .fs-5 .fw-300 }

`ha-house-view-component` · [GitHub-Repository](https://github.com/Elwinmage/ha-house-view-component) · im Marketplace verfügbar

<img class="et-vitrine" src="{{ site.racine }}/assets/images/house-view/vitrine.jpg" alt="Ein Haus und sein Grundstück als 3D-Ansicht: Terrasse, Pool, Teich, Zäune und laufende Bewässerung">

<details open markdown="block">
  <summary>Auf dieser Seite</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

## Die Idee

Bestehende interaktive Grundrisse beruhen auf Bildern und Masken: Bei jeder
Änderung muss der Zuschnitt neu gemacht werden. Hier wird die Szene aus einem
Plan und öffentlichen Daten neu aufgebaut und dann von der Karte in 3D
gezeichnet. Eine Lampe zu verschieben oder einen Raum hinzuzufügen ist eine
Konfigurationsänderung, keine Bildbearbeitung.

## Was man sieht

- **Das Gebäude**, auf mehreren Ebenen, mit seinen Räumen, die mit den
  Bereichen von Home Assistant verknüpft sind: Ein Klick auf einen Raum öffnet
  dessen Ansicht.
- **Das Grundstück**, automatisch aus öffentlichen Höhen- und Katasterdaten
  abgerufen, mit Seite für Seite gezeichneten Zäunen (Maschendraht, Palisade,
  Mauer, Mauerabdeckung) und in der Höhe angepassten Nebengebäuden.
- **Die Lampen**, an ihrem Platz im Raum, mit ihrer echten Farbe.
- **Das Wetter und die Jahreszeit**: vom Wind geneigter Regen, Schnee,
  Lichtstärke, Bäume, die blühen, sich belauben und dann ihre Blätter
  verlieren.
- **Die Entitäten**, platziert, wo man möchte — Plakette oder Symbol,
  Beschriftung am Boden oder an der Wand.
- **Die Alarme**, von selbst erkannt — Rauch, Gas, Wasserleck, Einbruch: Der
  betroffene Raum zeigt eine rote Glocke.
- **Die Fenster, die zu schließen sind**, mit
  [Window Airing]({{ '/projets/window-airing/' | relative_url }}): Dasjenige,
  das zu lange offen geblieben ist, blinkt rot, unter einem Piktogramm.
- **Ein Aquarium**, das von [ReefTank]({{ '/poles/aquarium/' | relative_url }}),
  live auf einem Rechteck in der Größe des Beckens gezeigt.

{% include galerie.html dossier="house-view" images="vue-generale.jpg|Die Gesamtansicht, Sensoren auf dem Gebäude platziert;coupe.jpg|Das Erdgeschoss im Schnitt: Jeder Raum ist ein Bereich;hiver.jpg|Erzwungene Vorschau: Winter, Schnee;soiree.jpg|Am Abend: Rollläden unten, Lampen in ihrer Farbe;alarmes.jpg|Ein ausgelöster Alarm, am Haus angezeigt" %}

## Was sich bewegt

Rollläden, Türen, Fenster, Garagentore, ein Staubsauger, der durch die Räume
fährt, ein Poolroboter, Tropfbewässerung und Kreisregner, ein Teich mit seinen
Fischen und seinem Wasserfall.

{% include galerie.html dossier="house-view" images="anim-saisons.webp|Ein Baum im Lauf der Jahreszeiten;anim-fenetres.webp|Fenster, die sich öffnen;anim-volets.webp|Rollläden;anim-aeration.webp|Ein zu schließendes Fenster, von Window Airing gemeldet;anim-arrosage.webp|Regner: bewässerter Sektor und animierter Strahl;aspirateur.jpg|Der Staubsauger: aktueller Raum und Fortschritt;etang.jpg|Ein Teich, seine Insel und seine Karpfen" %}

## Planquellen

Vier mögliche Eingänge, keiner ist Pflicht:

| Quelle | Verwendung |
|:---|:---|
| Sweet Home 3D | Ein vorhandener Plan, unverändert importiert |
| Integrierter Editor | Rechteckige Räume direkt in der Karte zeichnen |
| IFC | Export aus einem Programm zur Gebäudemodellierung |
| SVG | Ein Vektorplan oder die von einem Saugroboter erfassten Räume |

<img class="et-capture" src="{{ site.racine }}/assets/images/house-view/plan-simple.jpg" alt="Der einfache Planeditor: rechteckige Räume, in der Karte gezeichnet" width="640">

## Leistung

Die Szene ist einstellbar: reduzierte Qualität während der Kamerabewegungen,
Schatten bei Bedarf, Szene in Reserve gehalten, wenn man das Dashboard
wechselt. Genug, um auf kleiner Hardware wie einem Raspberry Pi flüssig zu
bleiben.

## Demonstration

Eine Demonstrationsansicht mit einem fiktiven Haus und Grundstück wird mit der
Integration geliefert. Bei der Installation ist sie standardmäßig ausgeblendet.

[Vorstellungsvideo](https://youtu.be/MyXz5AVbtJI){: .btn }

## Katalog

Die Bäume — bis zu vier Darstellungen je Art, eine je Jahreszeit —, die Zäune,
die Objekte und die Teichfische stammen aus dem Katalog
[`house-catalog`]({{ '/projets/catalogues/' | relative_url }}).
