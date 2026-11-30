---
title: De catalogi
layout: default
parent: Gedeelde catalogi
pole: catalogues
nav_order: 1
permalink: /projets/catalogues/
lang: nl
---

{% include retour.html %}

# De catalogi
{: .no_toc }

Drie repository's met gegevens, en de editor waarmee je eraan kunt bijdragen.
{: .fs-5 .fw-300 }

<details open markdown="block">
  <summary>Op deze pagina</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

## `reeftech-catalog`

Gebruikt door meerdere integraties, van het aquarium én van het huis:

- **equipment** — de niet-verbonden toestellen: afbeelding, gebruikelijke
  onderhoudstaken, koppeling met een geschakeld stopcontact.
- **supplement** — de doseersupplementen, zodat er niet bij elk nieuw product
  een kaartversie moet worden uitgebracht.
- **parameter** — de waterwaarden, chemisch en fysisch, met hun eenheid, hun
  categorie en hun referentieband.

{% include galerie.html dossier="catalogues/reeftech" taille="petite" images="pompe-de-brassage.webp|Stromingspomp;eclairage.webp|Verlichting;ecumeur.webp|Eiwitafschuimer;sterilisateur-uv.webp|Uv-sterilisator;chauffage.webp|Verwarming;supplement-ca.webp|Calcium;supplement-essential.webp|Sporenelementen;supplement-aragonite.webp|Aragoniet" %}

## `reeftank-catalog`

De soortenfiches — vissen, ongewervelden, planten — die de aquariumweergave
gebruikt: naam, behoeften, afbeeldingen, en een zwemanimatie die uit een
eenvoudige foto is opgebouwd.

{% include galerie.html dossier="catalogues/reeftank" taille="petite" images="chirurgien-poudre-bleu.webp|Blauwe doktersvis;poisson-clown.webp|Clownvis;combattant.webp|Kempvis;apistogramma.webp|Apistogramma;etoile-de-sable.webp|Zandzeester;crevette.webp|Garnaal;anubias.webp|Anubias;bucephalandra.webp|Bucephalandra;anim-poisson-clown.webp|Zwemanimatie" %}

## `house-catalog`

Wat de huisweergave tekent: de bomen, de objecten, de vijvervissen, de
verhardingen van paden en terrassen, de soorten omheiningen, de
sproeiermodellen.

De fiches bevatten **alleen gegevens**: geen 3D-model, geen textuur. Een boom
is een paar getallen en een paar kleuren per seizoen; een object een lijst van
blokken, cilinders en bollen. De kaart tekent ze zelf, in haar eigen stijl, en
een hele sectie weegt een paar kilobytes.

{% include galerie.html dossier="catalogues/house" taille="petite" images="pommier.webp|Appelboom, vier seizoenen;cerisier-du-japon.webp|Japanse kers;chene.webp|Eik;koi.webp|Koikarpers;chaise.webp|Stoel" %}

## De editor

`catalog-editor` · domein `catalog_editor` · [GitHub-repository](https://github.com/Elwinmage/catalog-editor)

Een Home Assistant-kaart om een fiche toe te voegen of te verbeteren: je kiest
de catalogus, en ze stelt de passende velden voor, afbeelding inbegrepen.

{% include galerie.html dossier="catalogues" taille="large" images="editeur-accueil.png|Een catalogus kiezen, een fiche zoeken, er een aanmaken;editeur-photo.png|Een profielfoto op een effen achtergrond volstaat voor de animatie;editeur-apercus.png|De animatie, uitgeprobeerd op meerdere achtergronden;editeur-pr.png|Voorstellen aan de catalogus, en je pull requests volgen" %}

Een opgeslagen fiche wordt weggeschreven in een lokale laag, gemeenschappelijk
voor alle integraties die de catalogus lezen: ze is meteen bruikbaar, zonder
op een publicatie te wachten. Ze voorstellen aan de openbare catalogus — een
*pull request*, na een aanmelding bij GitHub — komt erbovenop.

## De projecten

{% include liste-projets.html pole="catalogues" %}
