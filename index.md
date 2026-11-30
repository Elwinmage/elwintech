---
title: Accueil
layout: default
nav_order: 1
permalink: /
lang: fr
---

{% include selecteur-langue.html %}

# ElwinTech
{: .no_toc }

Un ensemble de projets open source qui font tenir une maison dans Home
Assistant : le bâtiment, l'eau, l'aquarium, l'entretien et les machines qui
font tourner le reste. Chaque projet s'installe seul ; ils sont conçus pour
fonctionner ensemble.
{: .fs-5 .fw-300 }

<img class="et-vitrine" src="{{ '/assets/images/house-view/vitrine.jpg' | relative_url }}" alt="Une maison et son terrain en vue 3D dans Home Assistant">

[Parcourir les pôles](#les-poles){: .btn .btn-primary .mr-2 }
[Voir sur GitHub](https://github.com/Elwinmage){: .btn }

---

## Les pôles
{: #les-poles }

{% include cartes-poles.html %}

**ReefTech** est le plus ancien de ces pôles, et le plus documenté : c'est de
lui que viennent les briques réutilisées partout ailleurs. Sa documentation
détaillée vit encore sur [le site ReefTech](https://elwinmage.github.io/reeftank/fr.html).

---

## Ce qui est commun à tous les projets

### Local d'abord

Un appareil qui parle en local est piloté en local. Quand le fabricant ne
laisse pas le choix, son cloud est utilisé et c'est dit clairement ; quand son
firmware peut être remplacé, il l'est.

### Le mécanisme d'un côté, la politique de l'autre

Une intégration porte la logique et émet des événements. Un blueprint décide
qui est prévenu, quand, et à quelle heure il vaut mieux se taire. Rien n'est
notifié en dur dans le code : les habitudes de chacun n'ont pas à être
recompilées.

### Les données hors du code

Équipements, espèces, arbres, modèles d'arroseurs : tout cela vit dans des
[catalogues partagés]({{ '/poles/catalogues/' | relative_url }}) que les
intégrations téléchargent. Ajouter un équipement ne demande pas une nouvelle
version d'une carte.

### Les cartes ne vont pas sur Internet

Les cartes Lovelace ne font aucun appel réseau sortant : tout ce qu'elles
affichent leur est servi par l'intégration. Un tableau de bord reste
affichable sans accès à Internet.

---

## Installation

Depuis Home Assistant 2026.11, HACS fait partie de Home Assistant sous le nom
de **Marketplace** (*Paramètres > Marketplace*). Sur un Home Assistant plus
ancien, les mêmes étapes fonctionnent dans HACS.

Les projets marqués *Marketplace* dans les tableaux sont dans le catalogue par
défaut : ils s'installent par une simple recherche. Les autres s'ajoutent comme
dépôt personnalisé, avec l'adresse GitHub indiquée sur leur page.

---

## États des projets

| Pastille | Ce que ça veut dire |
|:---|:---|
| ✅ publié | Utilisé chez moi tous les jours et versionné, quel que soit son numéro de version |
| 🚧 en développement | Le code existe, mais il n'est pas encore en service |
| 💡 à l'étude | Le besoin est posé, pas encore de code publiable |

Cette légende parle des **projets**. À l'intérieur de chaque projet, la
compatibilité des **appareils** suit l'autre légende, celle des dépôts :
✅ supporté, 🚧 en cours, 🧪 non testé, ❌ pas encore supporté.

---

## Contact

Un problème, une idée, un appareil à faire reconnaître : ouvrez une *issue*
sur le dépôt concerné. Le lien se trouve sur la page du projet.
