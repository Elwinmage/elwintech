---
title: Git Repo Monitor
layout: default
parent: Infraestrutura
pole: infrastructure
nav_order: 3
permalink: /projets/git-repo-monitor/
lang: pt
---

{% include retour.html %}

# Git Repo Monitor
{: .no_toc }

O estado de todos os seus repositórios git, num painel.
{: .fs-5 .fw-300 }

`ha-git-repo-monitor` · [repositório GitHub](https://github.com/Elwinmage/ha-git-repo-monitor)

<img class="et-capture" src="{{ site.racine }}/assets/images/git-repo-monitor/carte.png" alt="O cartão Git Repo Monitor: um repositório expandido com os seus workflows, a sua última release e as suas pull requests" width="560">

## Porquê

Quando se mantém uma vintena de repositórios, o esquecimento clássico não é a
avaria: é a alteração que ficou por confirmar numa máquina, o ramo nunca
enviado, ou o workflow falhado que não se viu passar.

## As duas peças

- Um **daemon** Python na máquina onde estão as cópias de trabalho. Publica
  tudo por MQTT, com a descoberta automática do Home Assistant.
- Um **cartão** Lovelace, instalado pelo Marketplace.

## O que mostra

| Origem | Dados |
|:---|:---|
| Repositório local | Ramo, commits por enviar ou por obter, alterações por confirmar, última etiqueta, versão, cobertura de testes |
| GitHub | Última execução de cada workflow, última release e commits desde então, pull requests abertas, issues, estrelas |
| Home Assistant | Instalações ativas, para os repositórios que contêm uma integração |

## Atualizado quando algo muda

Sem interrogações em ciclo: uma alteração em `.git` é vista em dois segundos,
um webhook do GitHub ou o fluxo de atividade desencadeia o resto, e depois de
um *push* o cartão acompanha os workflows até ao fim das suas execuções. A
partir do cartão, podem relançar-se os workflows falhados.
