---
title: Pool Cover
layout: default
parent: Water buiten
pole: eau
nav_order: 1
permalink: /projets/pool-cover/
lang: nl
---

{% include retour.html %}

# Pool Cover
{: .no_toc }

Weten of de zwembadafdekking is uitgerold, met de camera, zonder één enkele
sensor te plaatsen.
{: .fs-5 .fw-300 }

`ha-pool-cover-component` · domein `pool_cover` · [GitHub-repository](https://github.com/Elwinmage/ha-pool-cover-component)

## Wat het doet

Eén `binary_sensor`: de afdekking ligt op het water, of ze is opgeborgen. De
integratie neemt een beeld van de camera die het zwembad al in de gaten houdt
en beslist op basis van de kleur van het wateroppervlak, niets anders.

## Hoe de beslissing wordt genomen

Elke pixel van de zwembadzone wordt vergeleken met twee referentiekleuren die
bij de kalibratie zijn geleerd — het blote water en de afdekking. De
vergelijking gebeurt op de tint, los van de helderheid: dezelfde referenties
dienen overdag en 's nachts, onder de spot van de camera.

Een pixel die op geen van beide lijkt — een blad, schuim, een weerspiegeling
van de lucht — stemt niet mee. Zijn het er te veel, dan antwoordt de
integratie *onbekend* in plaats van te gokken.

De oproller is geen houvast: hij staat op wielen en kan uit beeld raken.
Alleen het water stemt.

## Kalibreren met een klik

De zwembadzone wordt afgebakend in een aparte kaart, daarna volstaat één klik
op de afdekking. De klik draagt zijn eigen antwoord: valt hij binnen de
zwembadzone, dan ligt de afdekking op het water; anders is ze opgeborgen, en
worden beide referenties in één keer geleerd.

Niets is eigen aan één zeilkleur. Een wit lamellenluik onderscheidt zich
minstens even goed van het water als een blauw noppenzeil.

## Tempo

Standaard één controle om de vijf minuten overdag en om het half uur
's nachts: een zeil beweegt 's nachts bijna nooit. Heeft de camera een spot,
dan wordt die aangezet voor de opname en daarna uitgezet — ook wanneer de
opname mislukt.
