---
title: EMEC pH / Redox
layout: default
parent: Agua exterior
pole: eau
nav_order: 2
permalink: /projets/emec/
lang: es
---

{% include retour.html %}

# EMEC pH / Redox
{: .no_toc }

El regulador de pH y Redox de la piscina, leído y ajustado desde Home
Assistant, sin nube ni pasarela.
{: .fs-5 .fw-300 }

`ha-esphome-emec` · componente externo de ESPHome · [repositorio GitHub](https://github.com/Elwinmage/ha-esphome-emec)

Validado con un regulador simulado, todavía no con un WDPHRH real desde un
ESP32: comprueba primero las lecturas antes de fiarte de las escrituras.
{: .note }

## Lo que hace

Un ESP32 se conecta al bus RS-485 del regulador **EMEC WDPHRH**, como lo hace
la pasarela BT ETH del fabricante, y puede convivir con ella. Lee el pH y el
Redox en directo, las alarmas y todos los ajustes, y expone lo que se puede
ajustar — consignas, porcentajes de dosificación, modos de funcionamiento,
alarmas, caudal, entradas digitales — como entidades ESPHome corrientes.

## Cómo habla

El WDPHRH no habla Modbus, sino un protocolo ASCII de la familia ERMES en el
que el ESP es el maestro:

- un **latido cada 500 ms**, sin el cual el regulador deja de responder;
- un **ciclo de lectura** en cada intervalo de actualización, que solo
  publica lo que ha cambiado;
- una **escritura en tres tiempos**: volver a leer el grupo, cambiar un
  campo, reescribir el grupo entero, y volver a leer. La entidad solo muestra
  el nuevo valor una vez confirmado: una escritura rechazada no deja un valor
  falso en Home Assistant.

## Las lecturas anómalas

Una sonda o un cable largo devuelven a veces un valor absurdo durante una o
dos lecturas. El pH y el Redox se comparan con la última lectura normal: un
pico aislado se ignora, y una desviación que dura activa una alarma en lugar
de falsear las curvas.

## Hardware

Cualquier ESP32 y un transceptor RS-485, preferiblemente de dirección
automática (tipo MAX13487E): cuatro cables, y ningún pin de dirección que
controlar.

## Dos caminos hacia el mismo regulador

Este componente es el gemelo ESPHome del soporte EMEC del
[Puente Modbus](https://github.com/Elwinmage/ha-usr-modbus-bridge): mismo
protocolo, mismas entidades. Solo cambia el lugar donde se ejecuta el código
— en el ESP, o en una integración de Home Assistant detrás de un conversor de
RS-485 a Ethernet.
