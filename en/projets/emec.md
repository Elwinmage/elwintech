---
title: EMEC pH / Redox
layout: default
parent: Outdoor water
pole: eau
nav_order: 2
permalink: /projets/emec/
lang: en
---

{% include retour.html %}

# EMEC pH / Redox
{: .no_toc }

The pool's pH and Redox controller, read and set from Home Assistant, with no
cloud and no gateway.
{: .fs-5 .fw-300 }

`ha-esphome-emec` · ESPHome external component · [GitHub repository](https://github.com/Elwinmage/ha-esphome-emec)

Validated against a simulated controller, not yet on a real WDPHRH from an
ESP32: check the readings first before relying on the writes.
{: .note }

## What it does

An ESP32 connects to the RS-485 bus of the **EMEC WDPHRH** controller, as the
manufacturer's BT ETH gateway does, and can coexist with it. It reads the pH
and the Redox live, the alarms and every setting, and exposes what can be set
— setpoints, dosing percentages, working modes, alarms, flow, digital inputs —
as ordinary ESPHome entities.

## How it talks

The WDPHRH does not speak Modbus, but an ASCII protocol of the ERMES family in
which the ESP is the master:

- a **heartbeat every 500 ms**, without which the controller stops
  answering;
- a **read cycle** at each update interval, which only publishes what has
  changed;
- a **three-step write**: read the group again, change one field, write the
  whole group back, then read again. The entity only shows the new value once
  it is acknowledged: a rejected write leaves no wrong value in Home
  Assistant.

## Abnormal readings

A probe or a long cable sometimes returns an absurd value for one or two
readings. The pH and the Redox are compared with the last normal reading: an
isolated spike is ignored, and a deviation that lasts raises an alarm instead
of distorting the graphs.

## Hardware

Any ESP32 and an RS-485 transceiver, preferably an auto-direction one
(MAX13487E type): four wires, and no direction pin to drive.

## Two paths to the same controller

This component is the ESPHome twin of the EMEC support in the
[Modbus bridge](https://github.com/Elwinmage/ha-usr-modbus-bridge): same
protocol, same entities. Only the place where the code runs changes — on the
ESP, or in a Home Assistant integration behind an RS-485 to Ethernet
converter.
