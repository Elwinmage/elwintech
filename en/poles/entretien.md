---
title: Maintenance
layout: default
nav_order: 40
has_children: true
permalink: /poles/entretien/
lang: en
---

{% include retour.html %}

# Maintenance
{: .no_toc }

The recurring chores of the house: air conditioning filters, boiler servicing,
cartridges, seals, drains.
{: .fs-5 .fw-300 }

Home Assistant is very good at telling what a device is doing right now. It
cannot tell that a filter has 400 hours on it and should have been changed
three weeks ago. That is what this section does, taken from the aquarium
maintenance and extended to the rest of the house: a *place > equipment >
task* hierarchy, frequencies that can be seasonal, and a reminder when the due
date passes.

<img class="et-capture" src="{{ site.racine }}/assets/images/captures/maintenance-hub.png" alt="The Maintenance Hub card: tasks grouped by piece of equipment, with their due date" width="560">

Real card, demonstration data.
{: .et-note-capture }

## The projects

{% include liste-projets.html pole="entretien" %}
