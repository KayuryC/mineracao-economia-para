# Dicionário de dados — `municipal_mining_economy`

**Arquivo:** `data/gold/municipal_mining_economy.parquet`  
**Finalidade:** tabela analítica principal que integra a arrecadação anual da CFEM no local de extração e os indicadores econômicos municipais do Pará entre 2018 e 2021 para avaliação descritiva das três hipóteses científicas.  
**Granularidade:** um município paraense em um ano civil.  
**Chave composta:** `(municipality_code, year)` (`576` registros = `144` municípios × `4` anos).  
**Fontes de origem:** ANM (`CFEM_Arrecadacao_2017_2021.csv`) e IBGE (`base_de_dados_2010_2021_txt.zip`, edição 2021), integradas a partir da camada Silver via `LEFT JOIN` em DuckDB.

## Campos da tabela Gold

| Campo | Tipo | Significado | Unidade | Admite ausência | Origem | Regra de derivação ou agregação | Hipótese |
|---|---|---|---|---|---|---|---|
| `municipality_code` | `string` | Código IBGE de sete dígitos do município | Identificador | Não | IBGE (`Código do Município`) e ANM (`CodigoMunicipio`) | Texto de 7 dígitos (`15xxxxx`), chave composta da junção | H1, H2, H3 |
| `municipality_name` | `string` | Nome oficial do município | Texto | Não | IBGE (`Nome do Município`) | Texto limpo de espaços excedentes, usado para rotulagem | H1, H2, H3 |
| `year` | `int64` | Ano civil de referência | Ano | Não | IBGE (`Ano`) e ANM (`Ano` do recolhimento) | Inteiro no intervalo `2018..2021`, chave composta da junção | H1, H2, H3 |
| `cfem_revenue_brl` | `float64` | Arrecadação anual da CFEM atribuída ao município da extração | R$ correntes | Sim (`315/576` nulos) | ANM (`ValorRecolhido`) | Soma anual em `Decimal` por `(municipality_code, year)` após filtro `UF = PA`; `NULL` quando não há registro no ano | H1, H2, H3 |
| `gdp_brl` | `float64` | Produto Interno Bruto municipal a preços correntes | R$ correntes | Não | IBGE (`Produto Interno Bruto`, pos. 935) | Valor publicado originalmente em `R$ 1 000` multiplicado por `1.000` | H1 |
| `gdp_per_capita_brl` | `float64` | PIB municipal por habitante a preços correntes | R$/habitante | Não | IBGE (`Produto Interno Bruto per capita`, pos. 954) | Valor publicado em `R$ 1,00` mantido sem multiplicação | H2 |
| `industry_gva_brl` | `float64` | Valor adicionado bruto da Indústria a preços correntes | R$ correntes | Não | IBGE (`VAB da Indústria`, pos. 840) | Valor publicado originalmente em `R$ 1 000` multiplicado por `1.000` | H3 |
| `total_gva_brl` | `float64` | Valor adicionado bruto total de todas as atividades a preços correntes | R$ correntes | Não | IBGE (`VAB total`, pos. 897) | Valor publicado originalmente em `R$ 1 000` multiplicado por `1.000` (estritamente `> 0`) | H3 |
| `industry_share_pct` | `float64` | Participação percentual da indústria no VAB municipal total | % (`0` a `100`) | Não | Derivada de IBGE na Gold | `(industry_gva_brl / total_gva_brl) * 100.0`, com guarda `total_gva_brl > 0` | H3 |

## Mapeamento às hipóteses científicas

| ID | Formulação | Colunas da Gold |
|---|---|---|
| **H1** | Municípios com maior arrecadação de CFEM tendem a apresentar maior PIB total. | `cfem_revenue_brl` e `gdp_brl` (por `year`) |
| **H2** | Municípios com maior arrecadação de CFEM tendem a apresentar maior PIB per capita. | `cfem_revenue_brl` e `gdp_per_capita_brl` (por `year`) |
| **H3** | Municípios com maior arrecadação de CFEM tendem a apresentar maior participação da indústria na economia municipal. | `cfem_revenue_brl` e `industry_share_pct` (derivada de `industry_gva_brl` e `total_gva_brl`, por `year`) |

## Limitações e cuidados interpretativos

- **Valores ausentes em `cfem_revenue_brl` (`315` de `576` registros):** representam ausência de recolhimento registrado para o município naquele ano, e **não** ausência comprovada de atividade mineral ou arrecadação zero confirmada (há `208` registros globais em 2018–2021 sem UF/município na ANM). Análises futuras devem explicitar a cobertura anual (`63`, `65`, `63` e `70` municípios pareados em 2018–2021) e o possível viés de seleção.
- **Participação industrial vs mineração:** `industry_gva_brl` e `industry_share_pct` incluem extrativa mineral, indústria de transformação, construção e utilidades industriais, não isolando exclusivamente a extração mineral.
- **Preços correntes e ano de pagamento:** todos os valores monetários estão a preços correntes, devendo ser comparados dentro de cada ano; o ano da CFEM refere-se ao recolhimento, que pode divergir do momento da lavra.
- **Duplicidades preservadas na ANM:** conforme `DEC-009`, `23` linhas excedentes idênticas nas 14 colunas (`R$ 57.208,55` ou `0,000501%` do total) foram mantidas por ausência de identificador único de guia na fonte original.
- **Reprodutibilidade:** para reproduzir a tabela a partir da Bronze, execute `make silver && make gold` (ou `make pipeline`). O código exclui `CPF_CNPJ` na leitura da Silver, garantindo zero dados pessoais na Gold.
