---
title: I cataloghi
layout: default
parent: Cataloghi condivisi
pole: catalogues
nav_order: 1
permalink: /projets/catalogues/
lang: it
---

{% include retour.html %}

# I cataloghi
{: .no_toc }

Tre repository di dati, e l'editor che permette di contribuirvi.
{: .fs-5 .fw-300 }

<details open markdown="block">
  <summary>In questa pagina</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

## `reeftech-catalog`

Usato da più integrazioni, dell'acquario come della casa:

- **equipment** — gli apparecchi non connessi: immagine, attività di
  manutenzione abituali, collegamento con una presa comandata.
- **supplement** — gli integratori di dosaggio, per non dover più pubblicare
  una versione della card a ogni nuovo prodotto.
- **parameter** — i parametri dell'acqua, chimici e fisici, con la loro
  unità, la loro categoria e la loro fascia di riferimento.

{% include galerie.html dossier="catalogues/reeftech" taille="petite" images="pompe-de-brassage.webp|Pompa di movimento;eclairage.webp|Illuminazione;ecumeur.webp|Schiumatoio;sterilisateur-uv.webp|Sterilizzatore UV;chauffage.webp|Riscaldatore;supplement-ca.webp|Calcio;supplement-essential.webp|Oligoelementi;supplement-aragonite.webp|Aragonite" %}

## `reeftank-catalog`

Le schede delle specie — pesci, invertebrati, piante — usate dalla vista
dell'acquario: nome, esigenze, immagini, e un'animazione di nuoto costruita a
partire da una semplice foto.

{% include galerie.html dossier="catalogues/reeftank" taille="petite" images="chirurgien-poudre-bleu.webp|Chirurgo blu;poisson-clown.webp|Pesce pagliaccio;combattant.webp|Combattente;apistogramma.webp|Apistogramma;etoile-de-sable.webp|Stella di sabbia;crevette.webp|Gamberetto;anubias.webp|Anubias;bucephalandra.webp|Bucephalandra;anim-poisson-clown.webp|Animazione di nuoto" %}

## `house-catalog`

Ciò che disegna la vista della casa: gli alberi, gli oggetti, i pesci da
laghetto, i rivestimenti di vialetti e terrazze, i tipi di recinzione, i
modelli di irrigatori.

Le schede contengono **solo dati**: né modello 3D, né texture. Un albero è
qualche numero e qualche colore per stagione; un oggetto, un elenco di
scatole, cilindri e sfere. La card li disegna da sé, nel suo stile, e
un'intera sezione pesa pochi kilobyte.

{% include galerie.html dossier="catalogues/house" taille="petite" images="pommier.webp|Melo, quattro stagioni;cerisier-du-japon.webp|Ciliegio giapponese;chene.webp|Quercia;koi.webp|Carpe koi;chaise.webp|Sedia" %}

## L'editor

`catalog-editor` · dominio `catalog_editor` · [repository GitHub](https://github.com/Elwinmage/catalog-editor)

Una card di Home Assistant per aggiungere o correggere una scheda: si sceglie
il catalogo, e lei propone i campi adatti, immagine compresa.

{% include galerie.html dossier="catalogues" taille="large" images="editeur-accueil.png|Scegliere un catalogo, cercare una scheda, crearne una;editeur-photo.png|Basta una foto di profilo su sfondo uniforme per l'animazione;editeur-apercus.png|L'animazione, provata su diversi sfondi;editeur-pr.png|Proporre al catalogo, e seguire le proprie pull request" %}

Una scheda salvata viene scritta in uno strato locale, comune a tutte le
integrazioni che leggono il catalogo: serve subito, senza attendere una
pubblicazione. Proporla al catalogo pubblico — una *pull request*, dopo
un'autenticazione GitHub — viene in più.

## I progetti

{% include liste-projets.html pole="catalogues" %}
