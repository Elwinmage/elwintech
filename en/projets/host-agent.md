---
title: Host Agent
layout: default
parent: Infrastructure
pole: infrastructure
nav_order: 1
permalink: /projets/host-agent/
lang: en
---

{% include retour.html %}

# Host Agent
{: .no_toc }

The state of Linux servers and their backups, in Home Assistant.
{: .fs-5 .fw-300 }

`ha-host-agent` · domain `host_agent` · [GitHub repository](https://github.com/Elwinmage/ha-host-agent)

<img class="et-capture" src="{{ site.racine }}/assets/images/captures/host-agent.png" alt="The Host Agent card: disks, file systems, backups and health of a server" width="560">

Real card, demonstration data.
{: .et-note-capture }

## The four pieces

- A Python **agent** on each machine, which publishes what it sees over MQTT.
- An **integration** that adds a machine from its address and an SSH access,
  installs the agent on it, configures it and updates it — with automatic
  rollback if the new version does not report back.
- A dedicated **card**, served by the integration.
- An alert **blueprint** for any problem reported by an agent.

## What is reported

| Domain | What is monitored |
|:---|:---|
| Disks | SMART health, temperatures, scheduled self-tests |
| File systems | Expected mount points, space, inodes, switch to read-only |
| Backups | dirvish vaults, age of the last successful one, consistency |
| Tasks | Freshness of a file or report pushed by a script (rsync, cron…) |
| System | Temperature, memory, clock, power supply of a Raspberry Pi |
| Storage | RAID and ZFS: capacity, age of the last *scrub* |
| Services | systemd units that must be running, pending updates |
| Kernel | Log errors, with exclusion rules created from the card |
| Graphics cards | Temperature and video memory, NVIDIA and AMD |

A backup that fails silently is the kind of failure you discover too late:
the project exists for it first.

## What Home Assistant can do on the machine

Deliberately little. The SSH credentials are only used for installation and
are not kept. After that, Home Assistant only has a restricted account,
allowed to run a single command that checks every argument: it can install,
restart or remove the agent, but has neither a shell nor write access to the
backups.
