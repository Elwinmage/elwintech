---
title: Pool Cover
layout: default
parent: Agua exterior
pole: eau
nav_order: 1
permalink: /projets/pool-cover/
lang: es
---

{% include retour.html %}

# Pool Cover
{: .no_toc }

Saber si la cubierta de la piscina está desplegada, con la cámara, sin
instalar un solo sensor.
{: .fs-5 .fw-300 }

`ha-pool-cover-component` · dominio `pool_cover` · [repositorio GitHub](https://github.com/Elwinmage/ha-pool-cover-component)

## Lo que hace

Un `binary_sensor`: la cubierta está sobre el agua, o está recogida. La
integración toma una imagen de la cámara que ya vigila la piscina y decide
según el color de la superficie del agua, nada más.

## Cómo se toma la decisión

Cada píxel de la zona de la piscina se compara con dos colores de referencia
aprendidos en la calibración — el agua desnuda y la cubierta. La comparación
se hace sobre el tono, con independencia de la luminosidad: las mismas
referencias sirven de día y de noche, bajo el foco de la cámara.

Un píxel que no se parece ni a una ni a otra — una hoja, espuma, un reflejo
del cielo — no vota. Si hay demasiados, la integración responde *desconocido*
en lugar de adivinar.

El enrollador no sirve de referencia: va sobre ruedas y puede salir del
encuadre. Solo vota el agua.

## Calibrar con un clic

La zona de la piscina se delimita en una tarjeta dedicada, y luego basta un
clic sobre la cubierta. El clic lleva su propia respuesta: si cae dentro de la
zona de la piscina, la cubierta está sobre el agua; si no, está recogida, y
las dos referencias se aprenden de una vez.

Nada depende de un color de lona. Una persiana de lamas blanca se distingue
del agua al menos tan bien como una lona de burbujas azul.

## Cadencia

Por defecto, una comprobación cada cinco minutos de día y cada media hora de
noche: una lona casi nunca se mueve de noche. Si la cámara tiene un foco, se
enciende durante la toma y luego se apaga — también cuando la captura falla.
