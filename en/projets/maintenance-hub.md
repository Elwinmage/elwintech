---
title: Maintenance Hub
layout: default
parent: Maintenance
pole: entretien
nav_order: 1
permalink: /projets/maintenance-hub/
lang: en
---

{% include retour.html %}

# Maintenance Hub
{: .no_toc }

The maintenance tasks of the house, by place and by piece of equipment.
{: .fs-5 .fw-300 }

`ha-maintenance-hub` · domain `maintenance_hub` · [GitHub repository](https://github.com/Elwinmage/ha-maintenance-hub)

<img class="et-capture" src="{{ site.racine }}/assets/images/captures/maintenance-hub.png" alt="The Maintenance Hub card: tasks grouped by piece of equipment, with their due date" width="560">

Real card, demonstration data.
{: .et-note-capture }

## The principle

Three levels: a **place** you name yourself (main house, second home, pool), a
**piece of equipment** — a device known to Home Assistant or a simple line
entered by hand —, and its **tasks**, each with its frequency.

A task is rolling — "every two weeks since the last time" — or seasonal —
"every year on 15 October": winterising or servicing the boiler is not done
every 90 days. Those that fall under a regulatory obligation are flagged as
such.

## In Home Assistant

- **One sensor per task**, whose state is the due date: a simple time trigger
  is enough to automate on it.
- **One to-do list per place**, with what is coming soon; ticking a line
  records the maintenance.
- **A card**, served by the integration, which shows the state of each task
  and lets you validate it, change its interval or mute its reminders. It also
  shows the aquarium tasks: a single view for everything that has to be done.

Three services — `reset`, `set_frequency`, `set_notify` — cover the rest:
validating a maintenance from an NFC tag stuck on the pump, for example.

## Catalog

Some forty equipment types and more than a hundred ready-to-use tasks — pool
pump, chlorinator, heat pump, boiler, air conditioner, smoke detectors,
watering — come from the
[`reeftech-catalog`]({{ '/projets/catalogues/' | relative_url }}) catalog,
downloaded and kept up to date by the integration.

{% include galerie.html dossier="catalogues" taille="petite" images="reeftech/pompe-de-brassage.webp|Pump;reeftech/chauffage.webp|Heater;reeftech/sterilisateur-uv.webp|UV steriliser;reeftech/ecumeur.webp|Skimmer" %}

## Shared code

The rendering is shared with the aquarium card through the
`ha-maintenance-ui` module: a display fix benefits both.
