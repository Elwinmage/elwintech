---
title: Mantenimiento
layout: default
nav_order: 40
has_children: true
permalink: /poles/entretien/
lang: es
---

{% include retour.html %}

# Mantenimiento
{: .no_toc }

Las tareas recurrentes de la casa: filtros del aire acondicionado, revisión de
la caldera, cartuchos, juntas, vaciados.
{: .fs-5 .fw-300 }

Home Assistant sabe decir muy bien lo que un aparato está haciendo ahora
mismo. No sabe decir que un filtro lleva 400 horas y que debería haberse
cambiado hace tres semanas. Eso es lo que hace esta sección, tomada del
mantenimiento del acuario y extendida al resto de la casa: una jerarquía
*lugar > equipo > tarea*, frecuencias que pueden ser estacionales, y un
recordatorio cuando pasa el vencimiento.

<img class="et-capture" src="{{ site.racine }}/assets/images/captures/maintenance-hub.png" alt="La tarjeta Maintenance Hub: las tareas agrupadas por equipo, con su vencimiento" width="560">

Tarjeta real, datos de demostración.
{: .et-note-capture }

## Los proyectos

{% include liste-projets.html pole="entretien" %}
