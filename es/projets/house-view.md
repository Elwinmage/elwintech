---
title: House View
layout: default
parent: Casa
pole: maison
nav_order: 1
permalink: /projets/house-view/
lang: es
---

{% include retour.html %}

# House View
{: .no_toc }

Una vista 3D viva de la casa y de su terreno, en un panel de Home Assistant.
{: .fs-5 .fw-300 }

`ha-house-view-component` · [repositorio GitHub](https://github.com/Elwinmage/ha-house-view-component) · disponible en el Marketplace

<img class="et-vitrine" src="{{ site.racine }}/assets/images/house-view/vitrine.jpg" alt="Una casa y su terreno en vista 3D: terraza, piscina, estanque, vallas y riego en marcha">

<details open markdown="block">
  <summary>En esta página</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

## La idea

Los planos interactivos existentes se basan en imágenes y máscaras: con cada
cambio hay que rehacer el recorte. Aquí, la escena se reconstruye a partir de
un plano y de datos públicos, y luego la tarjeta la dibuja en 3D. Mover una
luz o añadir una habitación es un cambio de configuración, no un trabajo de
retoque de imagen.

## Lo que se ve

- **El edificio**, en varios niveles, con sus habitaciones vinculadas a las
  áreas de Home Assistant: un clic en una habitación abre su vista.
- **El terreno**, obtenido automáticamente de datos públicos de altimetría y
  catastro, con sus vallas trazadas lado a lado (malla, empalizada, muro,
  albardilla) y sus anexos ajustados en altura.
- **Las luces**, en su sitio dentro de la habitación, con su color real.
- **El tiempo y la estación**: lluvia orientada por el viento, nieve,
  intensidad luminosa, árboles que florecen, se cubren y luego pierden las
  hojas.
- **Las entidades**, colocadas donde se quiera — marca o icono, etiqueta en
  el suelo o en la pared.
- **Las alarmas**, detectadas por sí solas — humo, gas, fuga de agua,
  intrusión: la habitación afectada muestra una campana roja.
- **Las ventanas que hay que cerrar**, con
  [Window Airing]({{ '/projets/window-airing/' | relative_url }}): la que ha
  quedado abierta demasiado tiempo parpadea en rojo, bajo un pictograma.
- **Un acuario**, el de [ReefTank]({{ '/poles/aquarium/' | relative_url }}),
  mostrado en directo en un rectángulo del tamaño del tanque.

{% include galerie.html dossier="house-view" images="vue-generale.jpg|La vista general, con los sensores colocados sobre el edificio;coupe.jpg|La planta baja en sección: cada habitación es un área;hiver.jpg|Vista previa forzada: invierno, nieve;soiree.jpg|Por la noche: persianas bajadas, luces con su color;alarmes.jpg|Una alarma activada, señalada sobre la casa" %}

## Lo que se mueve

Persianas, puertas, ventanas, puertas de garaje, un aspirador que recorre las
habitaciones, un robot de piscina, riego por goteo y aspersores giratorios, un
estanque con sus peces y su cascada.

{% include galerie.html dossier="house-view" images="anim-saisons.webp|Un árbol a lo largo de las estaciones;anim-fenetres.webp|Ventanas que se abren;anim-volets.webp|Persianas enrollables;anim-aeration.webp|Una ventana que hay que cerrar, señalada por Window Airing;anim-arrosage.webp|Aspersores: sector regado y chorro animado;aspirateur.jpg|El aspirador: habitación en curso y avance;etang.jpg|Un estanque, su isla y sus carpas" %}

## Fuentes del plano

Cuatro entradas posibles, ninguna obligatoria:

| Fuente | Uso |
|:---|:---|
| Sweet Home 3D | Un plano existente, importado tal cual |
| Editor integrado | Dibujar habitaciones rectangulares directamente en la tarjeta |
| IFC | Exportación de un programa de modelado de edificios |
| SVG | Un plano vectorial, o las habitaciones trazadas por un robot aspirador |

<img class="et-capture" src="{{ site.racine }}/assets/images/house-view/plan-simple.jpg" alt="El editor de plano simple: habitaciones rectangulares dibujadas en la tarjeta" width="640">

## Rendimiento

La escena es ajustable: calidad aligerada durante los movimientos de cámara,
sombras bajo demanda, escena guardada en reserva al cambiar de panel. Lo
suficiente para seguir fluida en un hardware pequeño como una Raspberry Pi.

## Demostración

Con la integración se incluye una vista de demostración, con una casa y un
terreno ficticios. Está oculta por defecto en la instalación.

[Vídeo de presentación](https://youtu.be/MyXz5AVbtJI){: .btn }

## Catálogo

Los árboles — hasta cuatro representaciones por especie, una por estación —,
las vallas, los objetos y los peces de estanque proceden del catálogo
[`house-catalog`]({{ '/projets/catalogues/' | relative_url }}).
