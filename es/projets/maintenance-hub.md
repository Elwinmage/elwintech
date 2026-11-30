---
title: Maintenance Hub
layout: default
parent: Mantenimiento
pole: entretien
nav_order: 1
permalink: /projets/maintenance-hub/
lang: es
---

{% include retour.html %}

# Maintenance Hub
{: .no_toc }

Las tareas de mantenimiento de la casa, por lugar y por equipo.
{: .fs-5 .fw-300 }

`ha-maintenance-hub` · dominio `maintenance_hub` · [repositorio GitHub](https://github.com/Elwinmage/ha-maintenance-hub)

<img class="et-capture" src="{{ site.racine }}/assets/images/captures/maintenance-hub.png" alt="La tarjeta Maintenance Hub: las tareas agrupadas por equipo, con su vencimiento" width="560">

Tarjeta real, datos de demostración.
{: .et-note-capture }

## El principio

Tres niveles: un **lugar** que uno mismo nombra (casa principal, segunda
residencia, piscina), un **equipo** — aparato conocido por Home Assistant o
simple línea introducida a mano —, y sus **tareas**, cada una con su
frecuencia.

Una tarea es deslizante — «cada dos semanas desde la última vez» — o
estacional — «cada año el 15 de octubre»: la invernada o la revisión de la
caldera no se hacen cada 90 días. Las que responden a una obligación legal se
señalan como tales.

## En Home Assistant

- **Un sensor por tarea**, cuyo estado es el vencimiento: basta un simple
  disparador horario para automatizar sobre él.
- **Una lista de tareas por lugar**, con lo que llega pronto; marcar una
  línea registra el mantenimiento.
- **Una tarjeta**, servida por la integración, que muestra el estado de cada
  tarea y permite validarla, cambiar su intervalo o silenciar sus
  recordatorios. Muestra también las tareas del acuario: una sola vista para
  todo lo que hay que hacer.

Tres servicios — `reset`, `set_frequency`, `set_notify` — cubren el resto:
validar un mantenimiento desde una etiqueta NFC pegada en la bomba, por
ejemplo.

## Catálogo

Unos cuarenta tipos de equipo y más de un centenar de tareas listas para usar
— bomba de piscina, clorador salino, bomba de calor, caldera, climatizador,
detectores de humo, riego — proceden del catálogo
[`reeftech-catalog`]({{ '/projets/catalogues/' | relative_url }}), descargado
y mantenido al día por la integración.

{% include galerie.html dossier="catalogues" taille="petite" images="reeftech/pompe-de-brassage.webp|Bomba;reeftech/chauffage.webp|Calentador;reeftech/sterilisateur-uv.webp|Esterilizador UV;reeftech/ecumeur.webp|Skimmer" %}

## Código compartido

El renderizado se comparte con la tarjeta del acuario mediante el módulo
`ha-maintenance-ui`: una corrección de visualización beneficia a ambas.
