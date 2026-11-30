---
title: Maintenance Hub
layout: default
parent: Wartung
pole: entretien
nav_order: 1
permalink: /projets/maintenance-hub/
lang: de
---

{% include retour.html %}

# Maintenance Hub
{: .no_toc }

Die Wartungsaufgaben im Haus, nach Ort und nach Gerät.
{: .fs-5 .fw-300 }

`ha-maintenance-hub` · Domain `maintenance_hub` · [GitHub-Repository](https://github.com/Elwinmage/ha-maintenance-hub)

<img class="et-capture" src="{{ site.racine }}/assets/images/captures/maintenance-hub.png" alt="Die Karte Maintenance Hub: die Aufgaben nach Gerät gruppiert, mit ihrer Fälligkeit" width="560">

Echte Karte, Demonstrationsdaten.
{: .et-note-capture }

## Das Prinzip

Drei Ebenen: ein **Ort**, den man selbst benennt (Haupthaus, Zweitwohnsitz,
Pool), ein **Gerät** — ein Home Assistant bekanntes Gerät oder eine einfache,
von Hand erfasste Zeile — und seine **Aufgaben**, jede mit ihrem Intervall.

Eine Aufgabe ist gleitend — „alle zwei Wochen seit dem letzten Mal“ — oder
saisonal — „jedes Jahr am 15. Oktober“: Das Einwintern oder die Wartung des
Heizkessels macht man nicht alle 90 Tage. Aufgaben, die einer gesetzlichen
Pflicht unterliegen, sind als solche gekennzeichnet.

## In Home Assistant

- **Ein Sensor je Aufgabe**, dessen Zustand die Fälligkeit ist: Ein einfacher
  Zeitauslöser genügt, um darauf zu automatisieren.
- **Eine Aufgabenliste je Ort**, mit dem, was bald ansteht; das Abhaken einer
  Zeile verbucht die Wartung.
- **Eine Karte**, von der Integration ausgeliefert, die den Zustand jeder
  Aufgabe anzeigt und es erlaubt, sie zu bestätigen, ihr Intervall zu ändern
  oder ihre Erinnerungen abzuschalten. Sie zeigt auch die Aufgaben des
  Aquariums: eine einzige Ansicht für alles, was zu tun ist.

Drei Dienste — `reset`, `set_frequency`, `set_notify` — decken den Rest ab:
etwa eine Wartung über ein NFC-Etikett zu bestätigen, das auf der Pumpe klebt.

## Katalog

Rund vierzig Gerätetypen und mehr als hundert gebrauchsfertige Aufgaben —
Poolpumpe, Salzelektrolyse, Wärmepumpe, Heizkessel, Klimagerät, Rauchmelder,
Bewässerung — stammen aus dem Katalog
[`reeftech-catalog`]({{ '/projets/catalogues/' | relative_url }}), den die
Integration herunterlädt und aktuell hält.

{% include galerie.html dossier="catalogues" taille="petite" images="reeftech/pompe-de-brassage.webp|Pumpe;reeftech/chauffage.webp|Heizer;reeftech/sterilisateur-uv.webp|UV-Klärer;reeftech/ecumeur.webp|Abschäumer" %}

## Gemeinsamer Code

Die Darstellung wird über das Modul `ha-maintenance-ui` mit der Karte des
Aquariums geteilt: Eine Anzeigekorrektur kommt beiden zugute.
