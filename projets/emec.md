---
title: EMEC pH / Redox
layout: default
parent: Eau extérieure
pole: eau
nav_order: 2
permalink: /projets/emec/
lang: fr
---

{% include retour.html %}

# EMEC pH / Redox
{: .no_toc }

Le régulateur de pH et de Redox de la piscine, lu et réglé depuis Home
Assistant, sans cloud ni passerelle.
{: .fs-5 .fw-300 }

`ha-esphome-emec` · composant externe ESPHome · [dépôt GitHub](https://github.com/Elwinmage/ha-esphome-emec)

Validé sur un régulateur simulé, pas encore sur un vrai WDPHRH depuis un
ESP32 : vérifiez d'abord les lectures avant de vous fier aux écritures.
{: .note }

## Ce que ça fait

Un ESP32 se branche sur le bus RS-485 du régulateur **EMEC WDPHRH**, comme le
fait la passerelle BT ETH du fabricant, et peut cohabiter avec elle. Il lit le
pH et le Redox en direct, les alarmes et tous les réglages, et expose ce qui
se règle — consignes, pourcentages de dosage, modes de fonctionnement, alarmes,
débit, entrées numériques — comme des entités ESPHome ordinaires.

## Comment ça parle

Le WDPHRH ne parle pas Modbus, mais un protocole ASCII de la famille ERMES dont
l'ESP est le maître :

- un **battement toutes les 500 ms**, sans lequel le régulateur cesse de
  répondre ;
- un **cycle de lecture** à chaque intervalle de mise à jour, qui ne publie que
  ce qui a changé ;
- une **écriture en trois temps** : relire le groupe, changer un champ,
  réécrire le groupe entier, puis relire. L'entité n'affiche la nouvelle valeur
  qu'une fois acquittée : une écriture refusée ne laisse pas de valeur fausse
  dans Home Assistant.

## Les lectures aberrantes

Une sonde ou un long câble renvoie parfois une valeur absurde pendant une ou
deux lectures. Le pH et le Redox sont comparés à la dernière lecture normale :
un pic isolé est ignoré, et un écart qui dure lève une alarme au lieu de
fausser les courbes.

## Matériel

N'importe quel ESP32 et un émetteur-récepteur RS-485, de préférence à
direction automatique (type MAX13487E) : quatre fils, et aucune broche de
direction à piloter.

## Deux chemins pour le même régulateur

Ce composant est le jumeau ESPHome de la prise en charge EMEC du
[Pont Modbus](https://github.com/Elwinmage/ha-usr-modbus-bridge) : même
protocole, mêmes entités. Seul change l'endroit où tourne le code — sur l'ESP,
ou dans une intégration Home Assistant derrière un convertisseur RS-485 vers
Ethernet.
