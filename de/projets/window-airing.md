---
title: Window Airing
layout: default
parent: Haus
pole: maison
nav_order: 2
permalink: /projets/window-airing/
lang: de
---

{% include retour.html %}

# Window Airing
{: .no_toc }

Überwacht das Lüften Raum für Raum und warnt, wenn es schiefgeht.
{: .fs-5 .fw-300 }

`ha-window-airing` · Domain `window_airing` · [GitHub-Repository](https://github.com/Elwinmage/ha-window-airing)

## Was es tut

Ein Konfigurationseintrag je Raum. Die Integration entdeckt dort selbstständig
die Fensterkontakte, die Temperaturfühler und die Klimaanlage des Bereichs und
verfolgt dann das laufende Lüften: Differenz zwischen innen und außen,
Temperaturtrend, Gedächtnis für den Zustand eines Fensters über einen Neustart
hinweg, Abschalten und Wiedereinschalten der Klimaanlage, solange ein Fenster
offen ist.

Sie stellt Entitäten bereit — die Differenz, den Innenmittelwert und drei
Binärsensoren: *Lüften sinnvoll*, *offen bei Regen*, *Temperatur steigt* — und
löst Ereignisse `window_airing_alert` vom Typ *airing*, *rain* oder *season*
aus. Dort hört sie auf.

## Die Benachrichtigung liegt daneben

Der mit der Komponente gelieferte Blueprint entscheidet den Rest: welches
`notify`-Ziel, und zu welchen Uhrzeiten man besser schweigt. Die eigene
Benachrichtigungsregel zu ändern erfordert keinen Eingriff in die Integration.

## Sommer, Winter

| | Sommer | Winter |
|:---|:---|:---|
| Schließalarm | Temperaturdifferenz und Trend | Nur die Öffnungsdauer, je Fenster |
| Erinnerungen | Keine | Alle 10 min, höchstens 3 |
| Abgeschaltete Klimageräte | Alle, die laufen | Die, die kühlen können |
| Ruhezeiten | Eingehalten | Ignoriert |

Der Wintermodus kommt aus einem optionalen Eintrag „Das Haus“, der allen
Räumen gemeinsam ist. Der Wechsel von einer Jahreszeit zur anderen kann
automatisch erfolgen: zum Winter, wenn die Heizung am Tag lange genug gelaufen
ist, zum Sommer nach mehreren Tagen ohne Heizen.

## Ohne Außenfühler

Eine Wohnung ohne Außentemperaturfühler verwendet eine `weather`-Entität
— zum Beispiel Met.no — als Außenquelle.

## Welches Fenster?

Ein Alarm betrifft einen Raum, aber schließen muss man ein Fenster. Neben dem
Ereignis, das nach dem Auslösen verschwindet, behält die Integration die Liste
der betroffenen Fenster als **Zustand**: im Sommer alle offenen, im Winter nur
jene, die ihre Dauer überschritten haben. Eine Karte kann also das richtige
Fenster zeigen, auch nach einem Neuladen der Seite.

## In der Hausansicht

[House View]({{ '/projets/house-view/' | relative_url }}) liest diese Liste:
Das zu schließende Fenster blinkt rot, unter einem Piktogramm eines offenen
Fensters — einer Regenwolke bei einem Fenster, das im Regen offen steht. Ein
Klick auf das Piktogramm öffnet den Sensor des Raums, mit seinen Gründen und
seinen Temperaturen.

<img class="et-capture" src="{{ site.racine }}/assets/images/house-view/anim-aeration.webp" alt="In der 3D-Ansicht des Hauses blinkt ein offen gebliebenes Fenster rot unter einem Piktogramm" width="440">

Diese Warnungen werden nicht zu den Alarmen des Hauses gezählt: Ein zu
schließendes Fenster ist weder ein Leck noch Rauch.
