---
title: Start
layout: default
nav_order: 1
permalink: /
lang: nl
---

{% include selecteur-langue.html %}

# ElwinTech
{: .no_toc }

Een verzameling opensourceprojecten die een heel huis in Home Assistant laten
passen: het gebouw, het water, het aquarium, het onderhoud en de machines die
de rest draaiende houden. Elk project installeer je apart; ze zijn ontworpen
om samen te werken.
{: .fs-5 .fw-300 }

<img class="et-vitrine" src="{{ site.racine }}/assets/images/house-view/vitrine.jpg" alt="Een huis en zijn terrein als 3D-weergave in Home Assistant">

[De onderdelen bekijken](#les-poles){: .btn .btn-primary .mr-2 }
[Bekijken op GitHub](https://github.com/Elwinmage){: .btn }

---

## De onderdelen
{: #les-poles }

{% include cartes-poles.html %}

**ReefTech** is het oudste van deze onderdelen, en het best gedocumenteerde:
daar komen de bouwstenen vandaan die overal elders worden hergebruikt. De
uitgebreide documentatie ervan staat nog op [de ReefTech-site](https://elwinmage.github.io/reeftank/).

---

## Wat alle projecten gemeen hebben

### Lokaal eerst

Een apparaat dat lokaal praat, wordt lokaal aangestuurd. Laat de fabrikant
geen keuze, dan wordt zijn cloud gebruikt en wordt dat duidelijk gezegd; kan
zijn firmware worden vervangen, dan gebeurt dat.

### Het mechanisme aan de ene kant, het beleid aan de andere

Een integratie bevat de logica en stuurt gebeurtenissen uit. Een blueprint
beslist wie er wordt verwittigd, wanneer, en op welk uur je beter zwijgt.
Niets wordt met vaste regels in de code gemeld: ieders gewoonten hoeven niet
opnieuw gecompileerd te worden.

### De gegevens buiten de code

Apparatuur, soorten, bomen, sproeiermodellen: dat alles staat in
[gedeelde catalogi]({{ '/poles/catalogues/' | relative_url }}) die de
integraties downloaden. Een toestel toevoegen vraagt geen nieuwe versie van
een kaart.

### De kaarten gaan niet het internet op

De Lovelace-kaarten doen geen enkele uitgaande netwerkoproep: alles wat ze
tonen, krijgen ze van de integratie. Een dashboard blijft zichtbaar zonder
internettoegang.

---

## Installatie

Sinds Home Assistant 2026.11 maakt HACS deel uit van Home Assistant onder de
naam **Marketplace** (*Instellingen > Marketplace*). Op een oudere Home
Assistant werken dezelfde stappen in HACS.

De projecten die in de tabellen als *Marketplace* zijn gemarkeerd, staan in de
standaardcatalogus: je installeert ze met een eenvoudige zoekopdracht. De
andere voeg je toe als aangepaste repository, met het GitHub-adres dat op hun
pagina staat.

---

## Status van de projecten

| Markering | Wat het betekent |
|:---|:---|
| ✅ gepubliceerd | Bij mij elke dag in gebruik en met versiebeheer, ongeacht het versienummer |
| 🚧 in ontwikkeling | De code bestaat, maar is nog niet in gebruik |
| 💡 in onderzoek | De behoefte is bepaald, nog geen publiceerbare code |

Deze legende gaat over de **projecten**. Binnen elk project volgt de
compatibiliteit van de **apparaten** de andere legende, die van de
repository's: ✅ ondersteund, 🚧 bezig, 🧪 niet getest, ❌ nog niet ondersteund.

---

## Contact

Een probleem, een idee, een apparaat dat herkend moet worden: open een *issue*
in de betreffende repository. De link staat op de projectpagina.
