---
title: Host Agent
layout: default
parent: Infraestructura
pole: infrastructure
nav_order: 1
permalink: /projets/host-agent/
lang: es
---

{% include retour.html %}

# Host Agent
{: .no_toc }

El estado de los servidores Linux y de sus copias de seguridad, en Home
Assistant.
{: .fs-5 .fw-300 }

`ha-host-agent` · dominio `host_agent` · [repositorio GitHub](https://github.com/Elwinmage/ha-host-agent)

<img class="et-capture" src="{{ site.racine }}/assets/images/captures/host-agent.png" alt="La tarjeta Host Agent: discos, sistemas de archivos, copias de seguridad y salud de un servidor" width="560">

Tarjeta real, datos de demostración.
{: .et-note-capture }

## Las cuatro piezas

- Un **agente** Python en cada máquina, que publica lo que ve por MQTT.
- Una **integración** que añade una máquina a partir de su dirección y de un
  acceso SSH, instala en ella el agente, lo configura y lo actualiza — con
  vuelta atrás automática si la nueva versión no da señales.
- Una **tarjeta** dedicada, servida por la integración.
- Un **blueprint** de alerta para cualquier problema señalado por un agente.

## Lo que se recoge

| Ámbito | Lo que se vigila |
|:---|:---|
| Discos | Salud SMART, temperaturas, autopruebas programadas |
| Sistemas de archivos | Puntos de montaje esperados, espacio, inodos, paso a solo lectura |
| Copias de seguridad | Bóvedas dirvish, antigüedad de la última correcta, coherencia |
| Tareas | Frescura de un archivo o informe enviado por un script (rsync, cron…) |
| Sistema | Temperatura, memoria, reloj, alimentación de una Raspberry Pi |
| Almacenamiento | RAID y ZFS: capacidad, antigüedad del último *scrub* |
| Servicios | Unidades systemd que deben estar en marcha, actualizaciones pendientes |
| Núcleo | Errores del registro, con reglas de exclusión creadas desde la tarjeta |
| Tarjetas gráficas | Temperatura y memoria de vídeo, NVIDIA y AMD |

Una copia de seguridad que falla en silencio es el tipo de avería que se
descubre demasiado tarde: el proyecto existe ante todo por ella.

## Lo que Home Assistant puede hacer en la máquina

Deliberadamente poco. Las credenciales SSH solo sirven para la instalación y
no se conservan. Después, Home Assistant solo dispone de una cuenta
restringida, autorizada a lanzar un único comando que comprueba cada
argumento: puede instalar, reiniciar o retirar el agente, pero no tiene ni
shell ni acceso de escritura a las copias de seguridad.
