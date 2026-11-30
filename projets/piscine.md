---
title: Piscine
parent: Eau extérieure
nav_order: 2
permalink: /projets/piscine/
lang: fr
---

# Piscine
{: .no_toc }

L'automatisation du bassin : filtration, traitement, chauffage.
{: .fs-5 .fw-300 }

## Ce que ça couvre

- La **filtration**, avec des durées qui suivent la température de l'eau.
- Le **traitement** et le suivi des valeurs de l'eau.
- Le **chauffage** : pompe à chaleur pilotée par
  [pont Modbus]({{ '/poles/materiel/' | relative_url }}).
- Les **pompes**, protégées contre le fonctionnement à vide et les cycles
  trop courts.

## Ce qui s'y rattache

La détection de la couverture a sa propre
page — [Pool Cover]({{ '/projets/pool-cover/' | relative_url }}) — et
l'entretien récurrent (cartouches, nettoyages) passe par le
[Maintenance Hub]({{ '/projets/maintenance-hub/' | relative_url }}).

Le socle est en ESPHome et AppDaemon, hérité d'avant l'écosystème ; sa reprise
sous forme d'intégration est à l'étude.
