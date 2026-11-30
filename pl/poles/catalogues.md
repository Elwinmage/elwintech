---
title: Wspólne katalogi
layout: default
nav_order: 60
has_children: true
permalink: /poles/catalogues/
lang: pl
---

{% include retour.html %}

# Wspólne katalogi
{: .no_toc }

Dane współdzielone przez kilka projektów, trzymane osobno od kodu.
{: .fs-5 .fw-300 }

Katalog to repozytorium git z kartami: jeden folder na element, wraz z jego
obrazami. Integracje pobierają go i przechowują w pamięci podręcznej; karty
nigdy nie sięgają po niego same. Pożyteczny skutek: dodanie urządzenia,
gatunku czy modelu zraszacza nie wymaga wydania nowej wersji karty ani
integracji.

{% include galerie.html dossier="catalogues" taille="petite" images="reeftech/ecumeur.webp|Odpieniacz;reeftech/eclairage.webp|Oświetlenie;reeftech/supplement-aragonite.webp|Suplement;reeftank/poisson-clown.webp|Błazenek;reeftank/etoile-de-sable.webp|Rozgwiazda piaskowa;reeftank/anubias.webp|Anubias;house/cerisier-du-japon.webp|Wiśnia japońska;house/koi.webp|Karpie koi" %}

Każda integracja czyta też folder lokalny, wspólny dla wszystkich: to, co
użytkownik dodaje u siebie, nie musi przechodzić przez publiczne repozytorium.

## Katalogi

{% include liste-projets.html pole="catalogues" %}
