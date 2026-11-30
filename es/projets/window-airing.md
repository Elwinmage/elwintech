---
title: Window Airing
layout: default
parent: Casa
pole: maison
nav_order: 2
permalink: /projets/window-airing/
lang: es
---

{% include retour.html %}

# Window Airing
{: .no_toc }

Vigila la ventilación habitación por habitación, y avisa cuando sale mal.
{: .fs-5 .fw-300 }

`ha-window-airing` · dominio `window_airing` · [repositorio GitHub](https://github.com/Elwinmage/ha-window-airing)

## Lo que hace

Una entrada de configuración por habitación. La integración descubre por sí
sola los contactos de ventana, las sondas de temperatura y el aire
acondicionado del área, y luego sigue la ventilación en curso: diferencia
entre interior y exterior, tendencia de la temperatura, memoria del estado de
una ventana de un reinicio a otro, corte y reanudación de la climatización
mientras una ventana está abierta.

Expone entidades — la diferencia, la media interior, y tres sensores
binarios: *ventilación útil*, *abierto bajo la lluvia*, *temperatura en
aumento* — y emite eventos `window_airing_alert`, de tipo *airing*, *rain* o
*season*. Ahí se detiene.

## La notificación va aparte

El blueprint que acompaña al componente decide el resto: qué destino `notify`,
y a qué horas es mejor callar. Cambiar la política de notificación no exige
tocar la integración.

## Verano, invierno

| | Verano | Invierno |
|:---|:---|:---|
| Alerta de cierre | Diferencia de temperatura y tendencia | Solo el tiempo de apertura, por ventana |
| Recordatorios | Ninguno | Cada 10 min, 3 como máximo |
| Climatizadores apagados | Todos los que están en marcha | Los que saben enfriar |
| Horas de silencio | Respetadas | Ignoradas |

El modo invierno procede de una entrada opcional «La casa», común a todas las
habitaciones. El paso de una estación a otra puede ser automático: a invierno
cuando la calefacción ha funcionado el tiempo suficiente durante el día, a
verano tras varios días sin calentar.

## Sin sonda exterior

Una vivienda sin sonda de temperatura exterior utiliza una entidad `weather`
— Met.no, por ejemplo — como fuente exterior.

## ¿Qué ventana?

Una alerta se refiere a una habitación, pero es una ventana lo que hay que ir
a cerrar. Además del evento, que desaparece una vez emitido, la integración
conserva la lista de las ventanas afectadas como **estado**: todas las que
están abiertas en verano, solo las que han superado su tiempo en invierno. Una
tarjeta puede así mostrar la ventana correcta, incluso tras recargar la página.

## En la vista de la casa

[House View]({{ '/projets/house-view/' | relative_url }}) lee esta lista: la
ventana que hay que cerrar parpadea en rojo, bajo un pictograma de ventana
abierta — una nube de lluvia para una ventana abierta bajo la lluvia. Un clic
en el pictograma abre el sensor de la habitación, con sus motivos y sus
temperaturas.

<img class="et-capture" src="{{ site.racine }}/assets/images/house-view/anim-aeration.webp" alt="En la vista 3D de la casa, una ventana que quedó abierta parpadea en rojo bajo un pictograma" width="440">

Estas alertas no se cuentan con las alarmas de la casa: una ventana que hay
que cerrar no es ni una fuga ni humo.
