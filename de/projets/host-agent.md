---
title: Host Agent
layout: default
parent: Infrastruktur
pole: infrastructure
nav_order: 1
permalink: /projets/host-agent/
lang: de
---

{% include retour.html %}

# Host Agent
{: .no_toc }

Der Zustand von Linux-Servern und ihren Backups, in Home Assistant.
{: .fs-5 .fw-300 }

`ha-host-agent` · Domain `host_agent` · [GitHub-Repository](https://github.com/Elwinmage/ha-host-agent)

<img class="et-capture" src="{{ site.racine }}/assets/images/captures/host-agent.png" alt="Die Karte Host Agent: Festplatten, Dateisysteme, Backups und Zustand eines Servers" width="560">

Echte Karte, Demonstrationsdaten.
{: .et-note-capture }

## Die vier Teile

- Ein Python-**Agent** auf jedem Rechner, der per MQTT veröffentlicht, was er
  sieht.
- Eine **Integration**, die einen Rechner anhand seiner Adresse und eines
  SSH-Zugangs hinzufügt, dort den Agenten installiert, ihn konfiguriert und
  aktualisiert — mit automatischem Zurücksetzen, wenn sich die neue Version
  nicht meldet.
- Eine eigene **Karte**, von der Integration ausgeliefert.
- Ein Alarm-**Blueprint** für jedes von einem Agenten gemeldete Problem.

## Was gemeldet wird

| Bereich | Was überwacht wird |
|:---|:---|
| Festplatten | SMART-Zustand, Temperaturen, geplante Selbsttests |
| Dateisysteme | Erwartete Einhängepunkte, Platz, Inodes, Wechsel in den Nur-Lese-Modus |
| Backups | dirvish-Tresore, Alter des letzten erfolgreichen, Konsistenz |
| Aufgaben | Aktualität einer Datei oder eines von einem Skript gesendeten Berichts (rsync, cron…) |
| System | Temperatur, Speicher, Uhr, Stromversorgung eines Raspberry Pi |
| Speicher | RAID und ZFS: Kapazität, Alter des letzten *scrub* |
| Dienste | systemd-Units, die laufen müssen, ausstehende Updates |
| Kernel | Fehler im Journal, mit Ausschlussregeln, die aus der Karte erstellt werden |
| Grafikkarten | Temperatur und Videospeicher, NVIDIA und AMD |

Ein Backup, das stillschweigend fehlschlägt, ist die Art von Panne, die man zu
spät entdeckt: Vor allem dafür gibt es das Projekt.

## Was Home Assistant auf dem Rechner tun kann

Bewusst wenig. Die SSH-Zugangsdaten dienen nur der Installation und werden
nicht gespeichert. Danach verfügt Home Assistant nur über ein eingeschränktes
Konto, das einen einzigen Befehl ausführen darf, der jedes Argument prüft: Es
kann den Agenten installieren, neu starten oder entfernen, hat aber weder eine
Shell noch Schreibzugriff auf die Backups.
