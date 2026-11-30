---
title: Window Airing
layout: default
parent: Casa
pole: maison
nav_order: 2
permalink: /projets/window-airing/
lang: it
---

{% include retour.html %}

# Window Airing
{: .no_toc }

Controlla l'aerazione stanza per stanza, e avvisa quando va storta.
{: .fs-5 .fw-300 }

`ha-window-airing` · dominio `window_airing` · [repository GitHub](https://github.com/Elwinmage/ha-window-airing)

## Che cosa fa

Una voce di configurazione per stanza. L'integrazione vi scopre da sola i
contatti delle finestre, le sonde di temperatura e il climatizzatore
dell'area, poi segue l'aerazione in corso: scarto tra interno ed esterno,
tendenza della temperatura, memoria dello stato di una finestra da un riavvio
all'altro, spegnimento e ripresa della climatizzazione mentre una finestra è
aperta.

Espone entità — lo scarto, la media interna, e tre sensori binari:
*aerazione utile*, *aperto sotto la pioggia*, *temperatura in aumento* — ed
emette eventi `window_airing_alert`, di tipo *airing*, *rain* o *season*. Si
ferma lì.

## La notifica sta a parte

Il blueprint fornito con il componente decide il resto: quale destinazione
`notify`, e a quali ore è meglio tacere. Cambiare la propria politica di
notifica non richiede di toccare l'integrazione.

## Estate, inverno

| | Estate | Inverno |
|:---|:---|:---|
| Avviso di chiusura | Scarto di temperatura e tendenza | Solo la durata di apertura, per finestra |
| Promemoria | Nessuno | Ogni 10 min, 3 al massimo |
| Climatizzatori spenti | Tutti quelli in funzione | Quelli che sanno raffreddare |
| Ore di silenzio | Rispettate | Ignorate |

La modalità inverno viene da una voce opzionale «La casa», comune a tutte le
stanze. Il passaggio da una stagione all'altra può essere automatico: verso
l'inverno quando il riscaldamento ha funzionato abbastanza a lungo nella
giornata, verso l'estate dopo diversi giorni senza riscaldare.

## Senza sonda esterna

Un'abitazione senza sonda di temperatura esterna usa un'entità `weather`
— Met.no, per esempio — come fonte esterna.

## Quale finestra?

Un avviso riguarda una stanza, ma è una finestra che bisogna andare a
chiudere. Oltre all'evento, che scompare una volta emesso, l'integrazione
conserva l'elenco delle finestre interessate come **stato**: tutte quelle
aperte in estate, solo quelle che hanno superato la loro durata in inverno.
Una card può quindi mostrare la finestra giusta, anche dopo aver ricaricato la
pagina.

## Nella vista della casa

[House View]({{ '/projets/house-view/' | relative_url }}) legge questo elenco:
la finestra da richiudere lampeggia in rosso, sotto un pittogramma di finestra
aperta — una nuvola di pioggia per una finestra aperta sotto la pioggia. Un
clic sul pittogramma apre il sensore della stanza, con i suoi motivi e le sue
temperature.

<img class="et-capture" src="{{ site.racine }}/assets/images/house-view/anim-aeration.webp" alt="Nella vista 3D della casa, una finestra rimasta aperta lampeggia in rosso sotto un pittogramma" width="440">

Questi avvisi non vengono contati con gli allarmi della casa: una finestra da
richiudere non è né una perdita né del fumo.
