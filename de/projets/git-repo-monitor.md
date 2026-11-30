---
title: Git Repo Monitor
layout: default
parent: Infrastruktur
pole: infrastructure
nav_order: 3
permalink: /projets/git-repo-monitor/
lang: de
---

{% include retour.html %}

# Git Repo Monitor
{: .no_toc }

Der Zustand all Ihrer Git-Repositorys, auf einem Dashboard.
{: .fs-5 .fw-300 }

`ha-git-repo-monitor` · [GitHub-Repository](https://github.com/Elwinmage/ha-git-repo-monitor)

<img class="et-capture" src="{{ site.racine }}/assets/images/git-repo-monitor/carte.png" alt="Die Karte Git Repo Monitor: ein aufgeklapptes Repository mit seinen Workflows, seinem letzten Release und seinen Pull Requests" width="560">

## Warum

Wer rund zwanzig Repositorys pflegt, vergisst klassischerweise nicht die
Panne: sondern die nicht committete Änderung auf einem Rechner, den nie
gepushten Branch oder den fehlgeschlagenen Workflow, den man übersehen hat.

## Die zwei Teile

- Ein Python-**Daemon** auf dem Rechner, auf dem die Arbeitskopien liegen. Er
  veröffentlicht alles per MQTT, mit der automatischen Erkennung von Home
  Assistant.
- Eine Lovelace-**Karte**, über den Marketplace installiert.

## Was es zeigt

| Herkunft | Daten |
|:---|:---|
| Lokales Repository | Branch, Commits zum Pushen oder Holen, nicht committete Änderungen, letzter Tag, Version, Testabdeckung |
| GitHub | Letzter Lauf jedes Workflows, letztes Release und Commits seither, offene Pull Requests, Issues, Sterne |
| Home Assistant | Aktive Installationen, für Repositorys, die eine Integration enthalten |

## Aktualisiert, wenn sich etwas ändert

Keine Abfrage in Dauerschleife: Eine Änderung in `.git` wird binnen zwei
Sekunden bemerkt, ein GitHub-Webhook oder der Aktivitäts-Feed stößt den Rest
an, und nach einem *Push* verfolgt die Karte die Workflows bis zum Ende ihrer
Läufe. Aus der Karte heraus lassen sich fehlgeschlagene Workflows neu starten.
