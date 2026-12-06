# Desenho da pesquisa

**Título preliminar** — Mineração e economia municipal: uma investigação sobre a relação entre a arrecadação mineral e os indicadores econômicos dos municípios paraenses.

**Pergunta proposta** — Qual é a relação entre a arrecadação da CFEM e os indicadores econômicos dos municípios do Pará entre 2018 e 2021?

## Problema e justificativa

A literatura sobre municípios mineradores do Pará discute tanto o aproveitamento das jazidas quanto o destino dos royalties. Uma prefeitura pode receber uma parcela da CFEM por critérios de distribuição distintos da localização da extração. Para relacionar exploração e economia no mesmo território, este estudo propõe usar a arrecadação identificada pela ANM no local da extração. O PIB do IBGE permite observar a dimensão da economia, sua produção por habitante e sua composição industrial. Esses indicadores respondem a aspectos diferentes de uma única pergunta. [Fundamentação bibliográfica](literature_review.md)

## Objetivos e recortes propostos

O objetivo geral é descrever a associação entre arrecadação anual de CFEM e indicadores econômicos municipais. Os objetivos específicos são comparar, em separado, a arrecadação ao PIB total, ao PIB per capita e à participação da indústria no VAB. As formulações originais, condições de sustentação e de refutação constam do [quadro H1–H3](research_hypotheses.md).

A pesquisa é quantitativa e observacional. O universo pretendido abrange os municípios do Pará, inclusive aqueles sem correspondência imediata na ANM. A unidade é o município e a observação é o município em um ano civil. O intervalo proposto reúne 2018, 2019, 2020 e 2021. O arquivo de arrecadação de 2017–2021 cobre nominalmente esse intervalo, e a edição de 2021 do PIB municipal contém a abertura setorial exigida por H3. A edição referente a 2022–2023 foi divulgada sem essa abertura. O ano inicial foi proposto pelo PO antes da consulta aos valores. A documentação sustenta manter a pergunta como proposta. A cobertura efetiva de cada município-ano e a correspondência das chaves aguardam avaliação. [Catálogo e evidências oficiais](../datasets/source_catalog.md)

## Proposta de integração

Usar o universo municipal do IBGE no Pará em cada ano. Na ANM, identificar o município da extração e o ano do recolhimento. Confirmar a presença e o significado de uma chave territorial utilizável. Se houver apenas o nome, verificar correspondência inequívoca por UF e nome com o código do próprio PIB municipal, registrando ambiguidades. Somar valores de recolhimento somente após verificar a granularidade e as duplicidades da fonte. A integração prevista é de um para um após a agregação da CFEM e a confirmação de unicidade no PIB.

Preservar linhas do universo municipal sem par e documentar também registros da ANM sem correspondência. Manter ausências identificadas até distinguir falta de cobertura, falha de vínculo e zero observado. Para cada comparação, informar quantos municípios têm pares utilizáveis e quantos ficaram de fora, com os motivos.

## Modelo conceitual da Gold

A tabela principal proposta é `municipal_mining_economy`. A chave composta é `municipality_code` + `year`. Os nomes abaixo designam colunas futuras da Gold. As unidades de origem foram conferidas no dicionário da ANM e no leiaute do IBGE.

| Coluna conceitual | Significado e unidade pretendida | Origem ou cálculo | Uso |
|---|---|---|---|
| municipality_code | Código IBGE de sete dígitos, tratado como identificador | PIB dos Municípios | Chave |
| municipality_name | Nome oficial do município | PIB dos Municípios | Identificação |
| year | Ano civil | Referência do PIB e recolhimento da CFEM | Chave |
| cfem_revenue_brl | CFEM anual recolhida no município da extração, em R$ | ANM, soma municipal anual a verificar | H1–H3 |
| gdp_brl | PIB total a preços correntes, em R$ | IBGE, mil R$ × 1.000 | H1 |
| gdp_per_capita_brl | PIB a preços correntes por habitante, em R$/habitante | IBGE, valor publicado | H2 |
| industry_gva_brl | VAB da indústria a preços correntes, em R$ | IBGE, mil R$ × 1.000 | H3 |
| total_gva_brl | VAB de todas as atividades a preços correntes, em R$ | IBGE, mil R$ × 1.000 | H3 |
| industry_share_pct | Parcela industrial do VAB municipal, em % | 100 × industry_gva_brl / total_gva_brl | H3 |

Calcular a participação somente com numerador e denominador disponíveis e denominador diferente de zero. Documentar casos indefinidos. Os três campos originalmente em milhares de reais requerem a mesma conversão. O PIB per capita e a CFEM já estão na unidade pretendida.

## Apresentação descritiva futura

No notebook, prever quatro painéis anuais por hipótese, com CFEM em reais no eixo horizontal e um ponto por município com dados válidos. Para H1, o eixo vertical será o PIB total em reais. Para H2, será o PIB em reais por habitante. Para H3, será a porcentagem do VAB industrial no VAB total. Identificar ano, unidades, cobertura e pontos extremos visíveis. Valores extremos merecem investigação e registro antes de qualquer decisão de exclusão.

A comparação dentro de cada ano evita interpretar variações nominais entre anos como crescimento real. Porte municipal, população, preços e outras atividades podem influenciar o padrão. O ano do recolhimento pode diferir do período da produção associada. O desenho permite descrever relações observadas, sem estimar o efeito causal da mineração. O notebook permanece condicionado à definição do formato de apresentação com o professor.
