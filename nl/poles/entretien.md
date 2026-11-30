---
title: Onderhoud
layout: default
nav_order: 40
has_children: true
permalink: /poles/entretien/
lang: nl
---

{% include retour.html %}

# Onderhoud
{: .no_toc }

De terugkerende klussen in huis: filters van de airco, onderhoud van de
verwarmingsketel, patronen, dichtingen, aftappen.
{: .fs-5 .fw-300 }

Home Assistant kan heel goed zeggen wat een apparaat op dit moment doet. Het
kan niet zeggen dat een filter er 400 uur op heeft zitten en drie weken
geleden vervangen had moeten worden. Dat doet dit onderdeel, overgenomen van
het onderhoud van het aquarium en uitgebreid naar de rest van het huis: een
hiërarchie *plaats > toestel > taak*, frequenties die seizoensgebonden kunnen
zijn, en een herinnering wanneer de vervaldatum voorbij is.

<img class="et-capture" src="{{ site.racine }}/assets/images/captures/maintenance-hub.png" alt="De kaart Maintenance Hub: de taken gegroepeerd per toestel, met hun vervaldatum" width="560">

Echte kaart, demonstratiegegevens.
{: .et-note-capture }

## De projecten

{% include liste-projets.html pole="entretien" %}
