---
title: Gedeelde catalogi
layout: default
nav_order: 60
has_children: true
permalink: /poles/catalogues/
lang: nl
---

{% include retour.html %}

# Gedeelde catalogi
{: .no_toc }

De gegevens die meerdere projecten delen, apart gehouden van de code.
{: .fs-5 .fw-300 }

Een catalogus is een git-repository met fiches: één map per element, met zijn
afbeeldingen. De integraties downloaden hem en bewaren hem in de cache; de
kaarten gaan hem nooit zelf halen. Nuttig gevolg: een toestel, een soort of
een sproeiermodel toevoegen vraagt geen nieuwe versie van een kaart of van een
integratie.

{% include galerie.html dossier="catalogues" taille="petite" images="reeftech/ecumeur.webp|Eiwitafschuimer;reeftech/eclairage.webp|Verlichting;reeftech/supplement-aragonite.webp|Supplement;reeftank/poisson-clown.webp|Clownvis;reeftank/etoile-de-sable.webp|Zandzeester;reeftank/anubias.webp|Anubias;house/cerisier-du-japon.webp|Japanse kers;house/koi.webp|Koikarpers" %}

Elke integratie leest ook een lokale map, gemeenschappelijk voor alle: wat een
gebruiker thuis toevoegt, hoeft niet via de openbare repository te gaan.

## De catalogi

{% include liste-projets.html pole="catalogues" %}
