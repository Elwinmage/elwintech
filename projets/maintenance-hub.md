---
title: Maintenance Hub
layout: default
parent: Entretien
pole: entretien
nav_order: 1
permalink: /projets/maintenance-hub/
lang: fr
---

{% include retour.html %}

# Maintenance Hub
{: .no_toc }

Les tâches d'entretien de la maison, par lieu et par équipement.
{: .fs-5 .fw-300 }

`ha-maintenance-hub` · domaine `maintenance_hub` · [dépôt GitHub](https://github.com/Elwinmage/ha-maintenance-hub)

<img class="et-capture" src="{{ site.racine }}/assets/images/captures/maintenance-hub.png" alt="La carte Maintenance Hub : les tâches groupées par équipement, avec leur échéance" width="560">

Carte réelle, données de démonstration.
{: .et-note-capture }

## Le principe

Trois niveaux : un **lieu** que l'on nomme soi-même (maison principale,
résidence secondaire, piscine), un **équipement** — appareil connu de Home
Assistant ou simple ligne saisie à la main —, et ses **tâches**, chacune avec
sa fréquence.

Une tâche est glissante — « toutes les deux semaines depuis la dernière
fois » — ou saisonnière — « chaque année le 15 octobre » : l'hivernage ou
l'entretien de la chaudière ne se font pas tous les 90 jours. Celles qui
relèvent d'une obligation réglementaire sont signalées comme telles.

## Dans Home Assistant

- **Un capteur par tâche**, dont l'état est l'échéance : un simple déclencheur
  horaire suffit pour automatiser dessus.
- **Une liste de tâches par lieu**, avec ce qui arrive bientôt ; cocher une
  ligne enregistre l'entretien.
- **Une carte**, servie par l'intégration, qui affiche l'état de chaque tâche
  et permet de la valider, de changer son intervalle ou de couper ses rappels.
  Elle montre aussi les tâches de l'aquarium : une seule vue pour tout ce qui
  est à faire.

Trois services — `reset`, `set_frequency`, `set_notify` — permettent le reste :
valider un entretien depuis une étiquette NFC collée sur la pompe, par exemple.

## Catalogue

Une quarantaine de types d'équipement et plus d'une centaine de tâches prêtes
à l'emploi — pompe de piscine, électrolyseur, pompe à chaleur, chaudière,
climatiseur, détecteurs de fumée, arrosage — viennent du catalogue
[`reeftech-catalog`]({{ '/projets/catalogues/' | relative_url }}), téléchargé
et tenu à jour par l'intégration.

{% include galerie.html dossier="catalogues" taille="petite" images="reeftech/pompe-de-brassage.webp|Pompe;reeftech/chauffage.webp|Chauffage;reeftech/sterilisateur-uv.webp|Stérilisateur UV;reeftech/ecumeur.webp|Écumeur" %}

## Code partagé

Le rendu est partagé avec la carte de l'aquarium par le module
`ha-maintenance-ui` : une correction d'affichage profite aux deux.
