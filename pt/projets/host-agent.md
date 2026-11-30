---
title: Host Agent
layout: default
parent: Infraestrutura
pole: infrastructure
nav_order: 1
permalink: /projets/host-agent/
lang: pt
---

{% include retour.html %}

# Host Agent
{: .no_toc }

O estado dos servidores Linux e das suas cópias de segurança, no Home
Assistant.
{: .fs-5 .fw-300 }

`ha-host-agent` · domínio `host_agent` · [repositório GitHub](https://github.com/Elwinmage/ha-host-agent)

<img class="et-capture" src="{{ site.racine }}/assets/images/captures/host-agent.png" alt="O cartão Host Agent: discos, sistemas de ficheiros, cópias de segurança e saúde de um servidor" width="560">

Cartão real, dados de demonstração.
{: .et-note-capture }

## As quatro peças

- Um **agente** Python em cada máquina, que publica o que vê por MQTT.
- Uma **integração** que acrescenta uma máquina a partir do seu endereço e de
  um acesso SSH, instala nela o agente, configura-o e atualiza-o — com recuo
  automático se a nova versão não der sinal.
- Um **cartão** dedicado, servido pela integração.
- Um **blueprint** de alerta para qualquer problema assinalado por um agente.

## O que é reportado

| Domínio | O que é vigiado |
|:---|:---|
| Discos | Saúde SMART, temperaturas, autotestes agendados |
| Sistemas de ficheiros | Pontos de montagem esperados, espaço, inodes, passagem a só de leitura |
| Cópias de segurança | Cofres dirvish, idade da última bem-sucedida, coerência |
| Tarefas | Frescura de um ficheiro ou relatório enviado por um script (rsync, cron…) |
| Sistema | Temperatura, memória, relógio, alimentação de um Raspberry Pi |
| Armazenamento | RAID e ZFS: capacidade, idade do último *scrub* |
| Serviços | Unidades systemd que têm de estar a correr, atualizações pendentes |
| Núcleo | Erros do registo, com regras de exclusão criadas a partir do cartão |
| Placas gráficas | Temperatura e memória de vídeo, NVIDIA e AMD |

Uma cópia de segurança que falha em silêncio é o género de avaria que se
descobre tarde demais: é antes de mais por ela que o projeto existe.

## O que o Home Assistant pode fazer na máquina

Deliberadamente pouco. As credenciais SSH só servem para a instalação e não
são guardadas. Depois disso, o Home Assistant dispõe apenas de uma conta
restrita, autorizada a lançar um único comando que verifica cada argumento:
pode instalar, reiniciar ou remover o agente, mas não tem nem shell nem acesso
de escrita às cópias de segurança.
