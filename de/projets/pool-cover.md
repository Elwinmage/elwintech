---
title: Pool Cover
layout: default
parent: Wasser im Außenbereich
pole: eau
nav_order: 1
permalink: /projets/pool-cover/
lang: de
---

{% include retour.html %}

# Pool Cover
{: .no_toc }

Wissen, ob die Poolabdeckung ausgefahren ist, per Kamera, ohne einen einzigen
Sensor anzubringen.
{: .fs-5 .fw-300 }

`ha-pool-cover-component` · Domain `pool_cover` · [GitHub-Repository](https://github.com/Elwinmage/ha-pool-cover-component)

## Was es tut

Ein `binary_sensor`: Die Abdeckung liegt auf dem Wasser, oder sie ist
verstaut. Die Integration nimmt ein Bild der Kamera, die das Becken ohnehin
überwacht, und entscheidet anhand der Farbe der Wasseroberfläche, sonst nichts.

## Wie die Entscheidung fällt

Jedes Pixel der Beckenzone wird mit zwei Referenzfarben verglichen, die bei
der Kalibrierung gelernt wurden — das blanke Wasser und die Abdeckung. Der
Vergleich erfolgt über den Farbton, unabhängig von der Helligkeit: Dieselben
Referenzen dienen bei Tag und bei Nacht, im Scheinwerfer der Kamera.

Ein Pixel, das weder dem einen noch dem anderen ähnelt — ein Blatt, Schaum,
eine Spiegelung des Himmels —, stimmt nicht mit ab. Sind es zu viele,
antwortet die Integration mit *unbekannt*, statt zu raten.

Die Aufrollvorrichtung ist kein Anhaltspunkt: Sie steht auf Rädern und kann
aus dem Bild geraten. Nur das Wasser stimmt ab.

## Kalibrieren per Klick

Die Beckenzone wird in einer eigenen Karte umrissen, dann genügt ein Klick auf
die Abdeckung. Der Klick trägt seine eigene Antwort: Fällt er in die
Beckenzone, liegt die Abdeckung auf dem Wasser; andernfalls ist sie verstaut,
und beide Referenzen werden auf einmal gelernt.

Nichts ist an eine Planenfarbe gebunden. Eine weiße Rollladenabdeckung hebt
sich vom Wasser mindestens so gut ab wie eine blaue Luftpolsterplane.

## Takt

Standardmäßig eine Prüfung alle fünf Minuten am Tag und alle halbe Stunde in
der Nacht: Eine Plane bewegt sich nachts so gut wie nie. Hat die Kamera einen
Scheinwerfer, wird er für die Aufnahme eingeschaltet und danach ausgeschaltet
— auch wenn die Aufnahme fehlschlägt.
