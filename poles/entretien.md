---
title: Entretien
layout: default
nav_order: 40
has_children: true
permalink: /poles/entretien/
lang: fr
---

{% include retour.html %}

# Entretien
{: .no_toc }

Les tâches récurrentes de la maison : filtres de climatisation, entretien de
la chaudière, cartouches, joints, vidanges.
{: .fs-5 .fw-300 }

Home Assistant sait très bien dire ce qu'un appareil fait en ce moment. Il ne
sait pas dire qu'un filtre a 400 heures et qu'il aurait dû être changé il y a
trois semaines. C'est ce que fait ce pôle, repris de l'entretien de l'aquarium
et étendu au reste de la maison : une hiérarchie *lieu > équipement > tâche*,
des fréquences qui peuvent être saisonnières, et un rappel quand l'échéance
passe.

<img class="et-capture" src="{{ '/assets/images/captures/maintenance-hub.png' | relative_url }}" alt="La carte Maintenance Hub : les tâches groupées par équipement, avec leur échéance" width="560">

Carte réelle, données de démonstration.
{: .et-note-capture }

## Les projets

{% include liste-projets.html pole="entretien" %}
