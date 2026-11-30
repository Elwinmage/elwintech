---
title: Host Agent
layout: default
parent: Infrastructuur
pole: infrastructure
nav_order: 1
permalink: /projets/host-agent/
lang: nl
---

{% include retour.html %}

# Host Agent
{: .no_toc }

De toestand van Linux-servers en hun back-ups, in Home Assistant.
{: .fs-5 .fw-300 }

`ha-host-agent` · domein `host_agent` · [GitHub-repository](https://github.com/Elwinmage/ha-host-agent)

<img class="et-capture" src="{{ site.racine }}/assets/images/captures/host-agent.png" alt="De kaart Host Agent: schijven, bestandssystemen, back-ups en gezondheid van een server" width="560">

Echte kaart, demonstratiegegevens.
{: .et-note-capture }

## De vier onderdelen

- Een Python-**agent** op elke machine, die via MQTT publiceert wat hij ziet.
- Een **integratie** die een machine toevoegt op basis van haar adres en een
  SSH-toegang, er de agent installeert, hem configureert en bijwerkt — met
  automatische terugkeer als de nieuwe versie zich niet meldt.
- Een aparte **kaart**, geleverd door de integratie.
- Een waarschuwings-**blueprint** voor elk probleem dat een agent meldt.

## Wat er gemeld wordt

| Domein | Wat er bewaakt wordt |
|:---|:---|
| Schijven | SMART-gezondheid, temperaturen, geplande zelftests |
| Bestandssystemen | Verwachte koppelpunten, ruimte, inodes, overschakelen naar alleen-lezen |
| Back-ups | dirvish-kluizen, leeftijd van de laatste geslaagde, samenhang |
| Taken | Versheid van een bestand of rapport dat een script doorstuurt (rsync, cron…) |
| Systeem | Temperatuur, geheugen, klok, voeding van een Raspberry Pi |
| Opslag | RAID en ZFS: capaciteit, leeftijd van de laatste *scrub* |
| Diensten | systemd-units die moeten draaien, updates in afwachting |
| Kernel | Fouten in het logboek, met uitsluitingsregels die vanuit de kaart worden gemaakt |
| Grafische kaarten | Temperatuur en videogeheugen, NVIDIA en AMD |

Een back-up die in stilte mislukt, is het soort storing dat je te laat
ontdekt: het project bestaat in de eerste plaats daarvoor.

## Wat Home Assistant op de machine kan doen

Bewust weinig. De SSH-gegevens dienen alleen voor de installatie en worden
niet bewaard. Daarna beschikt Home Assistant alleen over een beperkt account,
dat één enkel commando mag uitvoeren dat elk argument controleert: het kan de
agent installeren, herstarten of verwijderen, maar heeft geen shell en geen
schrijftoegang tot de back-ups.
