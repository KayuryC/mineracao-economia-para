# Documento Científico — Mineração e Economia Municipal no Pará (2018–2021)

## 1. Título

**Mineração e economia municipal: uma investigação sobre a relação entre a arrecadação mineral e os indicadores econômicos dos municípios paraenses**

## 2. Introdução

A atividade extrativa mineral ocupa papel central na pauta produtiva do estado do Pará, concentrando operações de grande porte em municípios como Parauapebas, Canaã dos Carajás, Marabá, Paragominas, Itaituba e Oriximiná. Compreender como a arrecadação vinculada à extração mineral se associa às dimensões econômicas municipais exige dados públicos padronizados, documentados e integráveis em uma granularidade comum. Este documento consolida o desenho científico, as fontes públicas avaliadas, a arquitetura de tratamento Medallion (Bronze, Silver e Gold), os procedimentos de reprodutibilidade e as limitações metodológicas da pesquisa.

## 3. Contextualização da mineração no Pará

Como discutido por Caitano e Morales (2022), municípios paraenses com forte presença mineradora apresentam dinâmicas próprias entre a produção mineral em seu território, os royalties arrecadados e os indicadores socioeconômicos locais. No Brasil, a Compensação Financeira pela Exploração de Recursos Minerais (CFEM) constitui a contrapartida financeira devida pelo aproveitamento econômico de substâncias minerais. A Agência Nacional de Mineração (ANM, 2026) distingue explicitamente os valores de **arrecadação** (recolhimentos vinculados ao município onde ocorre a extração) dos valores de **distribuição** (repasses financeiros feitos a municípios produtores, municípios afetados, estados e União).

## 4. Justificativa

Para investigar a relação entre a exploração mineral no território e a economia municipal, o ponto de partida adequado é a arrecadação identificada no município da extração, combinada às contas municipais oficiais publicadas pelo IBGE. Sem essa distinção conceitual e sem padronização de chaves territoriais e unidades monetárias, comparações entre arrecadação mineral e PIB correm o risco de misturar repasses a municípios não produtores com extração local, duplicar valores por granularidades incompatíveis ou somar grandezas em reais com grandezas em milhares de reais.

## 5. Pergunta científica

> **Qual é a relação entre a arrecadação da CFEM e os indicadores econômicos dos municípios do Pará entre 2018 e 2021?**

## 6. Objetivo geral

Construir, validar e documentar uma base analítica integrada (`municipal_mining_economy`) na granularidade município-ano que permita descrever a associação entre a arrecadação anual da CFEM e os indicadores econômicos municipais do Pará no período de 2018 a 2021.

## 7. Objetivos específicos

1. Verificar a disponibilidade, a integridade, os termos de uso, a cobertura e a compatibilidade territorial de dois datasets públicos de fontes distintas (ANM e IBGE).
2. Preservar os arquivos originais imutáveis na camada Bronze com manifesto e checksums SHA-256.
3. Padronizar, filtrar, converter unidades monetárias e validar schemas e privacidade na camada Silver.
4. Integrar as duas bases na camada Gold na granularidade município-ano, calculando a participação industrial sem imputação indevida de zeros.
5. Disponibilizar dicionário completo, registro de decisões operacionais e notebook descritivo pronto para apresentação acadêmica e análises futuras.

## 8. Recortes espacial e temporal

- **Recorte espacial:** Estado do Pará (`UF = PA`), abrangendo integralmente os `144` municípios oficiais presentes na edição de referência do IBGE.
- **Recorte temporal:** Anos civis de **2018, 2019, 2020 e 2021** (`4` anos). A escolha compatibiliza a partição `CFEM_Arrecadacao_2017_2021.csv` da ANM com a edição de 2021 do PIB dos Municípios do IBGE, que traz a abertura setorial do Valor Adicionado Bruto (VAB) exigida pela hipótese H3.
- **Unidade de análise e granularidade:** um município paraense em um ano civil (`144 × 4 = 576` observações).

## 9. Fundamentação bibliográfica

Cinco referências oficiais e científicas verificadas fundamentam o estudo (detalhes em [references.md](../references.md) e [literature_review.md](literature_review.md)):

1. **Caitano e Morales (2022):** analisam o potencial dos royalties minerais em municípios paraenses (Parauapebas e Canaã dos Carajás) e justificam distinguir atividade extrativa local de aplicação pública de recursos.
2. **ANM (2026):** explica a separação institucional entre arrecadação da CFEM no local de lavra e distribuição aos entes federativos.
3. **ANM (s.d.):** documenta o sistema CFEM (arrecadação, distribuição e autuação), complementado pelo arquivo oficial `metadados-cfem.ods` quanto à inclusão de `CodigoMunicipio` e `DataCriacao`.
4. **IBGE (2023, edição 2021):** define o PIB municipal (soma dos VABs setoriais mais impostos líquidos sobre produtos), o PIB per capita (dividido pela população residente estimada) e o VAB da Indústria, bem como o leiaute posicional oficial da base de dados 2010–2021.
5. **Hernán e Robins (2020):** fundamentam a distinção metodológica entre associação observada entre grupos e efeito causal contrafactual, delimitando o alcance descritivo da pesquisa.

## 10. Hipóteses científicas

Registradas em versão `1.0` antes da exploração dos dados ([research_hypotheses.md](research_hypotheses.md)):

| ID | Formulação original (v1.0) | O que sustentaria | O que refutaria |
|---|---|---|---|
| **H1** | Municípios com maior arrecadação de CFEM tendem a apresentar maior PIB total. | Associação positiva dentro de cada ano | Ausência de associação positiva ou associação negativa |
| **H2** | Municípios com maior arrecadação de CFEM tendem a apresentar maior PIB per capita. | Associação positiva dentro de cada ano | Ausência de associação positiva ou associação negativa |
| **H3** | Municípios com maior arrecadação de CFEM tendem a apresentar maior participação da indústria na economia municipal. | Associação positiva dentro de cada ano | Ausência de associação positiva ou associação negativa |

Nenhuma hipótese é testada estatisticamente nem declarada confirmada ou refutada nesta entrega.

## 11. Descrição dos datasets

1. **ANM — Arrecadação da CFEM (`CFEM_Arrecadacao_2017_2021.csv`):** arquivo CSV (`Windows-1252`, separador `,`, aspas `"`, decimal `,`), `83.918.433` bytes, `624.357` linhas e `14` colunas, coletado em `06/12/2026` (`SHA-256: f954fd91...`). Detalhes na ficha [anm_cfem.md](../datasets/anm_cfem.md).
2. **IBGE — PIB dos Municípios (`base_de_dados_2010_2021_txt.zip`):** pacote ZIP (`7.050.962` bytes, `SHA-256: d83d0d2c...`) contendo arquivo texto posicional (`66.825` linhas de `1.256` bytes, `43` variáveis, `Windows-1252`, decimal `.`) e PDF oficial de leiaute. Detalhes na ficha [ibge_pib_municipios.md](../datasets/ibge_pib_municipios.md).

O parecer técnico de seleção consta em [source_catalog.md](../datasets/source_catalog.md).

## 12. Metodologia

O estudo segue desenho **quantitativo e observacional**, sem modelagem preditiva, Machine Learning ou inferência causal. Todas as intervenções sobre os dados (filtragens, deduplicações potenciais, conversões de unidade, junções e tratamento de ausências) seguem o método de **hipóteses operacionais verificáveis** registrado previamente em [operational_decisions.csv](../decisions/operational_decisions.csv). Diante de divergência documental sobre a exigência de dashboards versus exclusão de testes e modelos, adotou-se a apresentação descritiva em notebook Jupyter como solução de menor risco acadêmico.

## 13. Arquitetura Bronze, Silver e Gold

```text
Fontes oficiais (ANM + IBGE)
   └─▶ Bronze: arquivos originais imutáveis + manifestos SHA-256
          └─▶ Silver: limpeza, privacidade, tipagem, escala monetária e agregação (Parquet + Pandera)
                 └─▶ Gold: LEFT JOIN via DuckDB + indicador derivado (Parquet + dicionário)
                        └─▶ Apresentação: notebook descritivo (Pandas + Plotly)
```

## 14. Principais tratamentos dos dados

- **Privacidade:** a coluna `CPF_CNPJ` (com `1.524` CPFs sem mascaramento no PA 2018–2021) é descartada já na leitura da Silver (`usecols` em [anm.py](../../src/mineracao_economia_para/silver/anm.py)).
- **Filtragem e granularidade:** seleção de `UF = PA` e `2018–2021`, reduzindo a ANM de `624.357` para `25.228` recolhimentos e agregando em `Decimal` exato para `261` combinações únicas de `(municipality_code, year)`.
- **Duplicidades na ANM:** preservação das `23` linhas excedentes idênticas nas 14 colunas (`R$ 57.208,55` ou `0,000501%` do total) por ausência de identificador único da guia (`DEC-009`).
- **Conversão de unidades no IBGE:** multiplicação exata por `1.000` (via `Decimal`) para `gdp_brl`, `industry_gva_brl` e `total_gva_brl` (originalmente em `R$ 1 000`), mantendo `gdp_per_capita_brl` em `R$ 1,00`/habitante (`DEC-011`).

## 15. Integração das fontes

Na camada Gold ([build.py](../../src/mineracao_economia_para/gold/build.py)), as tabelas Silver (`ibge_pib_municipios.parquet` com `576` linhas e `anm_cfem.parquet` com `261` linhas) passam por validação prévia de unicidade de chave e compatibilidade `1:1` (`0` registros órfãos na ANM). Uma consulta SQL `LEFT JOIN` no DuckDB usando `(municipality_code, year)` parte do universo completo dos `144` municípios do Pará no IBGE (`576` linhas), mantém `cfem_revenue_brl` nulo nos `315` município-anos sem registro na ANM e calcula `industry_share_pct = (industry_gva_brl / total_gva_brl) * 100.0` com guarda `total_gva_brl > 0`.

## 16. Estrutura da Gold

Tabela principal: `municipal_mining_economy` (`data/gold/municipal_mining_economy.parquet`), com `576` registros, `9` colunas e chave composta `municipality_code + year`:
`municipality_code`, `municipality_name`, `year`, `cfem_revenue_brl`, `gdp_brl`, `gdp_per_capita_brl`, `industry_gva_brl`, `total_gva_brl`, `industry_share_pct`.

Dicionário detalhado em [municipal_mining_economy.md](../data_dictionary/municipal_mining_economy.md).

## 17. Mapeamento das hipóteses para as variáveis

| Hipótese | Variáveis da Gold | Cobertura (2018–2021) |
|---|---|---|
| **H1** (Porte econômico) | `cfem_revenue_brl` e `gdp_brl` (por `year`) | `261` pares com CFEM; `576` com PIB total |
| **H2** (Produto por habitante) | `cfem_revenue_brl` e `gdp_per_capita_brl` (por `year`) | `261` pares com CFEM; `576` com PIB per capita |
| **H3** (Estrutura industrial) | `cfem_revenue_brl` e `industry_share_pct` (por `year`) | `261` pares com CFEM; `576` com participação industrial |

## 18. Qualidade e reprodutibilidade

- **Reconciliação monetária:** `R$ 11.411.587.924,52` na Bronze filtrada -> Silver ANM (`261` linhas) -> Gold (`261` pareados), com diferença `R$ 0,00`; soma de `gdp_brl` igual a `R$ 818.567.168.478,00` na Silver IBGE e na Gold.
- **Integridade de participação industrial:** `0` nulos e `total_gva_brl` mínimo de `R$ 43.507.280,00`, com `industry_share_pct` entre `1,1107%` e `93,8291%`.
- **Reexecução e snapshots:** a reprodução exata dos números aqui relatados depende dos snapshots Bronze com os hashes SHA-256 de referência (`06/12/2026`). Caso uma nova execução baixe arquivos atualizados nos portais da ANM ou do IBGE, o manifesto da Bronze sinaliza explicitamente a divergência de hash sem sobrescrever snapshots existentes de forma silenciosa.

## 19. Limitações

1. **Cobertura parcial da CFEM (`315/576` ausentes):** ausência de registro na ANM não comprova arrecadação zero nem inexistência de mineração, sobretudo pela presença de `208` registros globais em 2018–2021 sem identificação de UF/município (`CodigoMunicipio = 0`).
2. **Escopo do setor industrial:** o VAB da Indústria reúne extrativa mineral, transformação, construção e utilidades.
3. **Arrecadação vs distribuição:** o recolhimento no município da extração difere do repasse efetivo recebido pela prefeitura.
4. **Valores a preços correntes e defasagem temporal:** os valores são nominais e o ano da CFEM reflete a data do recolhimento.
5. **Duplicidades preservadas na ANM:** `23` linhas excedentes idênticas (`0,000501%` do total) mantidas por falta de identificador único de guia.
6. **Limites de inferência:** comparações descritivas anuais não estabelecem relação causal (Hernán e Robins, 2020), e o PIB per capita é uma média que não mede distribuição de renda.

## 20. Considerações finais

O projeto entrega um fluxo reproduzível de engenharia e documentação científica — da pergunta delimitada à tabela Gold validada e apresentada em [municipal_mining_economy.ipynb](../../notebooks/municipal_mining_economy.ipynb) — respeitando integralmente a privacidade de dados pessoais e a transparência sobre lacunas e limitações, deixando a base pronta para futuras análises inferenciais ou testes formais das hipóteses H1, H2 e H3.

## 21. Referências bibliográficas

1. **Agência Nacional de Mineração (2026).** *CFEM: entenda a diferença entre arrecadação e distribuição dos recursos aos municípios*. Disponível em: https://www.gov.br/anm/pt-br/assuntos/noticias/cfem-entenda-a-diferenca-entre-arrecadacao-e-distribuicao-dos-recursos-aos-municipios
2. **Agência Nacional de Mineração (s.d.).** *Dicionário de Dados – CFEM*. Disponível em: https://app.anm.gov.br/dadosabertos/arrecadacao/Dicion%C3%A1rio%20de%20Dados%20-%20CFEM.pdf
3. **Caitano, Thamires Beatriz dos Santos, e Morales, Gundisalvo Piratoba (2022).** *Potencial dos royalties minerais na promoção do desenvolvimento socioeconômico de municípios do estado do Pará, Brasil*. Revista Brasileira de Gestão e Desenvolvimento Regional, 18(3). DOI: https://doi.org/10.54399/rbgdr.v18i3.5861
4. **Hernán, Miguel A., e Robins, James M. (2020).** *Causal Inference: What If*. Boca Raton: Chapman & Hall/CRC. Disponível em: https://miguelhernan.org/whatifbook
5. **IBGE, Coordenação de Contas Nacionais (2023).** *Produto interno bruto dos municípios 2021*. Disponível em: https://www.ibge.gov.br/estatisticas/economicas/contas-nacionais/9088-produto-interno-bruto-dos-municipios.html?edicao=38672
