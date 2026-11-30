---
title: Catálogos partilhados
layout: default
nav_order: 60
has_children: true
permalink: /poles/catalogues/
lang: pt
---

{% include retour.html %}

# Catálogos partilhados
{: .no_toc }

Os dados que vários projetos partilham, mantidos à parte do código.
{: .fs-5 .fw-300 }

Um catálogo é um repositório git de fichas: uma pasta por elemento, com as
suas imagens. As integrações descarregam-no e guardam-no em cache; os cartões
nunca o vão buscar por si. Consequência útil: acrescentar um equipamento, uma
espécie ou um modelo de aspersor não exige lançar uma nova versão de um cartão
ou de uma integração.

{% include galerie.html dossier="catalogues" taille="petite" images="reeftech/ecumeur.webp|Escumador;reeftech/eclairage.webp|Iluminação;reeftech/supplement-aragonite.webp|Suplemento;reeftank/poisson-clown.webp|Peixe-palhaço;reeftank/etoile-de-sable.webp|Estrela-da-areia;reeftank/anubias.webp|Anubias;house/cerisier-du-japon.webp|Cerejeira-do-japão;house/koi.webp|Carpas koi" %}

Cada integração lê também uma pasta local, comum a todas: o que um utilizador
acrescenta em sua casa não tem de passar pelo repositório público.

## Os catálogos

{% include liste-projets.html pole="catalogues" %}
