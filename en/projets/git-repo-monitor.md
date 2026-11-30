---
title: Git Repo Monitor
layout: default
parent: Infrastructure
pole: infrastructure
nav_order: 3
permalink: /projets/git-repo-monitor/
lang: en
---

{% include retour.html %}

# Git Repo Monitor
{: .no_toc }

The state of all your git repositories, on a dashboard.
{: .fs-5 .fw-300 }

`ha-git-repo-monitor` · [GitHub repository](https://github.com/Elwinmage/ha-git-repo-monitor)

<img class="et-capture" src="{{ site.racine }}/assets/images/git-repo-monitor/carte.png" alt="The Git Repo Monitor card: an unfolded repository with its workflows, its latest release and its pull requests" width="560">

## Why

When you look after some twenty repositories, the classic slip is not the
outage: it is the change left uncommitted on a machine, the branch never
pushed, or the failed workflow you did not see go by.

## The two pieces

- A Python **daemon** on the machine where the working copies are. It
  publishes everything over MQTT, with Home Assistant auto-discovery.
- A Lovelace **card**, installed through the Marketplace.

## What it shows

| Origin | Data |
|:---|:---|
| Local repository | Branch, commits to push or to pull, uncommitted changes, latest tag, version, test coverage |
| GitHub | Latest run of each workflow, latest release and commits since, open pull requests, issues, stars |
| Home Assistant | Active installations, for repositories that contain an integration |

## Refreshed when something changes

No polling loop: a change in `.git` is seen within two seconds, a GitHub
webhook or the activity feed triggers the rest, and after a *push* the card
follows the workflows until their runs are over. From the card, failed
workflows can be run again.
