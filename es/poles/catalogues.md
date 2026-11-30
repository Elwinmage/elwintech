---
title: Catálogos compartidos
layout: default
nav_order: 60
has_children: true
permalink: /poles/catalogues/
lang: es
---

{% include retour.html %}

# Catálogos compartidos
{: .no_toc }

Los datos que comparten varios proyectos, mantenidos aparte del código.
{: .fs-5 .fw-300 }

Un catálogo es un repositorio git de fichas: una carpeta por elemento, con sus
imágenes. Las integraciones lo descargan y lo guardan en caché; las tarjetas
nunca van a buscarlo ellas mismas. Consecuencia útil: añadir un equipo, una
especie o un modelo de aspersor no exige publicar una nueva versión de una
tarjeta o de una integración.

{% include galerie.html dossier="catalogues" taille="petite" images="reeftech/ecumeur.webp|Skimmer;reeftech/eclairage.webp|Iluminación;reeftech/supplement-aragonite.webp|Suplemento;reeftank/poisson-clown.webp|Pez payaso;reeftank/etoile-de-sable.webp|Estrella de arena;reeftank/anubias.webp|Anubias;house/cerisier-du-japon.webp|Cerezo japonés;house/koi.webp|Carpas koi" %}

Cada integración lee también una carpeta local, común a todas: lo que un
usuario añade en su casa no tiene que pasar por el repositorio público.

## Los catálogos

{% include liste-projets.html pole="catalogues" %}
