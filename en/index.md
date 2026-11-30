---
title: Home
layout: default
nav_order: 1
permalink: /
lang: en
---

{% include selecteur-langue.html %}

# ElwinTech
{: .no_toc }

A set of open source projects that make a whole house fit into Home
Assistant: the building, the water, the aquarium, the maintenance and the
machines that keep the rest running. Each project installs on its own; they
are designed to work together.
{: .fs-5 .fw-300 }

<img class="et-vitrine" src="{{ site.racine }}/assets/images/house-view/vitrine.jpg" alt="A house and its grounds as a 3D view in Home Assistant">

[Browse the sections](#les-poles){: .btn .btn-primary .mr-2 }
[See on GitHub](https://github.com/Elwinmage){: .btn }

---

## The sections
{: #les-poles }

{% include cartes-poles.html %}

**ReefTech** is the oldest of these sections, and the most documented: the
building blocks reused everywhere else come from it. Its detailed
documentation still lives on [the ReefTech site](https://elwinmage.github.io/reeftank/).

---

## What all the projects have in common

### Local first

A device that speaks locally is driven locally. When the manufacturer leaves
no choice, its cloud is used and this is stated clearly; when its firmware can
be replaced, it is.

### The mechanism on one side, the policy on the other

An integration holds the logic and fires events. A blueprint decides who is
told, when, and at what time it is better to stay quiet. Nothing is notified
from hard-coded rules: everyone's habits do not have to be recompiled.

### Data kept out of the code

Equipment, species, trees, sprinkler models: all of it lives in
[shared catalogs]({{ '/poles/catalogues/' | relative_url }}) that the
integrations download. Adding a piece of equipment does not require a new
version of a card.

### Cards do not go on the Internet

Lovelace cards make no outgoing network call: everything they display is
served to them by the integration. A dashboard can still be displayed without
Internet access.

---

## Installation

Since Home Assistant 2026.11, HACS is part of Home Assistant under the name
**Marketplace** (*Settings > Marketplace*). On an older Home Assistant, the
same steps work in HACS.

Projects marked *Marketplace* in the tables are in the default catalog: they
install with a simple search. The others are added as a custom repository,
with the GitHub address given on their page.

---

## Project statuses

| Badge | What it means |
|:---|:---|
| ✅ published | Used at my place every day and versioned, whatever its version number |
| 🚧 in development | The code exists, but it is not in service yet |
| 💡 under study | The need is stated, no publishable code yet |

This legend is about **projects**. Inside each project, **device**
compatibility follows the other legend, the one of the repositories:
✅ supported, 🚧 in progress, 🧪 untested, ❌ not supported yet.

---

## Contact

A problem, an idea, a device to get recognised: open an *issue* on the
repository concerned. The link is on the project page.
