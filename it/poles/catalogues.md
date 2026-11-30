---
title: Cataloghi condivisi
layout: default
nav_order: 60
has_children: true
permalink: /poles/catalogues/
lang: it
---

{% include retour.html %}

# Cataloghi condivisi
{: .no_toc }

I dati che più progetti condividono, tenuti separati dal codice.
{: .fs-5 .fw-300 }

Un catalogo è un repository git di schede: una cartella per elemento, con le
sue immagini. Le integrazioni lo scaricano e lo mettono in cache; le card non
vanno mai a cercarlo da sole. Conseguenza utile: aggiungere un apparecchio,
una specie o un modello di irrigatore non richiede di pubblicare una nuova
versione di una card o di un'integrazione.

{% include galerie.html dossier="catalogues" taille="petite" images="reeftech/ecumeur.webp|Schiumatoio;reeftech/eclairage.webp|Illuminazione;reeftech/supplement-aragonite.webp|Integratore;reeftank/poisson-clown.webp|Pesce pagliaccio;reeftank/etoile-de-sable.webp|Stella di sabbia;reeftank/anubias.webp|Anubias;house/cerisier-du-japon.webp|Ciliegio giapponese;house/koi.webp|Carpe koi" %}

Ogni integrazione legge anche una cartella locale, comune a tutte: ciò che un
utente aggiunge a casa propria non deve passare dal repository pubblico.

## I cataloghi

{% include liste-projets.html pole="catalogues" %}
