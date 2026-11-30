---
title: Home
layout: default
nav_order: 1
permalink: /
lang: it
---

{% include selecteur-langue.html %}

# ElwinTech
{: .no_toc }

Un insieme di progetti open source che fanno stare un'intera casa in Home
Assistant: l'edificio, l'acqua, l'acquario, la manutenzione e le macchine che
fanno funzionare il resto. Ogni progetto si installa da solo; sono pensati per
funzionare insieme.
{: .fs-5 .fw-300 }

<img class="et-vitrine" src="{{ site.racine }}/assets/images/house-view/vitrine.jpg" alt="Una casa e il suo terreno in vista 3D in Home Assistant">

[Sfoglia le sezioni](#les-poles){: .btn .btn-primary .mr-2 }
[Vedi su GitHub](https://github.com/Elwinmage){: .btn }

---

## Le sezioni
{: #les-poles }

{% include cartes-poles.html %}

**ReefTech** è la più vecchia di queste sezioni, e la più documentata: da essa
provengono i mattoni riutilizzati in tutte le altre. La sua documentazione
dettagliata si trova ancora sul [sito ReefTech](https://elwinmage.github.io/reeftank/it.html).

---

## Ciò che accomuna tutti i progetti

### Prima il locale

Un dispositivo che parla in locale viene comandato in locale. Quando il
produttore non lascia scelta, si usa il suo cloud e lo si dice chiaramente;
quando il suo firmware può essere sostituito, lo si sostituisce.

### Il meccanismo da una parte, la politica dall'altra

Un'integrazione contiene la logica ed emette eventi. Un blueprint decide chi
viene avvisato, quando, e a che ora è meglio tacere. Nulla viene notificato
con regole fisse nel codice: le abitudini di ciascuno non devono essere
ricompilate.

### I dati fuori dal codice

Apparecchi, specie, alberi, modelli di irrigatori: tutto questo vive in
[cataloghi condivisi]({{ '/poles/catalogues/' | relative_url }}) che le
integrazioni scaricano. Aggiungere un apparecchio non richiede una nuova
versione di una card.

### Le card non vanno su Internet

Le card Lovelace non fanno alcuna chiamata di rete in uscita: tutto ciò che
mostrano viene servito dall'integrazione. Una dashboard resta visualizzabile
senza accesso a Internet.

---

## Installazione

Da Home Assistant 2026.11, HACS fa parte di Home Assistant con il nome di
**Marketplace** (*Impostazioni > Marketplace*). Su un Home Assistant più
vecchio, gli stessi passaggi funzionano in HACS.

I progetti contrassegnati *Marketplace* nelle tabelle sono nel catalogo
predefinito: si installano con una semplice ricerca. Gli altri si aggiungono
come repository personalizzato, con l'indirizzo GitHub indicato nella loro
pagina.

---

## Stati dei progetti

| Contrassegno | Che cosa significa |
|:---|:---|
| ✅ pubblicato | Usato a casa mia ogni giorno e versionato, qualunque sia il numero di versione |
| 🚧 in sviluppo | Il codice esiste, ma non è ancora in servizio |
| 💡 allo studio | L'esigenza è definita, ancora nessun codice pubblicabile |

Questa legenda riguarda i **progetti**. All'interno di ogni progetto, la
compatibilità dei **dispositivi** segue l'altra legenda, quella dei
repository: ✅ supportato, 🚧 in corso, 🧪 non testato, ❌ non ancora supportato.

---

## Contatti

Un problema, un'idea, un dispositivo da far riconoscere: apri una *issue* sul
repository interessato. Il link si trova nella pagina del progetto.
