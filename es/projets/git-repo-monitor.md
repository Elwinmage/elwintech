---
title: Git Repo Monitor
layout: default
parent: Infraestructura
pole: infrastructure
nav_order: 3
permalink: /projets/git-repo-monitor/
lang: es
---

{% include retour.html %}

# Git Repo Monitor
{: .no_toc }

El estado de todos tus repositorios git, en un panel.
{: .fs-5 .fw-300 }

`ha-git-repo-monitor` · [repositorio GitHub](https://github.com/Elwinmage/ha-git-repo-monitor)

<img class="et-capture" src="{{ site.racine }}/assets/images/git-repo-monitor/carte.png" alt="La tarjeta Git Repo Monitor: un repositorio desplegado con sus workflows, su última release y sus pull requests" width="560">

## Por qué

Cuando se mantienen una veintena de repositorios, el olvido clásico no es la
avería: es el cambio que quedó sin confirmar en una máquina, la rama que nunca
se subió, o el workflow fallido que no se vio pasar.

## Las dos piezas

- Un **demonio** Python en la máquina donde están las copias de trabajo.
  Publica todo por MQTT, con el descubrimiento automático de Home Assistant.
- Una **tarjeta** Lovelace, instalada desde el Marketplace.

## Lo que muestra

| Origen | Datos |
|:---|:---|
| Repositorio local | Rama, commits por subir o por bajar, cambios sin confirmar, última etiqueta, versión, cobertura de pruebas |
| GitHub | Última ejecución de cada workflow, última release y commits desde entonces, pull requests abiertas, issues, estrellas |
| Home Assistant | Instalaciones activas, para los repositorios que contienen una integración |

## Actualizado cuando algo cambia

Sin consultas en bucle: un cambio en `.git` se ve en dos segundos, un webhook
de GitHub o el flujo de actividad dispara el resto, y tras un *push* la
tarjeta sigue los workflows hasta el final de sus ejecuciones. Desde la
tarjeta se pueden relanzar los workflows fallidos.
