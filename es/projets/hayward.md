---
title: Bomba de calor Hayward
layout: default
parent: Agua exterior
pole: eau
nav_order: 3
permalink: /projets/hayward/
lang: es
---

{% include retour.html %}

# Bomba de calor Hayward
{: .no_toc }

La bomba de calor de la piscina como una entidad `climate`, sin nube ni
pasarela.
{: .fs-5 .fw-300 }

`ha-esphome-hayward` · componente externo de ESPHome · [repositorio GitHub](https://github.com/Elwinmage/ha-esphome-hayward)

## Lo que hace

Un ESP32 ocupa en el bus RS-485 el lugar del módulo Wi-Fi de una bomba de
calor *inverter* **Hayward / Silverline**. Lee todo lo que la bomba difunde y
expone una entidad `climate` completa — marcha y paro, calefacción,
refrigeración o automático, temperatura de consigna — con sus sensores.

| Entidad | Lo que ofrece |
|:---|:---|
| Bomba de calor | Marcha, modo, consigna, temperatura del agua, acción en curso |
| Agua | Temperatura de entrada y de salida |
| Aire | Temperatura ambiente y temperatura de descarga |
| Compresor | Corriente |
| Ventilador | Velocidad |

## Para qué bombas

Los modelos recientes con pantalla táctil, cuyo módulo Wi-Fi habla un
protocolo con tramas tipo Modbus a 9600 baudios. Los antiguos controladores
de un solo hilo, PC1000 y PC1001, no están contemplados.

## Cómo habla

En este bus, el maestro es la placa de la bomba: difunde sus medidas una vez
por segundo e interroga a cada periférico. El componente responde en lugar del
módulo Wi-Fi, con la identidad correcta y un ligero retardo — la placa
mantiene la línea unas decenas de milisegundos después de su pregunta, y una
respuesta inmediata quedaría aplastada.

Para cambiar un ajuste, levanta una bandera en su respuesta; la placa vuelve
entonces a leer el bloque modificado y aplica el cambio.

## Hardware

Cualquier ESP32 y un transceptor RS-485, preferiblemente de dirección
automática (tipo MAX13487E), alimentado a 3,3 V. La masa común entre el ESP,
el módulo y el bus es obligatoria.

## Con un conversor de red

El [Puente Modbus](https://github.com/Elwinmage/ha-usr-modbus-bridge) controla
la misma bomba de calor a través de un conversor de RS-485 a Ethernet y una
integración de Home Assistant, junto a la bomba de filtración.
