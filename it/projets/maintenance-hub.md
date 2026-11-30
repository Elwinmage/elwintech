---
title: Maintenance Hub
layout: default
parent: Manutenzione
pole: entretien
nav_order: 1
permalink: /projets/maintenance-hub/
lang: it
---

{% include retour.html %}

# Maintenance Hub
{: .no_toc }

Le attività di manutenzione della casa, per luogo e per apparecchio.
{: .fs-5 .fw-300 }

`ha-maintenance-hub` · dominio `maintenance_hub` · [repository GitHub](https://github.com/Elwinmage/ha-maintenance-hub)

<img class="et-capture" src="{{ site.racine }}/assets/images/captures/maintenance-hub.png" alt="La card Maintenance Hub: le attività raggruppate per apparecchio, con la loro scadenza" width="560">

Card reale, dati dimostrativi.
{: .et-note-capture }

## Il principio

Tre livelli: un **luogo** a cui si dà il nome che si vuole (casa principale,
seconda casa, piscina), un **apparecchio** — dispositivo noto a Home Assistant
o semplice riga inserita a mano —, e le sue **attività**, ciascuna con la
propria frequenza.

Un'attività è scorrevole — «ogni due settimane dall'ultima volta» — o
stagionale — «ogni anno il 15 ottobre»: lo svernamento o la manutenzione della
caldaia non si fanno ogni 90 giorni. Quelle che rientrano in un obbligo di
legge sono segnalate come tali.

## In Home Assistant

- **Un sensore per attività**, il cui stato è la scadenza: basta un semplice
  trigger orario per automatizzarci sopra.
- **Un elenco di attività per luogo**, con ciò che arriva a breve; spuntare
  una riga registra la manutenzione.
- **Una card**, servita dall'integrazione, che mostra lo stato di ogni
  attività e permette di convalidarla, cambiarne l'intervallo o disattivarne i
  promemoria. Mostra anche le attività dell'acquario: una sola vista per tutto
  ciò che c'è da fare.

Tre servizi — `reset`, `set_frequency`, `set_notify` — coprono il resto:
convalidare una manutenzione da un tag NFC incollato sulla pompa, per esempio.

## Catalogo

Una quarantina di tipi di apparecchio e oltre un centinaio di attività pronte
all'uso — pompa della piscina, elettrolizzatore, pompa di calore, caldaia,
climatizzatore, rilevatori di fumo, irrigazione — provengono dal catalogo
[`reeftech-catalog`]({{ '/projets/catalogues/' | relative_url }}), scaricato
e tenuto aggiornato dall'integrazione.

{% include galerie.html dossier="catalogues" taille="petite" images="reeftech/pompe-de-brassage.webp|Pompa;reeftech/chauffage.webp|Riscaldatore;reeftech/sterilisateur-uv.webp|Sterilizzatore UV;reeftech/ecumeur.webp|Schiumatoio" %}

## Codice condiviso

Il rendering è condiviso con la card dell'acquario tramite il modulo
`ha-maintenance-ui`: una correzione di visualizzazione giova a entrambe.
