---
title: Pompe à chaleur Hayward
layout: default
parent: Eau extérieure
pole: eau
nav_order: 3
permalink: /projets/hayward/
lang: fr
---

{% include retour.html %}

# Pompe à chaleur Hayward
{: .no_toc }

La pompe à chaleur de la piscine comme une entité `climate`, sans cloud ni
passerelle.
{: .fs-5 .fw-300 }

`ha-esphome-hayward` · composant externe ESPHome · [dépôt GitHub](https://github.com/Elwinmage/ha-esphome-hayward)

## Ce que ça fait

Un ESP32 prend sur le bus RS-485 la place du module Wi-Fi d'une pompe à chaleur
*inverter* **Hayward / Silverline**. Il lit tout ce que la pompe diffuse et
expose une entité `climate` complète — marche et arrêt, chauffage,
refroidissement ou automatique, température de consigne — avec ses capteurs.

| Entité | Ce qu'elle donne |
|:---|:---|
| Pompe à chaleur | Marche, mode, consigne, température de l'eau, action en cours |
| Eau | Température à l'entrée et à la sortie |
| Air | Température ambiante et température de refoulement |
| Compresseur | Courant |
| Ventilateur | Vitesse |

## Pour quelles pompes

Les modèles récents à écran tactile, dont le module Wi-Fi parle un protocole
tramé comme du Modbus à 9600 bauds. Les anciens contrôleurs à un seul fil,
PC1000 et PC1001, ne sont pas concernés.

## Comment ça parle

Sur ce bus, c'est la carte de la pompe qui est maître : elle diffuse ses
mesures une fois par seconde et interroge chaque périphérique. Le composant
répond à la place du module Wi-Fi, avec la bonne identité et un léger délai —
la carte garde la ligne quelques dizaines de millisecondes après sa question,
et une réponse immédiate serait écrasée.

Pour changer un réglage, il lève un drapeau dans sa réponse ; la carte vient
alors relire le bloc modifié et applique le changement.

## Matériel

N'importe quel ESP32 et un émetteur-récepteur RS-485, de préférence à
direction automatique (type MAX13487E), alimenté en 3,3 V. La masse commune
entre l'ESP, le module et le bus est obligatoire.

## Avec un convertisseur réseau

Le [Pont Modbus](https://github.com/Elwinmage/ha-usr-modbus-bridge) pilote la
même pompe à chaleur à travers un convertisseur RS-485 vers Ethernet et une
intégration Home Assistant, aux côtés de la pompe de filtration.
