---
title: House View
layout: default
parent: House
pole: maison
nav_order: 1
permalink: /projets/house-view/
lang: en
---

{% include retour.html %}

# House View
{: .no_toc }

A living 3D view of the house and its grounds, in a Home Assistant dashboard.
{: .fs-5 .fw-300 }

`ha-house-view-component` · [GitHub repository](https://github.com/Elwinmage/ha-house-view-component) · listed in the Marketplace

<img class="et-vitrine" src="{{ site.racine }}/assets/images/house-view/vitrine.jpg" alt="A house and its grounds as a 3D view: terrace, pool, pond, fences and watering in progress">

<details open markdown="block">
  <summary>On this page</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

## The idea

Existing interactive floor plans rely on images and masks: with every change,
the cut-outs have to be redone. Here, the scene is rebuilt from a plan and
public data, then drawn in 3D by the card. Moving a light or adding a room is
a configuration change, not an image retouching job.

## What you see

- **The building**, on several levels, with its rooms linked to the Home
  Assistant areas: a click on a room opens its view.
- **The grounds**, fetched automatically from public elevation and land
  registry data, with fences drawn side by side (wire mesh, palisade, wall,
  coping) and outbuildings set at the right height.
- **The lights**, at their place in the room, with their real colour.
- **The weather and the season**: rain slanted by the wind, snow, light
  intensity, trees that blossom, leaf out and then lose their leaves.
- **The entities**, placed wherever you want — badge or icon, label on the
  ground or on the wall.
- **The alarms**, detected on their own — smoke, gas, water leak, intrusion:
  the room concerned shows a red bell.
- **The windows to close**, with
  [Window Airing]({{ '/projets/window-airing/' | relative_url }}): the one
  left open for too long flashes red, under a pictogram.
- **An aquarium**, the one from [ReefTank]({{ '/poles/aquarium/' | relative_url }}),
  shown live on a rectangle the size of the tank.

{% include galerie.html dossier="house-view" images="vue-generale.jpg|The general view, sensors placed on the building;coupe.jpg|The ground floor in section: each room is an area;hiver.jpg|Forced preview: winter, snow;soiree.jpg|In the evening: shutters down, lights in their colour;alarmes.jpg|A raised alarm, shown on the house" %}

## What moves

Shutters, doors, windows, garage doors, a vacuum going through the rooms, a
pool robot, drip irrigation and rotating sprinklers, a pond with its fish and
its waterfall.

{% include galerie.html dossier="house-view" images="anim-saisons.webp|A tree through the seasons;anim-fenetres.webp|Windows opening;anim-volets.webp|Roller shutters;anim-aeration.webp|A window to close, flagged by Window Airing;anim-arrosage.webp|Sprinklers: watered sector and animated jet;aspirateur.jpg|The vacuum: current room and progress;etang.jpg|A pond, its island and its carp" %}

## Plan sources

Four possible inputs, none of them mandatory:

| Source | Use |
|:---|:---|
| Sweet Home 3D | An existing plan, imported as is |
| Built-in editor | Drawing rectangular rooms directly in the card |
| IFC | Export from a building modelling program |
| SVG | A vector plan, or the rooms mapped by a robot vacuum |

<img class="et-capture" src="{{ site.racine }}/assets/images/house-view/plan-simple.jpg" alt="The simple plan editor: rectangular rooms drawn in the card" width="640">

## Performance

The scene is adjustable: lighter quality while the camera moves, shadows on
demand, scene kept in reserve when you switch dashboards. Enough to stay
smooth on small hardware such as a Raspberry Pi.

## Demonstration

A demonstration view, with a fictional house and grounds, ships with the
integration. It is hidden by default on installation.

[Presentation video](https://youtu.be/MyXz5AVbtJI){: .btn }

## Catalog

The trees — up to four renderings per species, one per season —, the fences,
the objects and the pond fish come from the
[`house-catalog`]({{ '/projets/catalogues/' | relative_url }}) catalog.
