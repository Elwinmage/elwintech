---
title: EMEC pH / Redox
layout: default
parent: Acqua esterna
pole: eau
nav_order: 2
permalink: /projets/emec/
lang: it
---

{% include retour.html %}

# EMEC pH / Redox
{: .no_toc }

Il regolatore di pH e Redox della piscina, letto e regolato da Home Assistant,
senza cloud né gateway.
{: .fs-5 .fw-300 }

`ha-esphome-emec` · componente esterno ESPHome · [repository GitHub](https://github.com/Elwinmage/ha-esphome-emec)

Validato su un regolatore simulato, non ancora su un vero WDPHRH da un ESP32:
verifica prima le letture, poi fidati delle scritture.
{: .note }

## Che cosa fa

Un ESP32 si collega al bus RS-485 del regolatore **EMEC WDPHRH**, come fa il
gateway BT ETH del produttore, e può convivere con esso. Legge il pH e il
Redox in diretta, gli allarmi e tutte le impostazioni, ed espone ciò che si
può regolare — setpoint, percentuali di dosaggio, modalità di funzionamento,
allarmi, portata, ingressi digitali — come normali entità ESPHome.

## Come parla

Il WDPHRH non parla Modbus, ma un protocollo ASCII della famiglia ERMES di cui
l'ESP è il master:

- un **battito ogni 500 ms**, senza il quale il regolatore smette di
  rispondere;
- un **ciclo di lettura** a ogni intervallo di aggiornamento, che pubblica
  solo ciò che è cambiato;
- una **scrittura in tre tempi**: rileggere il gruppo, cambiare un campo,
  riscrivere l'intero gruppo, poi rileggere. L'entità mostra il nuovo valore
  solo dopo la conferma: una scrittura rifiutata non lascia un valore
  sbagliato in Home Assistant.

## Le letture anomale

Una sonda o un cavo lungo restituiscono a volte un valore assurdo per una o
due letture. Il pH e il Redox vengono confrontati con l'ultima lettura
normale: un picco isolato viene ignorato, e uno scarto che dura fa scattare
un allarme invece di falsare i grafici.

## Hardware

Un qualsiasi ESP32 e un ricetrasmettitore RS-485, preferibilmente a direzione
automatica (tipo MAX13487E): quattro fili, e nessun pin di direzione da
pilotare.

## Due strade per lo stesso regolatore

Questo componente è il gemello ESPHome del supporto EMEC del
[Bridge Modbus](https://github.com/Elwinmage/ha-usr-modbus-bridge): stesso
protocollo, stesse entità. Cambia solo il posto in cui gira il codice —
sull'ESP, o in un'integrazione Home Assistant dietro un convertitore da RS-485
a Ethernet.
