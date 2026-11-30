---
title: House View
layout: default
parent: Casa
pole: maison
nav_order: 1
permalink: /projets/house-view/
lang: pt
---

{% include retour.html %}

# House View
{: .no_toc }

Uma vista 3D viva da casa e do seu terreno, num painel do Home Assistant.
{: .fs-5 .fw-300 }

`ha-house-view-component` · [repositório GitHub](https://github.com/Elwinmage/ha-house-view-component) · presente no Marketplace

<img class="et-vitrine" src="{{ site.racine }}/assets/images/house-view/vitrine.jpg" alt="Uma casa e o seu terreno em vista 3D: terraço, piscina, lago, vedações e rega em curso">

<details open markdown="block">
  <summary>Nesta página</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

## A ideia

As plantas interativas existentes assentam em imagens e máscaras: a cada
alteração, é preciso refazer o recorte. Aqui, a cena é reconstruída a partir
de uma planta e de dados públicos, e depois desenhada em 3D pelo cartão. Mover
uma luz ou acrescentar uma divisão é uma alteração de configuração, não um
trabalho de retoque de imagem.

## O que se vê

- **O edifício**, em vários níveis, com as suas divisões ligadas às áreas do
  Home Assistant: um clique numa divisão abre a sua vista.
- **O terreno**, obtido automaticamente a partir de dados públicos de
  altimetria e de cadastro, com as vedações traçadas lado a lado (rede,
  paliçada, muro, capeamento) e os anexos ajustados em altura.
- **As luzes**, no seu lugar na divisão, com a sua cor real.
- **O tempo e a estação**: chuva orientada pelo vento, neve, intensidade
  luminosa, árvores que florescem, se cobrem e depois perdem as folhas.
- **As entidades**, pousadas onde se quiser — marca ou ícone, etiqueta no
  chão ou na parede.
- **Os alarmes**, detetados por si — fumo, gás, fuga de água, intrusão: a
  divisão em causa mostra um sino vermelho.
- **As janelas a fechar**, com
  [Window Airing]({{ '/projets/window-airing/' | relative_url }}): a que
  ficou aberta demasiado tempo pisca a vermelho, sob um pictograma.
- **Um aquário**, o do [ReefTank]({{ '/poles/aquarium/' | relative_url }}),
  mostrado em direto num retângulo do tamanho do tanque.

{% include galerie.html dossier="house-view" images="vue-generale.jpg|A vista geral, com os sensores pousados no edifício;coupe.jpg|O rés-do-chão em corte: cada divisão é uma área;hiver.jpg|Pré-visualização forçada: inverno, neve;soiree.jpg|À noite: estores descidos, luzes com a sua cor;alarmes.jpg|Um alarme disparado, assinalado na casa" %}

## O que se mexe

Estores, portas, janelas, portões de garagem, um aspirador que percorre as
divisões, um robô de piscina, rega gota a gota e aspersores rotativos, um lago
com os seus peixes e a sua cascata.

{% include galerie.html dossier="house-view" images="anim-saisons.webp|Uma árvore ao longo das estações;anim-fenetres.webp|Janelas a abrir;anim-volets.webp|Estores de enrolar;anim-aeration.webp|Uma janela a fechar, assinalada pelo Window Airing;anim-arrosage.webp|Aspersores: setor regado e jato animado;aspirateur.jpg|O aspirador: divisão em curso e progresso;etang.jpg|Um lago, a sua ilha e as suas carpas" %}

## Fontes da planta

Quatro entradas possíveis, nenhuma obrigatória:

| Fonte | Utilização |
|:---|:---|
| Sweet Home 3D | Uma planta existente, importada tal como está |
| Editor integrado | Desenhar divisões retangulares diretamente no cartão |
| IFC | Exportação de um programa de modelação de edifícios |
| SVG | Uma planta vetorial, ou as divisões levantadas por um robô aspirador |

<img class="et-capture" src="{{ site.racine }}/assets/images/house-view/plan-simple.jpg" alt="O editor de planta simples: divisões retangulares desenhadas no cartão" width="640">

## Desempenho

A cena é regulável: qualidade aligeirada durante os movimentos de câmara,
sombras a pedido, cena guardada em reserva quando se muda de painel. O
suficiente para se manter fluida num hardware pequeno como um Raspberry Pi.

## Demonstração

Com a integração é fornecida uma vista de demonstração, com uma casa e um
terreno fictícios. Fica oculta por omissão na instalação.

[Vídeo de apresentação](https://youtu.be/MyXz5AVbtJI){: .btn }

## Catálogo

As árvores — até quatro representações por espécie, uma por estação —, as
vedações, os objetos e os peixes de lago vêm do catálogo
[`house-catalog`]({{ '/projets/catalogues/' | relative_url }}).
