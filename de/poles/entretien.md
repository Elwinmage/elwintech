---
title: Wartung
layout: default
nav_order: 40
has_children: true
permalink: /poles/entretien/
lang: de
---

{% include retour.html %}

# Wartung
{: .no_toc }

Die wiederkehrenden Aufgaben im Haus: Filter der Klimaanlage, Wartung des
Heizkessels, Kartuschen, Dichtungen, Entleerungen.
{: .fs-5 .fw-300 }

Home Assistant kann sehr gut sagen, was ein Gerät gerade tut. Es kann nicht
sagen, dass ein Filter 400 Stunden hinter sich hat und vor drei Wochen hätte
gewechselt werden müssen. Genau das leistet dieser Bereich, übernommen von der
Wartung des Aquariums und auf den Rest des Hauses ausgeweitet: eine Hierarchie
*Ort > Gerät > Aufgabe*, Intervalle, die saisonal sein können, und eine
Erinnerung, wenn die Frist abläuft.

<img class="et-capture" src="{{ site.racine }}/assets/images/captures/maintenance-hub.png" alt="Die Karte Maintenance Hub: die Aufgaben nach Gerät gruppiert, mit ihrer Fälligkeit" width="560">

Echte Karte, Demonstrationsdaten.
{: .et-note-capture }

## Die Projekte

{% include liste-projets.html pole="entretien" %}
