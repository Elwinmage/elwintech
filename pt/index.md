---
title: Início
layout: default
nav_order: 1
permalink: /
lang: pt
---

{% include selecteur-langue.html %}

# ElwinTech
{: .no_toc }

Um conjunto de projetos open source que fazem caber uma casa inteira no Home
Assistant: o edifício, a água, o aquário, a manutenção e as máquinas que fazem
funcionar o resto. Cada projeto instala-se sozinho; foram pensados para
funcionar em conjunto.
{: .fs-5 .fw-300 }

<img class="et-vitrine" src="{{ site.racine }}/assets/images/house-view/vitrine.jpg" alt="Uma casa e o seu terreno em vista 3D no Home Assistant">

[Percorrer as secções](#les-poles){: .btn .btn-primary .mr-2 }
[Ver no GitHub](https://github.com/Elwinmage){: .btn }

---

## As secções
{: #les-poles }

{% include cartes-poles.html %}

**ReefTech** é a mais antiga destas secções, e a mais documentada: é dela que
vêm as peças reutilizadas em todas as outras. A sua documentação detalhada
continua no [site ReefTech](https://elwinmage.github.io/reeftank/pt.html).

---

## O que é comum a todos os projetos

### Primeiro o local

Um aparelho que fala em local é comandado em local. Quando o fabricante não
deixa escolha, usa-se a sua cloud e isso é dito claramente; quando o seu
firmware pode ser substituído, é substituído.

### O mecanismo de um lado, a política do outro

Uma integração contém a lógica e emite eventos. Um blueprint decide quem é
avisado, quando, e a que horas é melhor ficar calado. Nada é notificado com
regras fixas no código: os hábitos de cada um não têm de ser recompilados.

### Os dados fora do código

Equipamentos, espécies, árvores, modelos de aspersores: tudo isto vive em
[catálogos partilhados]({{ '/poles/catalogues/' | relative_url }}) que as
integrações descarregam. Acrescentar um equipamento não exige uma nova versão
de um cartão.

### Os cartões não vão à Internet

Os cartões Lovelace não fazem nenhuma chamada de rede para o exterior: tudo o
que mostram é-lhes servido pela integração. Um painel continua a poder ser
mostrado sem acesso à Internet.

---

## Instalação

Desde o Home Assistant 2026.11, o HACS faz parte do Home Assistant com o nome
de **Marketplace** (*Definições > Marketplace*). Num Home Assistant mais
antigo, os mesmos passos funcionam no HACS.

Os projetos marcados *Marketplace* nas tabelas estão no catálogo predefinido:
instalam-se com uma simples pesquisa. Os outros acrescentam-se como
repositório personalizado, com o endereço GitHub indicado na sua página.

---

## Estados dos projetos

| Marca | O que significa |
|:---|:---|
| ✅ publicado | Usado em minha casa todos os dias e versionado, seja qual for o número de versão |
| 🚧 em desenvolvimento | O código existe, mas ainda não está em serviço |
| 💡 em estudo | A necessidade está definida, ainda sem código publicável |

Esta legenda fala dos **projetos**. Dentro de cada projeto, a compatibilidade
dos **aparelhos** segue a outra legenda, a dos repositórios: ✅ suportado,
🚧 em curso, 🧪 não testado, ❌ ainda não suportado.

---

## Contacto

Um problema, uma ideia, um aparelho a fazer reconhecer: abra uma *issue* no
repositório em causa. A ligação está na página do projeto.
