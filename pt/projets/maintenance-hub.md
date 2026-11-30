---
title: Maintenance Hub
layout: default
parent: Manutenção
pole: entretien
nav_order: 1
permalink: /projets/maintenance-hub/
lang: pt
---

{% include retour.html %}

# Maintenance Hub
{: .no_toc }

As tarefas de manutenção da casa, por local e por equipamento.
{: .fs-5 .fw-300 }

`ha-maintenance-hub` · domínio `maintenance_hub` · [repositório GitHub](https://github.com/Elwinmage/ha-maintenance-hub)

<img class="et-capture" src="{{ site.racine }}/assets/images/captures/maintenance-hub.png" alt="O cartão Maintenance Hub: as tarefas agrupadas por equipamento, com o seu prazo" width="560">

Cartão real, dados de demonstração.
{: .et-note-capture }

## O princípio

Três níveis: um **local** a que cada um dá o nome que quer (casa principal,
segunda habitação, piscina), um **equipamento** — aparelho conhecido do Home
Assistant ou simples linha introduzida à mão —, e as suas **tarefas**, cada
uma com a sua frequência.

Uma tarefa é deslizante — «de duas em duas semanas desde a última vez» — ou
sazonal — «todos os anos a 15 de outubro»: a invernagem ou a manutenção da
caldeira não se fazem de 90 em 90 dias. As que decorrem de uma obrigação legal
são assinaladas como tal.

## No Home Assistant

- **Um sensor por tarefa**, cujo estado é o prazo: basta um simples gatilho
  horário para automatizar a partir dele.
- **Uma lista de tarefas por local**, com o que aí vem em breve; assinalar
  uma linha regista a manutenção.
- **Um cartão**, servido pela integração, que mostra o estado de cada tarefa
  e permite validá-la, mudar o seu intervalo ou silenciar os seus lembretes.
  Mostra também as tarefas do aquário: uma só vista para tudo o que há a fazer.

Três serviços — `reset`, `set_frequency`, `set_notify` — tratam do resto:
validar uma manutenção a partir de uma etiqueta NFC colada na bomba, por
exemplo.

## Catálogo

Uns quarenta tipos de equipamento e mais de uma centena de tarefas prontas a
usar — bomba de piscina, eletrolisador, bomba de calor, caldeira,
climatizador, detetores de fumo, rega — vêm do catálogo
[`reeftech-catalog`]({{ '/projets/catalogues/' | relative_url }}),
descarregado e mantido atualizado pela integração.

{% include galerie.html dossier="catalogues" taille="petite" images="reeftech/pompe-de-brassage.webp|Bomba;reeftech/chauffage.webp|Aquecedor;reeftech/sterilisateur-uv.webp|Esterilizador UV;reeftech/ecumeur.webp|Escumador" %}

## Código partilhado

A renderização é partilhada com o cartão do aquário através do módulo
`ha-maintenance-ui`: uma correção de apresentação beneficia ambos.
