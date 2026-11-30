---
title: Inicio
layout: default
nav_order: 1
permalink: /
lang: es
---

{% include selecteur-langue.html %}

# ElwinTech
{: .no_toc }

Un conjunto de proyectos de código abierto que hacen caber una casa entera en
Home Assistant: el edificio, el agua, el acuario, el mantenimiento y las
máquinas que hacen funcionar el resto. Cada proyecto se instala por separado;
están pensados para funcionar juntos.
{: .fs-5 .fw-300 }

<img class="et-vitrine" src="{{ site.racine }}/assets/images/house-view/vitrine.jpg" alt="Una casa y su terreno en vista 3D en Home Assistant">

[Recorrer las secciones](#les-poles){: .btn .btn-primary .mr-2 }
[Ver en GitHub](https://github.com/Elwinmage){: .btn }

---

## Las secciones
{: #les-poles }

{% include cartes-poles.html %}

**ReefTech** es la más antigua de estas secciones, y la más documentada: de
ella proceden las piezas que se reutilizan en todas las demás. Su documentación
detallada sigue en [el sitio ReefTech](https://elwinmage.github.io/reeftank/es.html).

---

## Lo que tienen en común todos los proyectos

### Primero lo local

Un aparato que habla en local se controla en local. Cuando el fabricante no
deja elección, se usa su nube y se dice claramente; cuando su firmware puede
sustituirse, se sustituye.

### El mecanismo por un lado, la política por otro

Una integración contiene la lógica y emite eventos. Un blueprint decide a
quién se avisa, cuándo, y a qué hora es mejor callar. Nada se notifica con
reglas fijas en el código: las costumbres de cada uno no tienen por qué
recompilarse.

### Los datos fuera del código

Equipos, especies, árboles, modelos de aspersores: todo ello vive en
[catálogos compartidos]({{ '/poles/catalogues/' | relative_url }}) que las
integraciones descargan. Añadir un equipo no exige una nueva versión de una
tarjeta.

### Las tarjetas no salen a Internet

Las tarjetas Lovelace no hacen ninguna llamada de red saliente: todo lo que
muestran se lo sirve la integración. Un panel sigue pudiéndose mostrar sin
acceso a Internet.

---

## Instalación

Desde Home Assistant 2026.11, HACS forma parte de Home Assistant con el nombre
de **Marketplace** (*Ajustes > Marketplace*). En un Home Assistant más antiguo,
los mismos pasos funcionan en HACS.

Los proyectos marcados *Marketplace* en las tablas están en el catálogo por
defecto: se instalan con una simple búsqueda. Los demás se añaden como
repositorio personalizado, con la dirección de GitHub indicada en su página.

---

## Estados de los proyectos

| Marca | Lo que significa |
|:---|:---|
| ✅ publicado | Lo uso en casa a diario y está versionado, sea cual sea su número de versión |
| 🚧 en desarrollo | El código existe, pero aún no está en servicio |
| 💡 en estudio | La necesidad está definida, aún sin código publicable |

Esta leyenda habla de los **proyectos**. Dentro de cada proyecto, la
compatibilidad de los **aparatos** sigue la otra leyenda, la de los
repositorios: ✅ soportado, 🚧 en curso, 🧪 sin probar, ❌ aún no soportado.

---

## Contacto

Un problema, una idea, un aparato que hacer reconocer: abre una *issue* en el
repositorio correspondiente. El enlace está en la página del proyecto.
