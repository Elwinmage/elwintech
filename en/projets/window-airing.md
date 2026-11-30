---
title: Window Airing
layout: default
parent: House
pole: maison
nav_order: 2
permalink: /projets/window-airing/
lang: en
---

{% include retour.html %}

# Window Airing
{: .no_toc }

Monitors airing room by room, and warns when it goes wrong.
{: .fs-5 .fw-300 }

`ha-window-airing` · domain `window_airing` · [GitHub repository](https://github.com/Elwinmage/ha-window-airing)

## What it does

One configuration entry per room. The integration discovers on its own the
window contacts, the temperature probes and the air conditioner of the area,
then follows the airing in progress: gap between indoors and outdoors,
temperature trend, memory of a window's state from one restart to the next,
air conditioning switched off and back on while a window is open.

It exposes entities — the gap, the indoor average, and three binary sensors:
*airing useful*, *open in the rain*, *temperature rising* — and fires
`window_airing_alert` events, of type *airing*, *rain* or *season*. It stops
there.

## The notification is next to it

The blueprint shipped with the component decides the rest: which `notify`
target, and at what hours it is better to stay quiet. Changing your
notification policy does not require touching the integration.

## Summer, winter

| | Summer | Winter |
|:---|:---|:---|
| Closing alert | Temperature gap and trend | Open time alone, per window |
| Reminders | None | Every 10 min, 3 at most |
| Air conditioners switched off | All those running | Those that can cool |
| Quiet hours | Respected | Ignored |

Winter mode comes from an optional "The house" entry, common to all rooms.
The change from one season to the other can be automatic: to winter when the
heating has run long enough during the day, to summer after several days
without heating.

## Without an outdoor probe

A home without an outdoor temperature probe uses a `weather` entity —
Met.no, for example — as its outdoor source.

## Which window?

An alert is about a room, but it is a window that has to be closed. Besides
the event, which is gone once fired, the integration keeps the list of the
windows concerned as **state**: all the open ones in summer, only those past
their time in winter. A card can therefore show the right window, even after
the page is reloaded.

## In the house view

[House View]({{ '/projets/house-view/' | relative_url }}) reads this list: the
window to close flashes red, under an open-window pictogram — a rain cloud for
a window open in the rain. A click on the pictogram opens the room sensor,
with its reasons and its temperatures.

<img class="et-capture" src="{{ site.racine }}/assets/images/house-view/anim-aeration.webp" alt="In the 3D view of the house, a window left open flashes red under a pictogram" width="440">

These alerts are not counted with the alarms of the house: a window to close
is neither a leak nor smoke.
