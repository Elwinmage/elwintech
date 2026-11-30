---
title: Bomba de calor Hayward
layout: default
parent: Água exterior
pole: eau
nav_order: 3
permalink: /projets/hayward/
lang: pt
---

{% include retour.html %}

# Bomba de calor Hayward
{: .no_toc }

A bomba de calor da piscina como uma entidade `climate`, sem cloud nem
gateway.
{: .fs-5 .fw-300 }

`ha-esphome-hayward` · componente externo ESPHome · [repositório GitHub](https://github.com/Elwinmage/ha-esphome-hayward)

## O que faz

Um ESP32 ocupa no barramento RS-485 o lugar do módulo Wi-Fi de uma bomba de
calor *inverter* **Hayward / Silverline**. Lê tudo o que a bomba difunde e
expõe uma entidade `climate` completa — ligar e desligar, aquecimento,
arrefecimento ou automático, temperatura de referência — com os seus sensores.

| Entidade | O que fornece |
|:---|:---|
| Bomba de calor | Funcionamento, modo, referência, temperatura da água, ação em curso |
| Água | Temperatura à entrada e à saída |
| Ar | Temperatura ambiente e temperatura de descarga |
| Compressor | Corrente |
| Ventilador | Velocidade |

## Para que bombas

Os modelos recentes com ecrã tátil, cujo módulo Wi-Fi fala um protocolo com
tramas do tipo Modbus a 9600 bauds. Os antigos controladores de um só fio,
PC1000 e PC1001, não estão abrangidos.

## Como fala

Neste barramento, o mestre é a placa da bomba: difunde as suas medições uma
vez por segundo e interroga cada periférico. O componente responde no lugar do
módulo Wi-Fi, com a identidade certa e um ligeiro atraso — a placa mantém a
linha durante algumas dezenas de milissegundos depois da sua pergunta, e uma
resposta imediata seria esmagada.

Para mudar uma regulação, levanta uma bandeira na sua resposta; a placa vem
então reler o bloco modificado e aplica a alteração.

## Hardware

Qualquer ESP32 e um transcetor RS-485, de preferência de direção automática
(tipo MAX13487E), alimentado a 3,3 V. A massa comum entre o ESP, o módulo e o
barramento é obrigatória.

## Com um conversor de rede

A [Ponte Modbus](https://github.com/Elwinmage/ha-usr-modbus-bridge) comanda a
mesma bomba de calor através de um conversor de RS-485 para Ethernet e de uma
integração do Home Assistant, ao lado da bomba de filtração.
