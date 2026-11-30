---
title: Startseite
layout: default
nav_order: 1
permalink: /
lang: de
---

{% include selecteur-langue.html %}

# ElwinTech
{: .no_toc }

Eine Sammlung von Open-Source-Projekten, mit denen ein ganzes Haus in Home
Assistant Platz findet: das Gebäude, das Wasser, das Aquarium, die Wartung und
die Rechner, die alles Übrige am Laufen halten. Jedes Projekt lässt sich
einzeln installieren; sie sind dafür gemacht, zusammenzuarbeiten.
{: .fs-5 .fw-300 }

<img class="et-vitrine" src="{{ site.racine }}/assets/images/house-view/vitrine.jpg" alt="Ein Haus und sein Grundstück als 3D-Ansicht in Home Assistant">

[Die Bereiche ansehen](#les-poles){: .btn .btn-primary .mr-2 }
[Auf GitHub ansehen](https://github.com/Elwinmage){: .btn }

---

## Die Bereiche
{: #les-poles }

{% include cartes-poles.html %}

**ReefTech** ist der älteste dieser Bereiche und der am besten dokumentierte:
Von ihm stammen die Bausteine, die überall sonst wiederverwendet werden. Seine
ausführliche Dokumentation liegt weiterhin auf [der ReefTech-Website](https://elwinmage.github.io/reeftank/de.html).

---

## Was alle Projekte gemeinsam haben

### Lokal zuerst

Ein Gerät, das lokal spricht, wird lokal gesteuert. Lässt der Hersteller keine
Wahl, wird seine Cloud genutzt und das klar gesagt; lässt sich seine Firmware
ersetzen, wird sie ersetzt.

### Der Mechanismus auf der einen Seite, die Regeln auf der anderen

Eine Integration enthält die Logik und löst Ereignisse aus. Ein Blueprint
entscheidet, wer benachrichtigt wird, wann, und zu welcher Uhrzeit man besser
schweigt. Nichts wird fest im Code benachrichtigt: Die Gewohnheiten jedes
Einzelnen müssen nicht neu kompiliert werden.

### Die Daten außerhalb des Codes

Geräte, Arten, Bäume, Regnermodelle: All das liegt in
[gemeinsamen Katalogen]({{ '/poles/catalogues/' | relative_url }}), die die
Integrationen herunterladen. Ein Gerät hinzuzufügen erfordert keine neue
Version einer Karte.

### Die Karten gehen nicht ins Internet

Die Lovelace-Karten machen keinen ausgehenden Netzwerkaufruf: Alles, was sie
anzeigen, liefert ihnen die Integration. Ein Dashboard bleibt auch ohne
Internetzugang anzeigbar.

---

## Installation

Seit Home Assistant 2026.11 ist HACS unter dem Namen **Marketplace** Teil von
Home Assistant (*Einstellungen > Marketplace*). Auf einem älteren Home
Assistant funktionieren dieselben Schritte in HACS.

Die in den Tabellen mit *Marketplace* gekennzeichneten Projekte stehen im
Standardkatalog: Sie lassen sich mit einer einfachen Suche installieren. Die
anderen werden als benutzerdefiniertes Repository hinzugefügt, mit der auf
ihrer Seite angegebenen GitHub-Adresse.

---

## Status der Projekte

| Kennzeichen | Was es bedeutet |
|:---|:---|
| ✅ veröffentlicht | Bei mir täglich im Einsatz und versioniert, egal welche Versionsnummer |
| 🚧 in Entwicklung | Der Code existiert, ist aber noch nicht im Einsatz |
| 💡 in Planung | Der Bedarf steht fest, noch kein veröffentlichbarer Code |

Diese Legende betrifft die **Projekte**. Innerhalb jedes Projekts folgt die
Kompatibilität der **Geräte** der anderen Legende, jener der Repositorys:
✅ unterstützt, 🚧 in Arbeit, 🧪 ungetestet, ❌ noch nicht unterstützt.

---

## Kontakt

Ein Problem, eine Idee, ein Gerät, das erkannt werden soll: Eröffnen Sie ein
*Issue* im betreffenden Repository. Der Link steht auf der Projektseite.
