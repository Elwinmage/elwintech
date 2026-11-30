---
title: Manutenzione
layout: default
nav_order: 40
has_children: true
permalink: /poles/entretien/
lang: it
---

{% include retour.html %}

# Manutenzione
{: .no_toc }

Le attività ricorrenti della casa: filtri del climatizzatore, manutenzione
della caldaia, cartucce, guarnizioni, svuotamenti.
{: .fs-5 .fw-300 }

Home Assistant sa dire benissimo che cosa sta facendo un apparecchio in questo
momento. Non sa dire che un filtro ha 400 ore e che avrebbe dovuto essere
cambiato tre settimane fa. È ciò che fa questa sezione, ripresa dalla
manutenzione dell'acquario ed estesa al resto della casa: una gerarchia
*luogo > apparecchio > attività*, frequenze che possono essere stagionali, e
un promemoria quando passa la scadenza.

<img class="et-capture" src="{{ site.racine }}/assets/images/captures/maintenance-hub.png" alt="La card Maintenance Hub: le attività raggruppate per apparecchio, con la loro scadenza" width="560">

Card reale, dati dimostrativi.
{: .et-note-capture }

## I progetti

{% include liste-projets.html pole="entretien" %}
