---
title: Host Agent
layout: default
parent: Infrastruttura
pole: infrastructure
nav_order: 1
permalink: /projets/host-agent/
lang: it
---

{% include retour.html %}

# Host Agent
{: .no_toc }

Lo stato dei server Linux e dei loro backup, in Home Assistant.
{: .fs-5 .fw-300 }

`ha-host-agent` · dominio `host_agent` · [repository GitHub](https://github.com/Elwinmage/ha-host-agent)

<img class="et-capture" src="{{ site.racine }}/assets/images/captures/host-agent.png" alt="La card Host Agent: dischi, file system, backup e salute di un server" width="560">

Card reale, dati dimostrativi.
{: .et-note-capture }

## I quattro pezzi

- Un **agente** Python su ogni macchina, che pubblica ciò che vede via MQTT.
- Un'**integrazione** che aggiunge una macchina a partire dal suo indirizzo e
  da un accesso SSH, vi installa l'agente, lo configura e lo aggiorna — con
  ripristino automatico se la nuova versione non si fa sentire.
- Una **card** dedicata, servita dall'integrazione.
- Un **blueprint** di avviso per qualsiasi problema segnalato da un agente.

## Che cosa viene riportato

| Ambito | Che cosa viene sorvegliato |
|:---|:---|
| Dischi | Salute SMART, temperature, autotest pianificati |
| File system | Punti di montaggio attesi, spazio, inode, passaggio in sola lettura |
| Backup | Vault dirvish, età dell'ultimo riuscito, coerenza |
| Attività | Freschezza di un file o report inviato da uno script (rsync, cron…) |
| Sistema | Temperatura, memoria, orologio, alimentazione di un Raspberry Pi |
| Archiviazione | RAID e ZFS: capacità, età dell'ultimo *scrub* |
| Servizi | Unità systemd che devono essere in esecuzione, aggiornamenti in attesa |
| Kernel | Errori del journal, con regole di esclusione create dalla card |
| Schede grafiche | Temperatura e memoria video, NVIDIA e AMD |

Un backup che fallisce in silenzio è il genere di guasto che si scopre troppo
tardi: è anzitutto per questo che il progetto esiste.

## Che cosa può fare Home Assistant sulla macchina

Volutamente poco. Le credenziali SSH servono solo all'installazione e non
vengono conservate. In seguito, Home Assistant dispone solo di un account
limitato, autorizzato a lanciare un unico comando che verifica ogni argomento:
può installare, riavviare o rimuovere l'agente, ma non ha né shell né accesso
in scrittura ai backup.
