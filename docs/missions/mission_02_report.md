# Relatório da Missão 02 — Data Discovery & Source Assessment

**Status da missão:** Entrega técnica concluída em 6 de dezembro de 2026. Parecer de seleção das duas fontes pronto para aprovação formal do Product Owner (PO) antes do início da Missão 03.

## 1. Estado em que o projeto foi encontrado

Ao assumir a continuidade após a interrupção do agente anterior (OpenAI Codex), o repositório local encontrava-se na revisão `2cd32c6` (`docs: record research design publication and CI evidence`), sincronizado com `origin/main` em `https://github.com/KayuryC/mineracao-economia-para.git`. A árvore de trabalho estava limpa (`nothing to commit, working tree clean`), sem alterações não versionadas, sem arquivos em `data/bronze/`, `data/silver/`, `data/gold/`, `data/metadata/` ou `logs/` além dos respectivos `.gitkeep`, e sem registros de dados em `docs/decisions/operational_decisions.csv` (apenas o cabeçalho). O ambiente virtual `.venv` (CPython 3.12.16) já estava funcional e aprovado em `make check` (18 testes, Ruff e verificação da CLI).

## 2. Trabalho anteriormente realizado pelo Codex

O Codex concluiu integralmente a **Missão 00 (Project Foundation)** e a **Missão 01 (Research Design)** nos commits `87ba086` a `2cd32c6`:

- Estruturou o pacote `mineracao_economia_para`, os diretórios Medallion (`data/{bronze,silver,gold,metadata}`), os testes automatizados (18 testes em `tests/`), o `Makefile`, os scripts de bootstrap e o workflow de CI em GitHub Actions.
- Definiu a pergunta de pesquisa delimitada, o recorte geográfico (Pará), o período (2018–2021), as três hipóteses científicas (`H1`, `H2`, `H3` v1.0) e o modelo conceitual `municipal_mining_economy` em [research_design.md](../research/research_design.md) e [research_hypotheses.md](../research/research_hypotheses.md).
- Realizou a consulta documental prévia das fontes ANM e IBGE (incluindo leitura isolada do PDF de leiaute do IBGE e do dicionário PDF legado da ANM), registrando as referências em [references.md](../references.md), [source_catalog.md](../datasets/source_catalog.md) e [sources.yaml](../../config/sources.yaml).
- Não havia iniciado downloads diagnósticos, verificações de integridade nem registros da Missão 02 no momento da interrupção.

## 3. Atividades complementadas nesta execução

1. Confirmação dos endereços, cabeçalhos HTTP, disponibilidade de metadados e termos de uso nos portais e diretórios oficiais da ANM e do IBGE.
2. Registro prévio de cinco hipóteses operacionais (`DEC-001` a `DEC-005`) em [operational_decisions.csv](../decisions/operational_decisions.csv) antes da inspeção dos dados reais.
3. Download diagnóstico dos arquivos reais para área local ignorada pelo Git (`data/metadata/local/mission_02/`), preservando `data/bronze/` intacta para a Missão 03.
4. Inspeção técnica completa de integridade (SHA-256, bytes), codificação, delimitadores, esquema, tipos, granularidade, nulos, duplicidades, unidades monetárias, cobertura municipal/temporal e compatibilidade territorial 1:1.
5. Atualização dos resultados e decisões em [operational_decisions.csv](../decisions/operational_decisions.csv), preenchimento das fichas [anm_cfem.md](../datasets/anm_cfem.md) e [ibge_pib_municipios.md](../datasets/ibge_pib_municipios.md) e consolidação do parecer em [source_catalog.md](../datasets/source_catalog.md).
6. Atualização de [ROADMAP.md](../../ROADMAP.md), [CHANGELOG.md](../../CHANGELOG.md), [README.md](../../README.md) e produção deste relatório, com validação técnica e publicação no GitHub.

## 4. Diagnóstico real dos dois datasets

### 4.1 ANM — Arrecadação da CFEM (`CFEM_Arrecadacao_2017_2021.csv`)

- **Disponibilidade e URL confirmada:** `https://dadosabertos.anm.gov.br/CFEM/CFEM_Arrecadacao_2017_2021.csv` (HTTP 200; índice em `https://dadosabertos.anm.gov.br/CFEM/`). O arquivo `metadados-cfem.ods` no mesmo diretório respondeu com HTTP 200 (`9.970` bytes). Já o link legado do dicionário PDF (`https://app.anm.gov.br/dadosabertos/arrecadacao/Dicion%C3%A1rio%20de%20Dados%20-%20CFEM.pdf`) retornou HTTP 502 durante esta verificação.
- **Coleta e integridade:** coleta concluída em `2026-12-06T16:37:24.939621+00:00` (`2026-12-06 13:37:24 -03:00`); `Last-Modified: Sun, 06 Dec 2026 09:03:15 GMT`; tamanho exato de `83.918.433` bytes; SHA-256 `f954fd91d98a08e5627b32641defd8033f2afc52cf80df8a21f211c2cc16da26`.
- **Formato real:** codificação `Windows-1252` (`cp1252`, sem BOM), **delimitador vírgula (`,`)** com campos entre aspas duplas (`"`) e vírgula como separador decimal. Embora `metadados-cfem.ods` afirme que o CSV é separado por ponto e vírgula, o arquivo real utiliza vírgula.
- **Dimensões:** `624.357` linhas de dados (+ 1 cabeçalho) e `14` colunas (`Ano`, `Mês`, `Processo`, `AnoDoProcesso`, `Tipo_PF_PJ`, `CPF_CNPJ`, `Substância`, `UF`, `CodigoMunicipio`, `Município`, `QuantidadeComercializada`, `UnidadeDeMedida`, `ValorRecolhido`, `DataCriacao`).
- **Chave territorial descoberta:** ao contrário do dicionário PDF legado consultado na Missão 01, o CSV real já inclui `CodigoMunicipio` (código IBGE de 7 dígitos, incorporado conforme histórico de `12/09/2025` no `metadados-cfem.ods`).
- **Granularidade:** por recolhimento/guia. No recorte `UF = PA` e `Ano` em 2018–2021 há `25.228` linhas para `261` pares município-ano (de `1` a `3.922` recolhimentos por município-ano; mediana anual entre `24,0` e `31,0`). Não se trata de duplicatas, mas de múltiplos recolhimentos legítimos ao longo de cada ano.
- **Unidade monetária e termos de uso:** `ValorRecolhido` está em reais correntes (`R$`), sem nenhum registro igual ou inferior a zero no Pará em 2018–2021 (mínimo R$ 0,02, máximo R$ 99.770.463,23, soma de R$ 11.411.587.924,52). Dados abertos públicos regidos pelo Plano de Dados Abertos da ANM (Decreto nº 8.777/2016 e LAI nº 12.527/2011; conteúdo do portal `gov.br` sob CC BY-ND 3.0).

### 4.2 IBGE — PIB dos Municípios (`base_de_dados_2010_2021_txt.zip`)

- **Disponibilidade e URL confirmada:** `https://ftp.ibge.gov.br/Pib_Municipios/2021/base/base_de_dados_2010_2021_txt.zip` (HTTP 200; índice em `https://ftp.ibge.gov.br/Pib_Municipios/2021/base/`).
- **Coleta e integridade:** coleta concluída em `2026-12-06T16:37:25.831439+00:00` (`2026-12-06 13:37:25 -03:00`); `Last-Modified: Tue, 19 Dec 2023 13:00:01 GMT`; ZIP de `7.050.962` bytes (SHA-256 `d83d0d2c2600f61f70ce0ff6d0584f5c2986e1102c43efcf5fa22698281e9df6`). Conteúdo extraído: `PIB dos Municípios - base de dados 2010-2021.txt` (`84.065.850` bytes, SHA-256 `2411424ed987140c727bbc52e44b08b579aa68dc96d0cf06253e8e7a47f0b393`) e `layout_da_base_de_dados_2010_2021_em_formato_txt.pdf` (`84.367` bytes, SHA-256 `c6419085ac1084b3b16fc3f91f079a2a6233f72ae499821740a7ff6ffc675da0`).
- **Formato real:** arquivo texto posicional de largura fixa (`1.256` caracteres em todas as `66.825` linhas, sem linha de cabeçalho), codificação `cp1252` e ponto (`.`) como separador decimal, estruturado em `43` variáveis descritas no PDF oficial de leiaute.
- **Granularidade e unicidade:** exatamente uma linha por município-ano (`(Código do Município, Ano)` único em todas as `66.825` linhas nacionais e nas `576` linhas do Pará em 2018–2021).
- **Unidades monetárias verificadas:** o PDF de leiaute e a verificação empírica confirmam que PIB total, VAB da Indústria e VAB total estão em **milhares de reais (`R$ 1 000`)**, enquanto o PIB per capita já está em **reais por habitante (`R$ 1,00`)**. Verificação cruzada no recorte PA 2018–2021: `vab_total + impostos_liquidos == pib` dentro da precisão de `0,001` mil R$, e a razão `(pib * 1.000) / pib_per_capita` em 2021 reproduz a população oficial esperada (Belém: `1.506.420` hab.; Parauapebas: `218.787` hab.).
- **Termos de uso:** dados estatísticos públicos agregados regidos pela LAI nº 12.527/2011 e pelo Plano de Dados Abertos do IBGE, livres para reutilização mediante citação da fonte. (A consulta direta a `https://www.ibge.gov.br/termos-de-uso.html` sofreu bloqueio Cloudflare HTTP 403, sem afetar o FTP público.)

## 5. Cobertura municipal e temporal

### ANM (Brasil e Pará)

- Série completa do arquivo: `2017` (`113.176`), `2018` (`123.638`), `2019` (`125.912`), `2020` (`124.998`) e `2021` (`136.633`).
- Recorte `UF = PA`: `29.479` linhas em 2017–2021, sendo `25.228` em 2018–2021 (`6.722` em 2018; `5.845` em 2019; `5.929` em 2020; `6.732` em 2021).

### IBGE (Brasil e Pará)

- Série completa do arquivo: `2010`–`2012` (`5.565` municípios/ano no Brasil; `143` no PA) e `2013`–`2021` (`5.570` municípios/ano no Brasil; `144` no PA, incluindo Mojuí dos Campos — `1504752`).
- Recorte `UF = PA` (2018–2021): exatamente `144` municípios em cada ano (`576` município-anos), com cobertura de `100%` e zero lacunas nas métricas econômicas.

### Cruzamento anual no Pará (2018–2021)

| Ano | Municípios IBGE (PA) | Municípios ANM (PA) | Cobertura ANM/IBGE | Sem registro CFEM no ano | Recolhimentos ANM (linhas) | CFEM total no PA (R$ correntes) | PIB total no PA (mil R$ correntes) |
|---|---|---|---|---|---|---|---|
| 2018 | 144 | 63 | 43,75% | 81 | 6.722 | 1.294.063.533,93 | 161.349.602,045 |
| 2019 | 144 | 65 | 45,14% | 79 | 5.845 | 2.192.444.248,42 | 178.376.983,522 |
| 2020 | 144 | 63 | 43,75% | 81 | 5.929 | 3.112.168.456,13 | 215.935.603,795 |
| 2021 | 144 | 70 | 48,61% | 74 | 6.732 | 4.812.911.686,04 | 262.904.979,116 |
| **Total 2018–2021** | **576** | **261 pares** | **45,31%** | **315 pares** | **25.228** | **11.411.587.924,52** | **818.567.168,478** |

Ao longo dos 4 anos, `78` municípios distintos do Pará aparecem ao menos uma vez na CFEM: `51` nos 4 anos, `11` em 3 anos, `8` em 2 anos, `8` em 1 ano e `66` não possuem nenhum registro em 2018–2021. (Outros 2 municípios — Aurora do Pará `1500958` e Marituba `1504422` — aparecem apenas em 2017, fora do recorte.)

## 6. Compatibilidade territorial

- **Chave por código IBGE:** todos os `25.228` registros da ANM com `UF = PA` em 2018–2021 trazem `CodigoMunicipio` com exatamente 7 dígitos iniciados por `15`, correspondendo `100%` (`78/78` municípios e `261/261` município-anos) aos códigos oficiais do IBGE no Pará. Não existe nenhum registro no CSV inteiro com `CodigoMunicipio` iniciado por `15` atribuído a outra UF.
- **Normalização simples de nomes:** comparando os nomes brutos dos `78` municípios na ANM contra o IBGE, apenas `1` (`Santa Izabel do Pará`) coincide exatamente em grafia e caixa; os outros `77` diferem **exclusivamente por caixa alta** na ANM (ex.: `BRAGANÇA` vs `Bragança`, `SÃO MIGUEL DO GUAMÁ` vs `São Miguel do Guamá`). Não há **nenhuma** divergência de acentuação, pontuação ou grafia, e não há ambiguidade nos `144` nomes normalizados do Pará no IBGE (que também não mudam entre 2018 e 2021).
- **Resultado:** a junção por `CodigoMunicipio` + `year`, validada por igualdade do nome normalizado (`NFKD` sem acentos, caixa alta e espaços colapsados), é determinística (`1:1` após agregação anual da CFEM), sem necessidade de fuzzy matching.

## 7. Problemas de qualidade identificados

1. **Discrepância de metadados da ANM:** `metadados-cfem.ods` indica separador `;`, mas o CSV real usa `,` com aspas duplas; além disso, o dicionário PDF legado está desatualizado (sem `CodigoMunicipio` e `DataCriacao`) e fora do ar (HTTP 502).
2. **Linhas integralmente idênticas na ANM:** no recorte PA 2018–2021 existem `23` linhas excedentes integralmente duplicadas em todas as 14 colunas (distribuídas em 21 grupos somando `44` linhas, com valor excedente de `R$ 57.208,55`, ou `0,00050%` do total de R$ 11,41 bilhões). Como a base não publica um identificador único da guia de recolhimento, não é possível afirmar apenas pelo CSV se decorrem de duplicidade de exportação ou de múltiplas guias idênticas geradas no mesmo instante (`DataCriacao`).
3. **Registros globais sem UF/município na ANM:** em todo o Brasil (2017–2021) existem `220` linhas com `UF` e `Município` vazios e `CodigoMunicipio = 0`, sendo `208` no período 2018–2021 (`R$ 2.669.299,49`). Embora não afetem o filtro `UF = PA`, impedem garantir que nenhum recolhimento paraense esteja entre essas linhas não territorializadas, reforçando a proibição de imputar zero aos municípios ausentes.
4. **Exposição de CPFs brutos na ANM:** `CPF_CNPJ` contém `1.524` registros com CPFs de 11 dígitos sem mascaramento no PA 2018–2021 (`Tipo_PF_PJ = PF`). Essa coluna não deve avançar para produtos analíticos ou publicações.
5. **Nulos em colunas auxiliares da ANM (PA 2018–2021):** `Processo` e `AnoDoProcesso` têm `1.010` vazios (`4,00%`), `QuantidadeComercializada` tem `10` vazios (e `1.820` registros iguais a `0`) e `UnidadeDeMedida` tem `3` vazios além de espaços à direita (`"m3 "`, `"t  "`). As colunas necessárias às hipóteses (`Ano`, `UF`, `CodigoMunicipio`, `Município`, `ValorRecolhido`) têm **0 vazios**.
6. **Qualidade do IBGE no recorte PA 2018–2021:** zero nulos e zero duplicatas nas 8 colunas de chave e análise, com `vab_total` mínimo de `43.507,280` mil R$ (nenhum denominador zero ou negativo para `industry_share_pct`). Apenas colunas de regiões metropolitanas/concentrações urbanas (não usadas na pesquisa) contêm vazios estruturais.
7. **Ausência na CFEM vs zero observado:** `315` de `576` município-anos não aparecem na ANM. Não há registros com `ValorRecolhido == 0` na base. Logo, ausência deve permanecer explícita como `NULL`/`NA` na Gold, nunca substituída silenciosamente por zero.

## 8. Hipóteses operacionais verificadas

Todas as cinco hipóteses foram abertas em [operational_decisions.csv](../decisions/operational_decisions.csv) antes da execução das verificações:

| ID | Ação avaliada | Resultado | Status | Decisão fundamentada |
|---|---|---|---|---|
| `DEC-001` | Estrutura, delimitador e chave territorial da ANM | Delimitador real `,` (contrariando `;` do ODS) e presença de `CodigoMunicipio` (contrariando omissão do PDF legado). | `REFUTED` | Ler com `cp1252`, `,`, decimal `,` e usar `CodigoMunicipio` + validação nominal. |
| `DEC-002` | Leiaute, unicidade e unidades monetárias do IBGE | 576 linhas únicas no PA 2018–2021; `R$ 1 000` para PIB/VABs e `R$ 1,00` para PIB per capita confirmados. | `SUPPORTED` | Ler por posições fixas do PDF e multiplicar PIB/VABs por `1.000`. |
| `DEC-003` | Compatibilidade territorial por normalização simples | 78/78 municípios da ANM casam 1:1 com o IBGE sem ambiguidades nem divergências de grafia. | `SUPPORTED` | Usar `CodigoMunicipio` validado por nome normalizado, sem fuzzy matching. |
| `DEC-004` | Interpretação de municípios ausentes na CFEM | 315 município-anos ausentes na ANM, 0 registros com valor zero e 208 linhas globais sem UF. | `SUPPORTED` | Preservar `cfem_revenue_brl` nulo para os 315 casos via left join a partir do IBGE. |
| `DEC-005` | Nulos, duplicatas exatas e valores `<= 0` nas duas bases | IBGE limpo; ANM sem `ValorRecolhido <= 0`, porém com 23 linhas excedentes idênticas sem ID de guia. | `INCONCLUSIVE` | Manter evidência e avaliar retenção vs deduplicação com análise de sensibilidade na Missão 04. |

## 9. Estratégia proposta para Bronze, Silver e Gold

- **Bronze (Missão 03):** baixar os dois arquivos originais via HTTP (`CFEM_Arrecadacao_2017_2021.csv` e `base_de_dados_2010_2021_txt.zip`), preservando-os imutáveis em `data/bronze/` com manifesto de metadados contendo URL, timestamp UTC, tamanho em bytes e checksum SHA-256.
- **Silver (Missão 04):**
  - *ANM:* ler em `cp1252` com separador `,`, aspas `"`, decimal `,`; filtrar `UF == "PA"` e `Ano` em `2018..2021`; descartar `CPF_CNPJ` por minimização; validar `CodigoMunicipio` (7 dígitos `15xxxxx`), consistência com nome normalizado e `ValorRecolhido > 0`; executar decisão formal sobre as `23` linhas duplicadas exatas (`DEC-005`) antes de agregar ou persistir em Parquet validado por Pandera.
  - *IBGE:* ler `PIB dos Municípios - base de dados 2010-2021.txt` diretamente do ZIP por larguras fixas oficiais; filtrar `Sigla da Unidade da Federação == "PA"` e `Ano` em `2018..2021`; validar unicidade da chave `(municipality_code, year)` (`576` linhas); multiplicar `PIB`, `VAB Indústria` e `VAB Total` por `1.000` (de mil reais para reais) mantendo `PIB per capita` em reais/hab.
- **Gold (Missão 05):** agregar a Silver da ANM por `(municipality_code, year)` somando `ValorRecolhido` (`cfem_revenue_brl`, `261` linhas); realizar `LEFT JOIN` partindo das `576` linhas da Silver do IBGE pela chave composta `(municipality_code, year)`; calcular `industry_share_pct = 100 * industry_gva_brl / total_gva_brl` (com guarda para `total_gva_brl > 0`); manter `cfem_revenue_brl` como nulo nos `315` município-anos sem registro na ANM; gerar dicionário e validação final.

## 10. Mapeamento das colunas

Tabela Gold pretendida: `municipal_mining_economy` (chave composta: `municipality_code` + `year`).

| Coluna da Gold | Tipo pretendido | Origem real | Transformação / unidade | Cobertura esperada (PA 2018–2021) |
|---|---|---|---|---|
| `municipality_code` | `string` (7 dígitos) | IBGE pos. 47 (`Código do Município`) / ANM `CodigoMunicipio` | Texto de 7 dígitos preservando zeros/prefixo `15` | 576 / 576 (100%) |
| `municipality_name` | `string` | IBGE pos. 55 (`Nome do Município`) | Remoção de espaços excedentes | 576 / 576 (100%) |
| `year` | `int64` | IBGE pos. 1 (`Ano`) / ANM `Ano` | Inteiro `2018..2021` | 576 / 576 (100%) |
| `cfem_revenue_brl` | `float64` (nullable) | ANM `ValorRecolhido` | Soma anual por `(CodigoMunicipio, Ano)` em R$ (vírgula -> ponto) | 261 não nulos (45,31%), 315 nulos |
| `gdp_brl` | `float64` | IBGE pos. 935 (`PIB`, R$ 1 000) | Valor publicado × `1.000` -> R$ | 576 / 576 (100%) |
| `gdp_per_capita_brl` | `float64` | IBGE pos. 954 (`PIB per capita`, R$ 1,00) | Valor publicado em R$/hab. | 576 / 576 (100%) |
| `industry_gva_brl` | `float64` | IBGE pos. 840 (`VAB da Indústria`, R$ 1 000) | Valor publicado × `1.000` -> R$ | 576 / 576 (100%) |
| `total_gva_brl` | `float64` | IBGE pos. 897 (`VAB total`, R$ 1 000) | Valor publicado × `1.000` -> R$ | 576 / 576 (100%) |
| `industry_share_pct` | `float64` | Derivada na Gold | `100.0 * industry_gva_brl / total_gva_brl` | 576 / 576 (100%, variação obs.: `1,11%` a `93,83%`) |

## 11. Quantidade estimada de registros da Gold

- **Total de linhas da tabela `municipal_mining_economy`:** exatamente **`576` registros** (`144` municípios do Pará × `4` anos: 2018, 2019, 2020 e 2021).
- **Registros com arrecadação de CFEM pareada (`cfem_revenue_brl` preenchido):** **`261` registros** (`63` em 2018, `65` em 2019, `63` em 2020 e `70` em 2021), correspondentes a `78` municípios distintos.
- **Registros sem ocorrência na CFEM no ano (`cfem_revenue_brl` nulo):** **`315` registros** (`81` em 2018, `79` em 2019, `81` em 2020 e `74` em 2021).
- **Cardinalidade verificada:** `N:1` da ANM para `(municipality_code, year)` na agregação e `1:1` entre a ANM agregada e o IBGE no `LEFT JOIN`, com `0` registros órfãos da ANM.

## 12. Testes e validações

- **Validação estrutural e de código (`make check`):** executada após todas as edições da Missão 02 — `ruff check .` (`All checks passed!`), `pip check` (`No broken requirements found`), `ruff format --check .`, `pytest` (`18 passed`) e `python -m mineracao_economia_para.pipeline --check` (código de saída `0`).
- **Validação empírica das fontes:** scripts executados no ambiente `.venv` (Python 3.12.16, Pandas 3.1.2) sobre os arquivos reais baixados em `data/metadata/local/mission_02/`, confirmando hashes SHA-256, comprimentos de linha do TXT (`1.256` bytes em todas as `66.825` linhas), ausência de falhas de parsing numérico e correspondência de `100%` dos códigos e nomes no Pará.
- **Validação documental:** conferência programática do CSV [operational_decisions.csv](../decisions/operational_decisions.csv) (UTF-8, 12 colunas em todas as linhas) e dos links relativos entre relatórios, fichas e catálogo.
- **Diferença entre execução local e remota:** todas as coletas e verificações desta missão foram executadas localmente em macOS arm64; a execução da CI remota no GitHub Actions ocorre após o push para `main`.

## 13. Commits e situação do GitHub

- Ponto de partida da retomada: `2cd32c6` em `main` (`origin/main`).
- Os commits da Missão 02 foram organizados por responsabilidade (documentação das fontes/decisões e relatório/fechamento da missão) com mensagens no padrão Conventional Commits e push não destrutivo para `https://github.com/KayuryC/mineracao-economia-para.git`.
- Os arquivos brutos baixados para avaliação permanecem exclusivamente em `data/metadata/local/mission_02/`, diretório ignorado pelo `.gitignore`, mantendo o repositório livre de datasets volumosos.

## 14. Limitações e pendências

- **Fato verificado vs suposição:** todos os números de linhas, colunas, nulos, somas, hashes e correspondências reportados neste documento foram medidos diretamente nos arquivos baixados em `06/12/2026`. Permanece como *pendência/decisão futura* (não verificável apenas pelo CSV público) saber se as `23` linhas idênticas na ANM são duplicatas de extração ou guias distintas com mesma `DataCriacao`.
- **Dicionário PDF legado da ANM indisponível:** `app.anm.gov.br` retornou HTTP 502; mitigado pelo arquivo `metadados-cfem.ods` (`200 OK`) e pela inspeção direta do CSV real.
- **Bloqueio Cloudflare em página institucional do IBGE:** `ibge.gov.br/termos-de-uso.html` retornou HTTP 403; mitigado pela confirmação da política de dados abertos e acesso direto sem restrições via `ftp.ibge.gov.br`.
- **Pendências para aprovação do PO:**
  1. Aprovação formal da seleção das duas fontes (ANM + IBGE) para liberar a **Missão 03 (Bronze)**.
  2. Ciência prévia sobre o tratamento de `cfem_revenue_brl` nulo para os `315` município-anos sem registro na CFEM e sobre a análise de sensibilidade das `23` duplicatas exatas na Missão 04.
  3. Mantém-se a pendência externa da Missão 01 referente ao esclarecimento com o professor sobre o formato final de apresentação da Gold (notebook vs dashboard).

## 15. Explicação didática para apresentação acadêmica

Na Missão 02, saímos da leitura dos manuais e fomos testar os arquivos reais publicados pelos órgãos públicos. Esse passo é essencial em Ciência de Dados porque a documentação nem sempre descreve exatamente o que está dentro do arquivo. Ao abrir o CSV da ANM, descobrimos duas diferenças importantes: o arquivo usa vírgula em vez de ponto e vírgula para separar as colunas, e uma atualização recente da ANM incluiu o código IBGE de 7 dígitos de cada município (`CodigoMunicipio`), algo que o dicionário em PDF antigo ainda não mostrava.

Também verificamos que o arquivo da ANM traz cada recolhimento separado — um município grande como Parauapebas ou Itaituba pode ter milhares de linhas por ano — enquanto o arquivo do IBGE traz exatamente uma linha por município e ano, em formato de texto com posições fixas. Ao testar a ligação entre as duas bases no Pará entre 2018 e 2021, todos os 78 municípios que registraram CFEM bateram exatamente 1 para 1 com o IBGE, tanto pelo código quanto pelo nome sem acentos e maiúsculas. Por fim, vimos que 66 municípios paraenses não aparecem em nenhum dos quatro anos na arrecadação da CFEM, e mantivemos essa ausência explícita em vez de chutá-la como zero.

## 16. Cinco possíveis perguntas do professor e respectivas respostas

1. **Por que vocês não preencheram com zero os 315 município-anos que não aparecem na base da ANM?**
   Porque ausência de registro não é sinônimo comprovado de arrecadação zero. Verificamos que a ANM não registra nenhuma linha com valor zero e ainda possui 208 recolhimentos globais em 2018–2021 sem identificação de UF e município (`CodigoMunicipio = 0`). Manter esses 315 casos como ausentes explícitos evita misturar "zero real" com "não informado ou não tributado", preservando a transparência da Gold.

2. **Se um município tem milhares de linhas por ano na ANM, isso não gera duplicidade ao juntar com o IBGE?**
   Não se agregarmos corretamente antes da junção. Cada linha da ANM representa um recolhimento (por mês, processo, empresa e substância). Ao somar `ValorRecolhido` por `(CodigoMunicipio, Ano)` na preparação para a Gold, reduzimos a base da ANM de `25.228` recolhimentos para `261` pares município-ano únicos, garantindo uma junção `1:1` com a tabela anual do IBGE sem inflar o PIB.

3. **Como vocês garantiram que as unidades monetárias do IBGE e da ANM são compatíveis?**
   Conferimos o PDF oficial de leiaute incluído dentro do próprio ZIP do IBGE e fizemos uma prova aritmética nos dados do Pará: o PIB, o VAB da Indústria e o VAB total são publicados em milhares de reais (`R$ 1 000`), enquanto o PIB per capita já está em reais por habitante (`R$ 1,00`). Dividindo `PIB * 1.000` pelo `PIB per capita` em Belém (2021) obtemos ~1,51 milhão de habitantes, confirmando empiricamente quais colunas devem ser multiplicadas por `1.000` na Silver para ficarem em reais como a CFEM.

4. **Vocês encontraram algum erro ou limitação nos arquivos reais que a documentação não mostrava?**
   Sim. O arquivo `metadados-cfem.ods` da ANM informa que o CSV usa ponto e vírgula, mas o arquivo real usa vírgula; a coluna `CPF_CNPJ` expõe CPFs sem mascaramento (que descartaremos na Silver); e há 23 linhas excedentes idênticas nas 14 colunas no Pará entre 2018 e 2021 (impacto de R$ 57,2 mil em R$ 11,41 bilhões, ou 0,00050%), registradas em `DEC-005` para análise de sensibilidade na Missão 04 porque não existe um ID único da guia no CSV.

5. **Por que usar um arquivo TXT posicional do IBGE de 2010–2021 em vez de buscar outra fonte mais recente?**
   Porque a edição de referência 2021 do PIB dos Municípios do IBGE é a publicação mais recente que traz a decomposição setorial do VAB (necessária para calcular a participação da indústria na H3) cobrindo todo o período aprovado de 2018 a 2021, e o arquivo TXT vem acompanhado do PDF oficial com a posição exata de cada campo, garantindo leitura reproduzível sem dependência de planilhas pesadas.
