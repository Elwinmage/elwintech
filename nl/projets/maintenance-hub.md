---
title: Maintenance Hub
layout: default
parent: Onderhoud
pole: entretien
nav_order: 1
permalink: /projets/maintenance-hub/
lang: nl
---

{% include retour.html %}

# Maintenance Hub
{: .no_toc }

De onderhoudstaken van het huis, per plaats en per toestel.
{: .fs-5 .fw-300 }

`ha-maintenance-hub` · domein `maintenance_hub` · [GitHub-repository](https://github.com/Elwinmage/ha-maintenance-hub)

<img class="et-capture" src="{{ site.racine }}/assets/images/captures/maintenance-hub.png" alt="De kaart Maintenance Hub: de taken gegroepeerd per toestel, met hun vervaldatum" width="560">

Echte kaart, demonstratiegegevens.
{: .et-note-capture }

## Het principe

Drie niveaus: een **plaats** die je zelf een naam geeft (hoofdwoning, tweede
verblijf, zwembad), een **toestel** — een apparaat dat Home Assistant kent of
een eenvoudige, met de hand ingevoerde regel —, en zijn **taken**, elk met
haar frequentie.

Een taak is glijdend — 'om de twee weken sinds de laatste keer' — of
seizoensgebonden — 'elk jaar op 15 oktober': het winterklaar maken of het
onderhoud van de ketel doe je niet om de 90 dagen. Taken die onder een
wettelijke verplichting vallen, worden als zodanig aangeduid.

## In Home Assistant

- **Eén sensor per taak**, waarvan de toestand de vervaldatum is: een
  eenvoudige tijdtrigger volstaat om erop te automatiseren.
- **Eén takenlijst per plaats**, met wat er binnenkort aankomt; een regel
  afvinken registreert het onderhoud.
- **Een kaart**, geleverd door de integratie, die de toestand van elke taak
  toont en toelaat ze te bevestigen, haar interval te wijzigen of haar
  herinneringen uit te zetten. Ze toont ook de taken van het aquarium: één
  enkele weergave voor alles wat er te doen is.

Drie services — `reset`, `set_frequency`, `set_notify` — regelen de rest: een
onderhoud bevestigen vanaf een NFC-tag die op de pomp kleeft, bijvoorbeeld.

## Catalogus

Een veertigtal toesteltypes en meer dan honderd kant-en-klare taken —
zwembadpomp, zoutelektrolyse, warmtepomp, verwarmingsketel, airco,
rookmelders, besproeiing — komen uit de catalogus
[`reeftech-catalog`]({{ '/projets/catalogues/' | relative_url }}), gedownload
en up-to-date gehouden door de integratie.

{% include galerie.html dossier="catalogues" taille="petite" images="reeftech/pompe-de-brassage.webp|Pomp;reeftech/chauffage.webp|Verwarming;reeftech/sterilisateur-uv.webp|Uv-sterilisator;reeftech/ecumeur.webp|Eiwitafschuimer" %}

## Gedeelde code

De weergave wordt gedeeld met de kaart van het aquarium via de module
`ha-maintenance-ui`: een weergavecorrectie komt beide ten goede.
