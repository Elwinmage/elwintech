---
title: Window Airing
layout: default
parent: Casa
pole: maison
nav_order: 2
permalink: /projets/window-airing/
lang: pt
---

{% include retour.html %}

# Window Airing
{: .no_toc }

Vigia o arejamento divisão a divisão, e avisa quando corre mal.
{: .fs-5 .fw-300 }

`ha-window-airing` · domínio `window_airing` · [repositório GitHub](https://github.com/Elwinmage/ha-window-airing)

## O que faz

Uma entrada de configuração por divisão. A integração descobre sozinha os
contactos de janela, as sondas de temperatura e o ar condicionado da área, e
depois acompanha o arejamento em curso: diferença entre o interior e o
exterior, tendência da temperatura, memória do estado de uma janela de um
reinício para o outro, corte e retoma da climatização enquanto uma janela está
aberta.

Expõe entidades — a diferença, a média interior, e três sensores binários:
*arejamento útil*, *aberto à chuva*, *temperatura a subir* — e emite eventos
`window_airing_alert`, do tipo *airing*, *rain* ou *season*. Fica por aí.

## A notificação fica ao lado

O blueprint fornecido com o componente decide o resto: que destino `notify`,
e a que horas é melhor ficar calado. Mudar a política de notificação não exige
tocar na integração.

## Verão, inverno

| | Verão | Inverno |
|:---|:---|:---|
| Alerta de fecho | Diferença de temperatura e tendência | Apenas o tempo de abertura, por janela |
| Lembretes | Nenhum | De 10 em 10 min, 3 no máximo |
| Climatizadores desligados | Todos os que estão a funcionar | Os que sabem arrefecer |
| Horas de silêncio | Respeitadas | Ignoradas |

O modo inverno vem de uma entrada opcional «A casa», comum a todas as
divisões. A passagem de uma estação para a outra pode ser automática: para o
inverno quando o aquecimento funcionou tempo suficiente durante o dia, para o
verão após vários dias sem aquecer.

## Sem sonda exterior

Uma habitação sem sonda de temperatura exterior usa uma entidade `weather`
— Met.no, por exemplo — como fonte exterior.

## Que janela?

Um alerta diz respeito a uma divisão, mas é uma janela que é preciso ir
fechar. Além do evento, que desaparece depois de emitido, a integração guarda
a lista das janelas em causa como **estado**: todas as que estão abertas no
verão, apenas as que ultrapassaram o seu tempo no inverno. Um cartão pode
assim mostrar a janela certa, mesmo depois de recarregar a página.

## Na vista da casa

[House View]({{ '/projets/house-view/' | relative_url }}) lê esta lista: a
janela a fechar pisca a vermelho, sob um pictograma de janela aberta — uma
nuvem de chuva para uma janela aberta à chuva. Um clique no pictograma abre o
sensor da divisão, com os seus motivos e as suas temperaturas.

<img class="et-capture" src="{{ site.racine }}/assets/images/house-view/anim-aeration.webp" alt="Na vista 3D da casa, uma janela que ficou aberta pisca a vermelho sob um pictograma" width="440">

Estes alertas não são contados com os alarmes da casa: uma janela a fechar não
é nem uma fuga nem fumo.
