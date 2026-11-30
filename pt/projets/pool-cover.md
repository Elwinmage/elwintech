---
title: Pool Cover
layout: default
parent: Água exterior
pole: eau
nav_order: 1
permalink: /projets/pool-cover/
lang: pt
---

{% include retour.html %}

# Pool Cover
{: .no_toc }

Saber se a cobertura da piscina está estendida, com a câmara, sem instalar um
único sensor.
{: .fs-5 .fw-300 }

`ha-pool-cover-component` · domínio `pool_cover` · [repositório GitHub](https://github.com/Elwinmage/ha-pool-cover-component)

## O que faz

Um `binary_sensor`: a cobertura está sobre a água, ou está arrumada. A
integração tira uma imagem da câmara que já vigia a piscina e decide pela cor
da superfície da água, nada mais.

## Como é tomada a decisão

Cada píxel da zona da piscina é comparado com duas cores de referência
aprendidas na calibração — a água nua e a cobertura. A comparação faz-se sobre
a tonalidade, independentemente da luminosidade: as mesmas referências servem
de dia e de noite, sob o projetor da câmara.

Um píxel que não se parece nem com uma nem com outra — uma folha, espuma, um
reflexo do céu — não vota. Se houver demasiados, a integração responde
*desconhecido* em vez de adivinhar.

O enrolador não é uma referência: está sobre rodas e pode sair do
enquadramento. Só a água vota.

## Calibrar com um clique

A zona da piscina é delimitada num cartão dedicado, e depois basta um clique
na cobertura. O clique traz a sua própria resposta: se cair dentro da zona da
piscina, a cobertura está sobre a água; caso contrário está arrumada, e as
duas referências são aprendidas de uma só vez.

Nada é próprio de uma cor de lona. Um estore de lâminas branco distingue-se da
água pelo menos tão bem como uma lona de bolhas azul.

## Cadência

Por omissão, uma verificação de cinco em cinco minutos de dia e de meia em
meia hora de noite: uma lona quase nunca se mexe de noite. Se a câmara tiver
um projetor, este é ligado durante a captação e depois desligado — incluindo
quando a captura falha.
