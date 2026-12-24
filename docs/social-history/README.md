<meta name="robots" content="noindex">

# Histórico de edições nos perfis

Registro de cada edição feita nos perfis descritos em [`../perfis.md`](../perfis.md), com o texto de antes e o de depois, para que qualquer mudança possa ser desfeita.

- [`perfis.md`](../perfis.md) descreve o estado atual de cada perfil, como atualizá-lo e traz um histórico de uma linha por mudança.
- Esta pasta guarda os textos completos: o que estava no portal antes, o que mudou e o que ficou.

> **O repositório é público.** Valem as mesmas restrições de [`perfis.md`](../perfis.md): registre só os textos das seções do perfil (resumo, cargos, formação, competências e afins). Telefone, e-mail, endereço, candidaturas, pretensão salarial, preferências de vaga, visibilidade para recrutadores, empresas bloqueadas, autoidentificação e senhas nunca entram, nem como "estado anterior". Se uma edição mexer num campo desses, registre só que o campo foi alterado, sem os valores.

## Arquivos

Um por plataforma, com as edições mais recentes no topo:

| Arquivo | Plataforma |
| --- | --- |
| [`linkedin.md`](linkedin.md) | LinkedIn (perfil principal em português e secundário em inglês) |
| [`mygreenhouse.md`](mygreenhouse.md) | MyGreenhouse |
| [`glassdoor-indeed.md`](glassdoor-indeed.md) | Glassdoor e Indeed, num arquivo só porque compartilham o perfil: editar um muda o outro |
| [`escavador.md`](escavador.md) | Escavador |
| [`soundcloud.md`](soundcloud.md) | SoundCloud |

Uma plataforma nova ganha um arquivo aqui e uma linha nesta tabela.

## Plano de ajustes do currículo

As entradas de 2026-12-17 citam as etapas de um plano que revisou o currículo, o site e os perfis. Ele foi concluído e apagado; a última versão está no [histórico do git](https://github.com/matheusneder/matheusneder.github.io/blob/186f2a47fe9f19cf2e7152c7a4dcb3bcdd5f2cdf/docs/plano-ajustes-curriculo.md). As decisões que continuam valendo estão em [`perfis.md`](../perfis.md#fonte-de-verdade-e-padrão-de-texto).

## Como registrar uma edição

1. **Antes de editar**, copie do portal o texto exato de cada campo que vai mudar. Esse é o estado anterior: sem ele, a edição não pode ser desfeita.
2. Faça a edição seguindo "Como atualizar" do portal em [`perfis.md`](../perfis.md).
3. **Depois de salvar**, recarregue o perfil e copie o texto como ficou. Esse é o estado final; ele pode diferir do digitado (o portal normaliza textos, a digitação perde caracteres e assim por diante).
4. Acrescente a entrada no topo do arquivo da plataforma, no formato abaixo, e a linha correspondente no histórico de [`perfis.md`](../perfis.md).

Desfazer uma edição também é uma edição: registre como uma entrada nova, cujo estado final é o estado anterior da entrada desfeita.

## Formato da entrada

Uma entrada por rodada de edição (uma data e um motivo), com um bloco por campo alterado. Os textos ficam em blocos de código, para preservar quebras de linha, marcadores e espaços exatamente como estão no portal.

````markdown
## 2026-12-20: Resumo curto da rodada

- **Motivo:** por que a edição foi feita (por exemplo, uma mudança no site).
- **Campos:** lista dos campos alterados.

### Experiência: Arquiteto de Soluções, Banco Olé Consignado (português)

**Estado anterior**

```text
Texto exato, copiado do portal antes de editar.
```

**O que mudou:** resumo da mudança em uma ou duas frases.

**Estado final**

```text
Texto exato, conferido no portal depois de salvar.
```

**Para desfazer:** o que for além de colar o estado anterior no mesmo campo (por exemplo, voltar o mês de início para "Month" depois de salvar).
````

Campos que não são texto (datas, seleções, caixas de marcar) entram como uma lista curta no estado anterior e no final, por exemplo `Início: 2017 (sem mês)`.
