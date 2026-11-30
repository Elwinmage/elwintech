---
title: Pompa di calore Hayward
layout: default
parent: Acqua esterna
pole: eau
nav_order: 3
permalink: /projets/hayward/
lang: it
---

{% include retour.html %}

# Pompa di calore Hayward
{: .no_toc }

La pompa di calore della piscina come entità `climate`, senza cloud né
gateway.
{: .fs-5 .fw-300 }

`ha-esphome-hayward` · componente esterno ESPHome · [repository GitHub](https://github.com/Elwinmage/ha-esphome-hayward)

## Che cosa fa

Un ESP32 prende sul bus RS-485 il posto del modulo Wi-Fi di una pompa di
calore *inverter* **Hayward / Silverline**. Legge tutto ciò che la pompa
trasmette ed espone un'entità `climate` completa — accensione e spegnimento,
riscaldamento, raffreddamento o automatico, temperatura impostata — con i suoi
sensori.

| Entità | Che cosa fornisce |
|:---|:---|
| Pompa di calore | Accensione, modalità, setpoint, temperatura dell'acqua, azione in corso |
| Acqua | Temperatura in ingresso e in uscita |
| Aria | Temperatura ambiente e temperatura di mandata |
| Compressore | Corrente |
| Ventilatore | Velocità |

## Per quali pompe

I modelli recenti con pannello touch, il cui modulo Wi-Fi parla un protocollo
con trame di tipo Modbus a 9600 baud. I vecchi controller a un solo filo,
PC1000 e PC1001, non sono coperti.

## Come parla

Su questo bus il master è la scheda della pompa: trasmette le sue misure una
volta al secondo e interroga ogni periferica. Il componente risponde al posto
del modulo Wi-Fi, con l'identità corretta e un leggero ritardo — la scheda
tiene la linea per alcune decine di millisecondi dopo la sua domanda, e una
risposta immediata verrebbe schiacciata.

Per cambiare un'impostazione, alza un flag nella sua risposta; la scheda viene
allora a rileggere il blocco modificato e applica la modifica.

## Hardware

Un qualsiasi ESP32 e un ricetrasmettitore RS-485, preferibilmente a direzione
automatica (tipo MAX13487E), alimentato a 3,3 V. La massa comune tra l'ESP, il
modulo e il bus è obbligatoria.

## Con un convertitore di rete

Il [Bridge Modbus](https://github.com/Elwinmage/ha-usr-modbus-bridge) comanda
la stessa pompa di calore attraverso un convertitore da RS-485 a Ethernet e
un'integrazione Home Assistant, accanto alla pompa di filtrazione.
