---
title: EMEC pH / Redox
layout: default
parent: Água exterior
pole: eau
nav_order: 2
permalink: /projets/emec/
lang: pt
---

{% include retour.html %}

# EMEC pH / Redox
{: .no_toc }

O regulador de pH e de Redox da piscina, lido e regulado a partir do Home
Assistant, sem cloud nem gateway.
{: .fs-5 .fw-300 }

`ha-esphome-emec` · componente externo ESPHome · [repositório GitHub](https://github.com/Elwinmage/ha-esphome-emec)

Validado num regulador simulado, ainda não num WDPHRH real a partir de um
ESP32: verifique primeiro as leituras antes de confiar nas escritas.
{: .note }

## O que faz

Um ESP32 liga-se ao barramento RS-485 do regulador **EMEC WDPHRH**, como faz o
gateway BT ETH do fabricante, e pode coexistir com ele. Lê o pH e o Redox em
direto, os alarmes e todas as regulações, e expõe o que se pode regular —
valores de referência, percentagens de dosagem, modos de funcionamento,
alarmes, caudal, entradas digitais — como entidades ESPHome comuns.

## Como fala

O WDPHRH não fala Modbus, mas um protocolo ASCII da família ERMES em que o ESP
é o mestre:

- um **batimento a cada 500 ms**, sem o qual o regulador deixa de responder;
- um **ciclo de leitura** a cada intervalo de atualização, que só publica o
  que mudou;
- uma **escrita em três tempos**: reler o grupo, mudar um campo, reescrever o
  grupo inteiro, e depois reler. A entidade só mostra o novo valor depois de
  confirmado: uma escrita recusada não deixa um valor errado no Home
  Assistant.

## As leituras anómalas

Uma sonda ou um cabo comprido devolvem por vezes um valor absurdo durante uma
ou duas leituras. O pH e o Redox são comparados com a última leitura normal:
um pico isolado é ignorado, e um desvio que dura dispara um alarme em vez de
falsear os gráficos.

## Hardware

Qualquer ESP32 e um transcetor RS-485, de preferência de direção automática
(tipo MAX13487E): quatro fios, e nenhum pino de direção a comandar.

## Dois caminhos para o mesmo regulador

Este componente é o gémeo ESPHome do suporte EMEC da
[Ponte Modbus](https://github.com/Elwinmage/ha-usr-modbus-bridge): mesmo
protocolo, mesmas entidades. Só muda o sítio onde o código corre — no ESP, ou
numa integração do Home Assistant atrás de um conversor de RS-485 para
Ethernet.
