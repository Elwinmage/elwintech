---
title: Git Repo Monitor
layout: default
parent: Infrastruttura
pole: infrastructure
nav_order: 3
permalink: /projets/git-repo-monitor/
lang: it
---

{% include retour.html %}

# Git Repo Monitor
{: .no_toc }

Lo stato di tutti i propri repository git, su una dashboard.
{: .fs-5 .fw-300 }

`ha-git-repo-monitor` · [repository GitHub](https://github.com/Elwinmage/ha-git-repo-monitor)

<img class="et-capture" src="{{ site.racine }}/assets/images/git-repo-monitor/carte.png" alt="La card Git Repo Monitor: un repository espanso con i suoi workflow, la sua ultima release e le sue pull request" width="560">

## Perché

Quando si gestisce una ventina di repository, la dimenticanza classica non è
il guasto: è la modifica rimasta senza commit su una macchina, il ramo mai
inviato, o il workflow fallito che non si è visto passare.

## I due pezzi

- Un **demone** Python sulla macchina dove si trovano le copie di lavoro.
  Pubblica tutto via MQTT, con il rilevamento automatico di Home Assistant.
- Una **card** Lovelace, installata dal Marketplace.

## Che cosa mostra

| Origine | Dati |
|:---|:---|
| Repository locale | Ramo, commit da inviare o da recuperare, modifiche senza commit, ultimo tag, versione, copertura dei test |
| GitHub | Ultima esecuzione di ogni workflow, ultima release e commit successivi, pull request aperte, issue, stelle |
| Home Assistant | Installazioni attive, per i repository che contengono un'integrazione |

## Aggiornato quando qualcosa cambia

Nessuna interrogazione a ciclo continuo: una modifica in `.git` viene vista in
due secondi, un webhook di GitHub o il flusso di attività fa scattare il
resto, e dopo un *push* la card segue i workflow fino alla fine delle loro
esecuzioni. Dalla card si possono rilanciare i workflow falliti.
