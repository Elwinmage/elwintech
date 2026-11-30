---
title: Pool Cover
layout: default
parent: Acqua esterna
pole: eau
nav_order: 1
permalink: /projets/pool-cover/
lang: it
---

{% include retour.html %}

# Pool Cover
{: .no_toc }

Sapere se la copertura della piscina è stesa, con la telecamera, senza
installare un solo sensore.
{: .fs-5 .fw-300 }

`ha-pool-cover-component` · dominio `pool_cover` · [repository GitHub](https://github.com/Elwinmage/ha-pool-cover-component)

## Che cosa fa

Un `binary_sensor`: la copertura è sull'acqua, oppure è riposta.
L'integrazione prende un'immagine dalla telecamera che già sorveglia la vasca
e decide in base al colore della superficie dell'acqua, nient'altro.

## Come viene presa la decisione

Ogni pixel della zona della vasca viene confrontato con due colori di
riferimento appresi alla calibrazione — l'acqua nuda e la copertura. Il
confronto avviene sulla tinta, indipendentemente dalla luminosità: gli stessi
riferimenti servono di giorno e di notte, sotto il faretto della telecamera.

Un pixel che non somiglia né all'una né all'altra — una foglia, schiuma, un
riflesso del cielo — non vota. Se ce ne sono troppi, l'integrazione risponde
*sconosciuto* invece di tirare a indovinare.

L'avvolgitore non è un riferimento: è su ruote e può uscire dall'inquadratura.
Vota solo l'acqua.

## Calibrare con un clic

La zona della vasca si contorna in una card dedicata, poi basta un clic sulla
copertura. Il clic porta con sé la propria risposta: se cade nella zona della
vasca, la copertura è sull'acqua; altrimenti è riposta, e i due riferimenti
vengono appresi in un colpo solo.

Nulla è legato a un colore del telo. Una tapparella bianca si distingue
dall'acqua almeno quanto un telo a bolle blu.

## Cadenza

Per impostazione predefinita, un controllo ogni cinque minuti di giorno e ogni
mezz'ora di notte: un telo non si muove quasi mai di notte. Se la telecamera
ha un faretto, viene acceso per il tempo dello scatto, poi spento — anche
quando l'acquisizione fallisce.
