---
title: Git Repo Monitor
layout: default
parent: Infrastructuur
pole: infrastructure
nav_order: 3
permalink: /projets/git-repo-monitor/
lang: nl
---

{% include retour.html %}

# Git Repo Monitor
{: .no_toc }

De toestand van al je git-repository's, op één dashboard.
{: .fs-5 .fw-300 }

`ha-git-repo-monitor` · [GitHub-repository](https://github.com/Elwinmage/ha-git-repo-monitor)

<img class="et-capture" src="{{ site.racine }}/assets/images/git-repo-monitor/carte.png" alt="De kaart Git Repo Monitor: een uitgeklapte repository met haar workflows, haar laatste release en haar pull requests" width="560">

## Waarom

Wie een twintigtal repository's onderhoudt, vergeet klassiek niet de storing:
wel de wijziging die niet gecommit bleef op een machine, de branch die nooit
gepusht werd, of de mislukte workflow die je niet zag voorbijkomen.

## De twee onderdelen

- Een Python-**daemon** op de machine waar de werkkopieën staan. Hij
  publiceert alles via MQTT, met de automatische detectie van Home Assistant.
- Een Lovelace-**kaart**, geïnstalleerd via de Marketplace.

## Wat het toont

| Herkomst | Gegevens |
|:---|:---|
| Lokale repository | Branch, commits om te pushen of op te halen, niet-gecommitte wijzigingen, laatste tag, versie, testdekking |
| GitHub | Laatste run van elke workflow, laatste release en commits sindsdien, open pull requests, issues, sterren |
| Home Assistant | Actieve installaties, voor repository's die een integratie bevatten |

## Ververst wanneer er iets verandert

Geen bevraging in een lus: een wijziging in `.git` wordt binnen twee seconden
gezien, een GitHub-webhook of de activiteitenfeed zet de rest in gang, en na
een *push* volgt de kaart de workflows tot het einde van hun runs. Vanuit de
kaart kunnen mislukte workflows opnieuw gestart worden.
