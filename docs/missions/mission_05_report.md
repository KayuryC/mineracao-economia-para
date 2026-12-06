# Relatório consolidado das Missões 04 e 05 — Silver & Gold Layers

**Status das missões:** Missão 04 (Silver) e Missão 05 (Gold) concluídas em 6 de dezembro de 2026. Pipeline completo Bronze -> Silver -> Gold validado e reproduzido sobre os snapshots aprovados da ANM e do IBGE. A Missão 06 aguarda autorização expressa do Product Owner (PO).

## 1. Resultados da Silver e da Gold

| Camada | Produto | Registros de entrada | Registros gerados | Colunas | Chave única |
|---|---|---:|---:|---:|---|
| Bronze | `data/bronze/anm/CFEM_Arrecadacao_2017_2021.csv` | — | `624.357` | `14` | Por recolhimento |
| Bronze | `data/bronze/ibge/base_de_dados_2010_2021_txt.zip` | — | `66.825` | `43` | `(cod_mun, ano)` |
| Silver | `data/silver/anm_cfem.parquet` | `624.357` (`25.228` filtradas PA 2018–2021) | `261` (`78` municípios) | `3` | `(municipality_code, year)` |
| Silver | `data/silver/ibge_pib_municipios.parquet` | `66.825` (`576` filtradas PA 2018–2021) | `576` (`144` mun. × `4` anos) | `7` | `(municipality_code, year)` |
| Gold | `data/gold/municipal_mining_economy.parquet` | `576` (IBGE) + `261` (ANM) | `576` (`144` mun. × `4` anos) | `9` | `(municipality_code, year)` |

## 2. Tratamentos realizados

- **Silver ANM (`anm.py`):** verificação SHA-256 da Bronze; leitura seletiva de apenas 5 colunas (`Ano`, `UF`, `CodigoMunicipio`, `Município`, `ValorRecolhido`), descartando `CPF_CNPJ` antes de carregar em memória; filtro `UF = PA` e `2018–2021` (`25.228` linhas); parsing em `Decimal` exato de vírgula decimal; preservação das 25.228 linhas (`DEC-009`) e agregação anual por `(municipality_code, year)` em `261` linhas validadas por Pandera.
- **Silver IBGE (`ibge.py`):** verificação SHA-256 do ZIP Bronze; leitura posicional direta do TXT dentro do ZIP sem extração em disco; filtro `PA` e `2018–2021` (`576` linhas); multiplicação exata via `Decimal` por `1.000` para `gdp_brl`, `industry_gva_brl` e `total_gva_brl`; preservação de `gdp_per_capita_brl` em R$/hab.; validação Pandera e conferência de `144` municípios em cada um dos quatro anos.
- **Gold (`gold/build.py`):** validação prévia de unicidade de chaves e compatibilidade `1:1` (`0` órfãos da ANM); integração via consulta SQL `LEFT JOIN` em DuckDB partindo do universo IBGE; cálculo de `industry_share_pct = (industry_gva_brl / total_gva_brl) * 100.0` com guarda `CASE WHEN total_gva_brl > 0`; preservação de valores nulos em `cfem_revenue_brl` para os `315` município-anos sem registro na ANM; validação final via Pandera (`build_gold_schema`).

## 3. Decisões operacionais

Todas as cinco hipóteses operacionais das Missões 04 e 05 (`DEC-009` a `DEC-013`) foram abertas previamente e confirmadas como `SUPPORTED` em [operational_decisions.csv](../decisions/operational_decisions.csv):

- `DEC-009`: preservação das `23` linhas excedentes idênticas da ANM (`R$ 57.208,55` ou `0,000501%` do total) por ausência de identificador único de guia.
- `DEC-010`: descarte de `CPF_CNPJ` na leitura da Silver e soma em `Decimal` exato.
- `DEC-011`: multiplicação por `1.000` de PIB e VABs do IBGE, mantendo PIB per capita na unidade publicada.
- `DEC-012`: `LEFT JOIN` em DuckDB preservando `cfem_revenue_brl` nulo nos `315` município-anos ausentes da ANM.
- `DEC-013`: cálculo de `industry_share_pct` com guarda contra denominador zero (`total_gva_brl` mínimo `R$ 43.507.280,00`, variação observada de `1,1107%` a `93,8291%`).

## 4. Reconciliação monetária e cobertura municipal

- **Reconciliação da CFEM:** `R$ 11.411.587.924,52` nas `25.228` linhas filtradas da Bronze -> `R$ 11.411.587.924,52` nos `261` registros da Silver ANM -> `R$ 11.411.587.924,52` nos `261` registros pareados da Gold (diferença `R$ 0,00`).
- **Reconciliação do PIB total:** soma de `gdp_brl` = `R$ 818.567.168.478,00` tanto na Silver IBGE quanto na Gold (`576` registros).
- **Cobertura anual observada na Gold:**

| Ano | Municípios (IBGE) | Com registro CFEM | Sem registro CFEM (`NULL`) |
|---|---:|---:|---:|
| 2018 | 144 | 63 | 81 |
| 2019 | 144 | 65 | 79 |
| 2020 | 144 | 63 | 81 |
| 2021 | 144 | 70 | 74 |
| **Total** | **576** | **261** | **315** |

## 5. Estrutura final da Gold e dicionário

Tabela `municipal_mining_economy` em `data/gold/municipal_mining_economy.parquet` (`576` linhas × `9` colunas, chave composta `municipality_code + year`):
`municipality_code`, `municipality_name`, `year`, `cfem_revenue_brl`, `gdp_brl`, `gdp_per_capita_brl`, `industry_gva_brl`, `total_gva_brl`, `industry_share_pct`.

O dicionário completo com tipos, unidades, regras, ausências, limitações e vínculo com H1, H2 e H3 encontra-se em [municipal_mining_economy.md](../data_dictionary/municipal_mining_economy.md).

## 6. Testes, comandos e reprodutibilidade

- **Comandos disponíveis:**
  - `make bronze` / `python -m mineracao_economia_para.pipeline --stage bronze`
  - `make silver` / `python -m mineracao_economia_para.pipeline --stage silver`
  - `make gold` / `python -m mineracao_economia_para.pipeline --stage gold`
  - `make pipeline` (executa Bronze -> Silver -> Gold sequencialmente, interrompendo na primeira falha; equivalente a `--stage all`)
  - `make check` (`ruff check .`, `pip check`, `ruff format --check .`, `pytest`, `pipeline --check`)
- **Testes automatizados:** `36` testes aprovados no `pytest` (incluindo [test_silver.py](../../tests/test_silver.py) e [test_gold.py](../../tests/test_gold.py) cobrindo filtragem, conversão monetária, agregação, validação de chaves, `LEFT JOIN`, preservação de nulos, `industry_share_pct`, bloqueio de PII e fluxo `--stage all`).
- **Reexecução validada:** duas execuções consecutivas de `make pipeline` nos dados reais preservaram inalterados os hashes SHA-256 dos snapshots Bronze (`f954fd91...` e `d83d0d2c...`) e produziram DataFrames idênticos (`assert_frame_equal`) em `municipal_mining_economy.parquet`.
- **Reprodução de snapshots vs fontes vivas:** reproduzir exatamente os valores de `06/12/2026` depende dos snapshots Bronze com os hashes de referência; uma instalação futura que baixe versões atualizadas diretamente dos portais da ANM ou do IBGE poderá produzir totais diferentes caso os órgãos revisem a série histórica (diferença sinalizada automaticamente no manifesto Bronze).

## 7. Commits, push e situação da CI

Os commits das Missões 04 e 05 foram separados por responsabilidade em `main` (`feat(silver)`, `test(silver)`, `docs` da Missão 04; `feat(gold)`, `test(gold)`, `docs` das Missões 04–05), publicados via `git push origin main` para `https://github.com/KayuryC/mineracao-economia-para.git` sem versionar arquivos brutos nem dados pessoais (`data/bronze/`, `data/silver/`, `data/gold/` e `data/metadata/local/` permanecem ignorados pelo Git). A execução da CI no GitHub Actions ocorre automaticamente após o push para `main`.

## 8. Limitações

1. **Ausência vs zero (`315/576` registros):** ausência na CFEM não comprova atividade mineral nula, inclusive pela existência de `208` linhas globais (2018–2021) na ANM sem UF/município (`CodigoMunicipio = 0`). Análises futuras devem explicitar a cobertura disponível e eventual viés de seleção.
2. **Escopo do VAB industrial:** `industry_gva_brl` e `industry_share_pct` englobam todo o setor industrial (extrativa, transformação, construção e utilidades), não apenas mineração.
3. **Valores correntes e defasagem:** valores não estão deflacionados entre anos, e o ano da CFEM corresponde ao pagamento.
4. **Duplicidades preservadas na ANM:** mantidas as `23` linhas idênticas (`R$ 57.208,55`, `0,000501%`) por ausência de ID único de guia.

## 9. Explicação didática para apresentação acadêmica

1. **O que foi feito na Silver:** limpamos e padronizamos os dois arquivos brutos separadamente — filtramos apenas o Pará entre 2018 e 2021, removemos a coluna de CPF/CNPJ da ANM por privacidade, corrigimos tipos numéricos e validamos as chaves municipais antes de salvar em Parquet.
2. **Por que agregamos a CFEM:** a ANM registra cada guia de pagamento separada (um município pode ter milhares de linhas por ano), enquanto o IBGE tem uma linha por município e ano. Somar a CFEM por `(município, ano)` coloca as duas bases na mesma granularidade e evita multiplicar o PIB na hora de juntar.
3. **Por que convertemos unidades monetárias:** na tabela do IBGE, PIB total, VAB da indústria e VAB total vêm em milhares de reais (`R$ 1 000`), enquanto o PIB per capita e a CFEM da ANM já vêm em reais (`R$`). Multiplicamos apenas os três primeiros por `1.000` para todas as grandezas totais ficarem na mesma moeda (`R$`).
4. **Como funciona o LEFT JOIN:** usamos a tabela completa do IBGE (todos os 144 municípios do Pará nos 4 anos = 576 linhas) como lado esquerdo e trazemos a CFEM correspondente pelo código de 7 dígitos e ano. Assim, nenhum município paraense desaparece da análise quando não arrecadou CFEM.
5. **Por que mantivemos valores nulos:** não aparecer na planilha da ANM significa apenas que não houve recolhimento atribuído àquele município naquele ano — não prova que a arrecadação foi zero. Por isso mantivemos `NULL` nos 315 casos sem correspondência em vez de preencher com zero.
6. **Como calculamos a participação industrial:** dividimos o valor adicionado bruto da indústria pelo valor adicionado bruto total e multiplicamos por `100` (após checar que o denominador é maior que zero), obtendo a porcentagem industrial da economia municipal.
7. **Como a Gold atende às três hipóteses:** com a tabela única `municipal_mining_economy`, H1 compara `cfem_revenue_brl` com `gdp_brl`, H2 compara `cfem_revenue_brl` com `gdp_per_capita_brl` e H3 compara `cfem_revenue_brl` com `industry_share_pct`, sempre dentro de cada `year`.

## 10. Cinco possíveis perguntas do professor e respostas curtas

1. **Por que usar DuckDB na Gold se os arquivos têm menos de mil linhas?**
   Porque o DuckDB lê os Parquets da Silver diretamente com uma única consulta SQL declarativa e legível (`LEFT JOIN`), já preparada na stack do projeto sem código complexo de mesclagem.
2. **Como garantiram que o LEFT JOIN não duplicou linhas do PIB?**
   Validamos unicidade estrita da chave `(municipality_code, year)` nas duas tabelas Silver antes da junção e bloqueamos a execução se a quantidade de linhas da Gold diferisse das `576` linhas do IBGE.
3. **Se `industry_share_pct` usa VAB total no denominador em vez do PIB, por quê?**
   Porque na contabilidade nacional do IBGE a soma dos VABs setoriais forma o VAB total (enquanto o PIB soma também impostos líquidos sobre produtos), garantindo que a razão represente a parcela exata da indústria no valor adicionado.
4. **Por que a soma da CFEM em `anm_cfem.parquet` e na Gold deu exatamente igual até os centavos?**
   Porque convertemos as strings brasileiras da ANM e somamos os valores por município-ano usando `Decimal` exato antes de gravar o Parquet, validando a reconciliação com tolerância máxima de 1 centavo.
5. **O código da Gold já testa estatisticamente se H1, H2 ou H3 são verdadeiras?**
   Não. A Missão 05 entrega exclusivamente a base analítica integrada, validada e documentada; a apresentação descritiva e eventuais exames ficam condicionados às próximas etapas autorizadas pelo PO.
