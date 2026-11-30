---
title: Os catálogos
layout: default
parent: Catálogos partilhados
pole: catalogues
nav_order: 1
permalink: /projets/catalogues/
lang: pt
---

{% include retour.html %}

# Os catálogos
{: .no_toc }

Três repositórios de dados, e o editor que permite contribuir para eles.
{: .fs-5 .fw-300 }

<details open markdown="block">
  <summary>Nesta página</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

## `reeftech-catalog`

Consumido por várias integrações, tanto do aquário como da casa:

- **equipment** — os equipamentos não conectados: imagem, tarefas de
  manutenção habituais, ligação a uma tomada comandada.
- **supplement** — os suplementos de dosagem, para não ter de lançar uma
  versão do cartão a cada novo produto.
- **parameter** — os parâmetros da água, químicos e físicos, com a sua
  unidade, a sua categoria e a sua faixa de referência.

{% include galerie.html dossier="catalogues/reeftech" taille="petite" images="pompe-de-brassage.webp|Bomba de circulação;eclairage.webp|Iluminação;ecumeur.webp|Escumador;sterilisateur-uv.webp|Esterilizador UV;chauffage.webp|Aquecedor;supplement-ca.webp|Cálcio;supplement-essential.webp|Oligoelementos;supplement-aragonite.webp|Aragonite" %}

## `reeftank-catalog`

As fichas de espécies — peixes, invertebrados, plantas — usadas pela vista do
aquário: nome, necessidades, imagens, e uma animação de natação construída a
partir de uma simples fotografia.

{% include galerie.html dossier="catalogues/reeftank" taille="petite" images="chirurgien-poudre-bleu.webp|Cirurgião-azul;poisson-clown.webp|Peixe-palhaço;combattant.webp|Combatente;apistogramma.webp|Apistogramma;etoile-de-sable.webp|Estrela-da-areia;crevette.webp|Camarão;anubias.webp|Anubias;bucephalandra.webp|Bucephalandra;anim-poisson-clown.webp|Animação de natação" %}

## `house-catalog`

O que a vista da casa desenha: as árvores, os objetos, os peixes de lago, os
revestimentos de caminhos e terraços, os tipos de vedações, os modelos de
aspersores.

As fichas contêm **apenas dados**: nem modelo 3D, nem textura. Uma árvore são
alguns números e algumas cores por estação; um objeto, uma lista de caixas,
cilindros e esferas. O cartão desenha-os ele próprio, no seu estilo, e uma
secção inteira pesa uns poucos kilobytes.

{% include galerie.html dossier="catalogues/house" taille="petite" images="pommier.webp|Macieira, quatro estações;cerisier-du-japon.webp|Cerejeira-do-japão;chene.webp|Carvalho;koi.webp|Carpas koi;chaise.webp|Cadeira" %}

## O editor

`catalog-editor` · domínio `catalog_editor` · [repositório GitHub](https://github.com/Elwinmage/catalog-editor)

Um cartão do Home Assistant para acrescentar ou corrigir uma ficha: escolhe-se
o catálogo, e ele propõe os campos adequados, imagem incluída.

{% include galerie.html dossier="catalogues" taille="large" images="editeur-accueil.png|Escolher um catálogo, procurar uma ficha, criar uma;editeur-photo.png|Basta uma fotografia de perfil sobre fundo liso para a animação;editeur-apercus.png|A animação, experimentada sobre vários fundos;editeur-pr.png|Propor ao catálogo, e acompanhar as suas pull requests" %}

Uma ficha guardada é escrita numa camada local, comum a todas as integrações
que leem o catálogo: serve de imediato, sem esperar por uma publicação.
Propô-la ao catálogo público — uma *pull request*, após uma autenticação no
GitHub — vem a mais.

## Os projetos

{% include liste-projets.html pole="catalogues" %}
