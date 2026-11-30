---
title: Pool Cover
layout: default
parent: Outdoor water
pole: eau
nav_order: 1
permalink: /projets/pool-cover/
lang: en
---

{% include retour.html %}

# Pool Cover
{: .no_toc }

Knowing whether the pool cover is deployed, with the camera, without
installing a single sensor.
{: .fs-5 .fw-300 }

`ha-pool-cover-component` · domain `pool_cover` · [GitHub repository](https://github.com/Elwinmage/ha-pool-cover-component)

## What it does

One `binary_sensor`: the cover is on the water, or it is put away. The
integration takes a picture from the camera that already watches the pool and
decides on the colour of the water surface, nothing else.

## How the decision is made

Each pixel of the pool area is compared with two reference colours learned at
calibration — bare water and the cover. The comparison is made on hue,
regardless of brightness: the same references serve by day and by night,
under the camera's spotlight.

A pixel that looks like neither — a leaf, foam, a reflection of the sky —
does not vote. If there are too many of them, the integration answers
*unknown* rather than guessing.

The reel is not a landmark: it is on wheels and can leave the frame. Only the
water votes.

## Calibrating with a click

The pool area is outlined in a dedicated card, then one click on the cover is
enough. The click carries its own answer: if it falls inside the pool area,
the cover is on the water; otherwise it is put away, and both references are
learned at once.

Nothing is specific to a cover colour. A white slatted cover stands out from
the water at least as well as a blue bubble cover.

## Pace

By default, one check every five minutes by day and every half hour at night:
a cover hardly ever moves at night. If the camera has a spotlight, it is
switched on for the shot, then off — including when the capture fails.
