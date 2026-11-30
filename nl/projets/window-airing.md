---
title: Window Airing
layout: default
parent: Huis
pole: maison
nav_order: 2
permalink: /projets/window-airing/
lang: nl
---

{% include retour.html %}

# Window Airing
{: .no_toc }

Bewaakt het luchten kamer per kamer, en waarschuwt wanneer het misloopt.
{: .fs-5 .fw-300 }

`ha-window-airing` · domein `window_airing` · [GitHub-repository](https://github.com/Elwinmage/ha-window-airing)

## Wat het doet

Eén configuratie-item per kamer. De integratie ontdekt daar zelf de
raamcontacten, de temperatuursondes en de airco van de ruimte, en volgt dan
het luchten dat bezig is: verschil tussen binnen en buiten, trend van de
temperatuur, geheugen van de toestand van een raam van de ene herstart naar de
andere, uit- en weer inschakelen van de airco zolang een raam open is.

Ze biedt entiteiten aan — het verschil, het binnengemiddelde, en drie binaire
sensoren: *luchten nuttig*, *open in de regen*, *temperatuur stijgt* — en
stuurt gebeurtenissen `window_airing_alert` uit, van het type *airing*, *rain*
of *season*. Daar houdt ze op.

## De melding staat ernaast

De blueprint die bij het component wordt geleverd beslist de rest: welk
`notify`-doel, en op welke uren je beter zwijgt. Je meldingsbeleid wijzigen
vraagt niet dat je aan de integratie komt.

## Zomer, winter

| | Zomer | Winter |
|:---|:---|:---|
| Sluitmelding | Temperatuurverschil en trend | Alleen de openingsduur, per raam |
| Herinneringen | Geen | Om de 10 min, hoogstens 3 |
| Uitgeschakelde airco's | Alle die draaien | Die kunnen koelen |
| Stille uren | Gerespecteerd | Genegeerd |

De wintermodus komt van een optioneel item 'Het huis', gemeenschappelijk voor
alle kamers. De overgang van het ene seizoen naar het andere kan automatisch
gebeuren: naar de winter wanneer de verwarming overdag lang genoeg heeft
gedraaid, naar de zomer na meerdere dagen zonder stoken.

## Zonder buitensonde

Een woning zonder buitentemperatuursonde gebruikt een `weather`-entiteit
— Met.no bijvoorbeeld — als buitenbron.

## Welk raam?

Een melding gaat over een kamer, maar het is een raam dat je moet gaan
sluiten. Naast de gebeurtenis, die verdwijnt zodra ze is uitgestuurd, houdt de
integratie de lijst van de betrokken ramen bij als **toestand**: in de zomer
alle open ramen, in de winter alleen die hun duur hebben overschreden. Een
kaart kan dus het juiste raam tonen, ook na het herladen van de pagina.

## In de huisweergave

[House View]({{ '/projets/house-view/' | relative_url }}) leest deze lijst: het
raam dat dicht moet knippert rood, onder een pictogram van een open raam — een
regenwolk voor een raam dat openstaat in de regen. Een klik op het pictogram
opent de sensor van de kamer, met zijn redenen en zijn temperaturen.

<img class="et-capture" src="{{ site.racine }}/assets/images/house-view/anim-aeration.webp" alt="In de 3D-weergave van het huis knippert een opengebleven raam rood onder een pictogram" width="440">

Deze meldingen worden niet meegeteld bij de alarmen van het huis: een raam dat
dicht moet is geen lek en geen rook.
