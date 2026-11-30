---
title: Manutenção
layout: default
nav_order: 40
has_children: true
permalink: /poles/entretien/
lang: pt
---

{% include retour.html %}

# Manutenção
{: .no_toc }

As tarefas recorrentes da casa: filtros do ar condicionado, manutenção da
caldeira, cartuchos, juntas, esvaziamentos.
{: .fs-5 .fw-300 }

O Home Assistant sabe dizer muito bem o que um aparelho está a fazer neste
momento. Não sabe dizer que um filtro tem 400 horas e que devia ter sido
trocado há três semanas. É isso que esta secção faz, retomada da manutenção do
aquário e alargada ao resto da casa: uma hierarquia
*local > equipamento > tarefa*, frequências que podem ser sazonais, e um
lembrete quando o prazo passa.

<img class="et-capture" src="{{ site.racine }}/assets/images/captures/maintenance-hub.png" alt="O cartão Maintenance Hub: as tarefas agrupadas por equipamento, com o seu prazo" width="560">

Cartão real, dados de demonstração.
{: .et-note-capture }

## Os projetos

{% include liste-projets.html pole="entretien" %}
