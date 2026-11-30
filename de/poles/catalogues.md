---
title: Gemeinsame Kataloge
layout: default
nav_order: 60
has_children: true
permalink: /poles/catalogues/
lang: de
---

{% include retour.html %}

# Gemeinsame Kataloge
{: .no_toc }

Die Daten, die sich mehrere Projekte teilen, getrennt vom Code gehalten.
{: .fs-5 .fw-300 }

Ein Katalog ist ein Git-Repository mit Einträgen: ein Ordner je Element, mit
seinen Bildern. Die Integrationen laden ihn herunter und legen ihn im Cache
ab; die Karten holen ihn nie selbst. Nützliche Folge: Ein Gerät, eine Art oder
ein Regnermodell hinzuzufügen erfordert keine neue Version einer Karte oder
einer Integration.

{% include galerie.html dossier="catalogues" taille="petite" images="reeftech/ecumeur.webp|Abschäumer;reeftech/eclairage.webp|Beleuchtung;reeftech/supplement-aragonite.webp|Zusatz;reeftank/poisson-clown.webp|Clownfisch;reeftank/etoile-de-sable.webp|Sandseestern;reeftank/anubias.webp|Anubias;house/cerisier-du-japon.webp|Japanische Kirsche;house/koi.webp|Koi-Karpfen" %}

Jede Integration liest außerdem einen lokalen Ordner, der allen gemeinsam ist:
Was ein Nutzer bei sich hinzufügt, muss nicht über das öffentliche Repository
laufen.

## Die Kataloge

{% include liste-projets.html pole="catalogues" %}
