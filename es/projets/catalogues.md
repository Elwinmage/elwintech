---
title: Los catálogos
layout: default
parent: Catálogos compartidos
pole: catalogues
nav_order: 1
permalink: /projets/catalogues/
lang: es
---

{% include retour.html %}

# Los catálogos
{: .no_toc }

Tres repositorios de datos, y el editor que permite contribuir a ellos.
{: .fs-5 .fw-300 }

<details open markdown="block">
  <summary>En esta página</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

## `reeftech-catalog`

Lo consumen varias integraciones, tanto del acuario como de la casa:

- **equipment** — los equipos no conectados: imagen, tareas de mantenimiento
  habituales, vínculo con un enchufe controlado.
- **supplement** — los suplementos de dosificación, para no tener que
  publicar una versión de tarjeta con cada producto nuevo.
- **parameter** — los parámetros del agua, químicos y físicos, con su unidad,
  su categoría y su banda de referencia.

{% include galerie.html dossier="catalogues/reeftech" taille="petite" images="pompe-de-brassage.webp|Bomba de movimiento;eclairage.webp|Iluminación;ecumeur.webp|Skimmer;sterilisateur-uv.webp|Esterilizador UV;chauffage.webp|Calentador;supplement-ca.webp|Calcio;supplement-essential.webp|Oligoelementos;supplement-aragonite.webp|Aragonito" %}

## `reeftank-catalog`

Las fichas de especies — peces, invertebrados, plantas — que usa la vista del
acuario: nombre, necesidades, imágenes, y una animación de nado construida a
partir de una simple foto.

{% include galerie.html dossier="catalogues/reeftank" taille="petite" images="chirurgien-poudre-bleu.webp|Cirujano azul;poisson-clown.webp|Pez payaso;combattant.webp|Betta;apistogramma.webp|Apistogramma;etoile-de-sable.webp|Estrella de arena;crevette.webp|Gamba;anubias.webp|Anubias;bucephalandra.webp|Bucephalandra;anim-poisson-clown.webp|Animación de nado" %}

## `house-catalog`

Lo que dibuja la vista de la casa: los árboles, los objetos, los peces de
estanque, los pavimentos de caminos y terrazas, los tipos de vallas, los
modelos de aspersores.

Las fichas contienen **solo datos**: ni modelo 3D, ni textura. Un árbol son
unos cuantos números y unos cuantos colores por estación; un objeto, una lista
de cajas, cilindros y esferas. La tarjeta los dibuja ella misma, con su
estilo, y una sección entera pesa unos pocos kilobytes.

{% include galerie.html dossier="catalogues/house" taille="petite" images="pommier.webp|Manzano, cuatro estaciones;cerisier-du-japon.webp|Cerezo japonés;chene.webp|Roble;koi.webp|Carpas koi;chaise.webp|Silla" %}

## El editor

`catalog-editor` · dominio `catalog_editor` · [repositorio GitHub](https://github.com/Elwinmage/catalog-editor)

Una tarjeta de Home Assistant para añadir o corregir una ficha: se elige el
catálogo, y ella propone los campos adecuados, imagen incluida.

{% include galerie.html dossier="catalogues" taille="large" images="editeur-accueil.png|Elegir un catálogo, buscar una ficha, crear una;editeur-photo.png|Basta una foto de perfil sobre fondo liso para la animación;editeur-apercus.png|La animación, probada sobre varios fondos;editeur-pr.png|Proponer al catálogo, y seguir tus pull requests" %}

Una ficha guardada se escribe en una capa local, común a todas las
integraciones que leen el catálogo: sirve de inmediato, sin esperar a una
publicación. Proponerla al catálogo público — una *pull request*, tras una
autenticación en GitHub — viene además.

## Los proyectos

{% include liste-projets.html pole="catalogues" %}
