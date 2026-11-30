---
title: House View
layout: default
parent: Casa
pole: maison
nav_order: 1
permalink: /projets/house-view/
lang: it
---

{% include retour.html %}

# House View
{: .no_toc }

Una vista 3D viva della casa e del suo terreno, in una dashboard di Home
Assistant.
{: .fs-5 .fw-300 }

`ha-house-view-component` · [repository GitHub](https://github.com/Elwinmage/ha-house-view-component) · presente nel Marketplace

<img class="et-vitrine" src="{{ site.racine }}/assets/images/house-view/vitrine.jpg" alt="Una casa e il suo terreno in vista 3D: terrazza, piscina, laghetto, recinzioni e irrigazione in corso">

<details open markdown="block">
  <summary>In questa pagina</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

## L'idea

Le planimetrie interattive esistenti si basano su immagini e maschere: a ogni
modifica bisogna rifare il ritaglio. Qui la scena viene ricostruita a partire
da una planimetria e da dati pubblici, poi disegnata in 3D dalla card.
Spostare una luce o aggiungere una stanza è una modifica di configurazione,
non un lavoro di ritocco d'immagine.

## Che cosa si vede

- **L'edificio**, su più livelli, con le sue stanze collegate alle aree di
  Home Assistant: un clic su una stanza ne apre la vista.
- **Il terreno**, recuperato automaticamente da dati pubblici di altimetria e
  catasto, con le recinzioni tracciate lato per lato (rete, palizzata, muro,
  copertina) e gli annessi riportati alla giusta altezza.
- **Le luci**, al loro posto nella stanza, con il loro colore reale.
- **Il meteo e la stagione**: pioggia orientata dal vento, neve, intensità
  luminosa, alberi che fioriscono, si coprono e poi perdono le foglie.
- **Le entità**, posate dove si vuole — bollino o icona, etichetta a terra o
  sul muro.
- **Gli allarmi**, rilevati da soli — fumo, gas, perdita d'acqua, intrusione:
  la stanza interessata mostra una campana rossa.
- **Le finestre da richiudere**, con
  [Window Airing]({{ '/projets/window-airing/' | relative_url }}): quella
  rimasta aperta troppo a lungo lampeggia in rosso, sotto un pittogramma.
- **Un acquario**, quello di [ReefTank]({{ '/poles/aquarium/' | relative_url }}),
  mostrato in diretta su un rettangolo delle dimensioni della vasca.

{% include galerie.html dossier="house-view" images="vue-generale.jpg|La vista generale, con i sensori posati sull'edificio;coupe.jpg|Il piano terra in sezione: ogni stanza è un'area;hiver.jpg|Anteprima forzata: inverno, neve;soiree.jpg|La sera: tapparelle abbassate, luci con il loro colore;alarmes.jpg|Un allarme scattato, segnalato sulla casa" %}

## Che cosa si muove

Tapparelle, porte, finestre, porte del garage, un aspirapolvere che percorre le
stanze, un robot da piscina, irrigazione a goccia e irrigatori rotanti, un
laghetto con i suoi pesci e la sua cascata.

{% include galerie.html dossier="house-view" images="anim-saisons.webp|Un albero nel corso delle stagioni;anim-fenetres.webp|Finestre che si aprono;anim-volets.webp|Tapparelle avvolgibili;anim-aeration.webp|Una finestra da richiudere, segnalata da Window Airing;anim-arrosage.webp|Irrigatori: settore irrigato e getto animato;aspirateur.jpg|L'aspirapolvere: stanza in corso e avanzamento;etang.jpg|Un laghetto, la sua isola e le sue carpe" %}

## Fonti della planimetria

Quattro ingressi possibili, nessuno obbligatorio:

| Fonte | Uso |
|:---|:---|
| Sweet Home 3D | Una planimetria esistente, importata così com'è |
| Editor integrato | Disegnare stanze rettangolari direttamente nella card |
| IFC | Esportazione da un software di modellazione dell'edificio |
| SVG | Una planimetria vettoriale, o le stanze rilevate da un robot aspirapolvere |

<img class="et-capture" src="{{ site.racine }}/assets/images/house-view/plan-simple.jpg" alt="L'editor di planimetria semplice: stanze rettangolari disegnate nella card" width="640">

## Prestazioni

La scena è regolabile: qualità alleggerita durante i movimenti della camera,
ombre su richiesta, scena tenuta in riserva quando si cambia dashboard. Quanto
basta per restare fluida su un hardware piccolo come un Raspberry Pi.

## Dimostrazione

Con l'integrazione viene fornita una vista dimostrativa, con una casa e un
terreno fittizi. All'installazione è nascosta per impostazione predefinita.

[Video di presentazione](https://youtu.be/MyXz5AVbtJI){: .btn }

## Catalogo

Gli alberi — fino a quattro rappresentazioni per specie, una per stagione —,
le recinzioni, gli oggetti e i pesci da laghetto provengono dal catalogo
[`house-catalog`]({{ '/projets/catalogues/' | relative_url }}).
