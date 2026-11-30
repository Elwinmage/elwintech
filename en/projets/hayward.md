---
title: Hayward heat pump
layout: default
parent: Outdoor water
pole: eau
nav_order: 3
permalink: /projets/hayward/
lang: en
---

{% include retour.html %}

# Hayward heat pump
{: .no_toc }

The pool heat pump as a `climate` entity, with no cloud and no gateway.
{: .fs-5 .fw-300 }

`ha-esphome-hayward` · ESPHome external component · [GitHub repository](https://github.com/Elwinmage/ha-esphome-hayward)

## What it does

An ESP32 takes the place, on the RS-485 bus, of the Wi-Fi module of a
**Hayward / Silverline** *inverter* heat pump. It reads everything the pump
broadcasts and exposes a full `climate` entity — on and off, heating, cooling
or automatic, target temperature — with its sensors.

| Entity | What it gives |
|:---|:---|
| Heat pump | On/off, mode, setpoint, water temperature, current action |
| Water | Inlet and outlet temperature |
| Air | Ambient temperature and exhaust temperature |
| Compressor | Current |
| Fan | Speed |

## For which pumps

The recent touch-panel models, whose Wi-Fi module speaks a Modbus-framed
protocol at 9600 baud. The older single-wire controllers, PC1000 and PC1001,
are not covered.

## How it talks

On this bus, the pump's board is the master: it broadcasts its measurements
once per second and polls each peripheral. The component answers in place of
the Wi-Fi module, with the right identity and a slight delay — the board holds
the line for a few tens of milliseconds after its question, and an immediate
answer would be squashed.

To change a setting, it raises a flag in its answer; the board then comes to
read the edited block back and applies the change.

## Hardware

Any ESP32 and an RS-485 transceiver, preferably an auto-direction one
(MAX13487E type), powered from 3.3 V. A common ground between the ESP, the
module and the bus is mandatory.

## With a network converter

The [Modbus bridge](https://github.com/Elwinmage/ha-usr-modbus-bridge) drives
the same heat pump through an RS-485 to Ethernet converter and a Home
Assistant integration, alongside the filtration pump.
