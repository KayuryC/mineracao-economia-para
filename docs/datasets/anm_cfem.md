# Ficha de dataset — ANM Arrecadação da CFEM (2017–2021)

Avaliação técnica realizada em 06/12/2026 (Missão 02) a partir do arquivo real obtido na fonte oficial da Agência Nacional de Mineração.

| Campo | Valor e evidência |
|---|---|
| Identificador do dataset | `anm_cfem_arrecadacao_2017_2021` (fonte `anm` em [config/sources.yaml](../../config/sources.yaml)) |
| Nome oficial | Compensação Financeira pela Exploração de Recursos Minerais (CFEM) — Arrecadação (`CFEM_Arrecadacao_2017_2021.csv`) |
| Órgão responsável | Agência Nacional de Mineração (ANM) — Gerência de Receitas (GEREC/SAR) |
| Fonte | Portal de Dados Abertos da ANM / Diretório oficial de arquivos CFEM |
| URL | Recurso direto: `https://dadosabertos.anm.gov.br/CFEM/CFEM_Arrecadacao_2017_2021.csv` · Diretório: `https://dadosabertos.anm.gov.br/CFEM/` · Metadados ODS: `https://dadosabertos.anm.gov.br/CFEM/metadados-cfem.ods` · Portal: `https://www.gov.br/anm/pt-br/acesso-a-informacao/dados-abertos/bases-de-dados` |
| Data de acesso | Coleta concluída em `2026-12-06T16:37:24.939621+00:00` (`2026-12-06 13:37:24 -03:00`). Cabeçalho HTTP `Last-Modified`: `Sun, 06 Dec 2026 09:03:15 GMT`. Atualização declarada no ODS: diária. |
| Licença ou termos de uso | Dados públicos publicados no âmbito do Plano de Dados Abertos da ANM (Decreto Federal nº 8.777/2016 e Lei de Acesso à Informação nº 12.527/2011), de reutilização pública livre mediante citação da fonte. O portal `gov.br` da ANM declara licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada para o conteúdo do portal; o arquivo CSV não embute cabeçalho de licença próprio. |
| Período disponível | 2017 a 2021 (ano de recolhimento): 2017 (113.176 linhas), 2018 (123.638), 2019 (125.912), 2020 (124.998) e 2021 (136.633). |
| Período selecionado | 2018 a 2021 (anos civis completos definidos no desenho científico). |
| Cobertura geográfica | Nacional (Brasil). No recorte `UF = PA` e `Ano` em 2018–2021: 25.228 linhas distribuídas em 78 municípios distintos do Pará (63 em 2018, 65 em 2019, 63 em 2020 e 70 em 2021; 261 pares município-ano). |
| Granularidade | Registro por recolhimento de CFEM (ano, mês, processo minerário, titular, substância, município da extração e data de geração da guia). Múltiplos recolhimentos legítimos por município e ano (entre 1 e 3.922 linhas por município-ano no PA 2018–2021; mediana de 24 a 31). |
| Formato original | CSV com codificação `Windows-1252` (`cp1252`), delimitador real vírgula (`,`), campos entre aspas duplas (`"`), separador decimal vírgula (`,`) e sem BOM. Tamanho: `83.918.433` bytes (~80,03 MiB). |
| Volume de linhas | Total do arquivo: `624.357` linhas de dados (+ 1 cabeçalho). Recorte `UF = PA` (2017–2021): `29.479` linhas. Recorte `UF = PA` (2018–2021): `25.228` linhas. |
| Volume de colunas | `14` colunas: `Ano`, `Mês`, `Processo`, `AnoDoProcesso`, `Tipo_PF_PJ`, `CPF_CNPJ`, `Substância`, `UF`, `CodigoMunicipio`, `Município`, `QuantidadeComercializada`, `UnidadeDeMedida`, `ValorRecolhido`, `DataCriacao`. |
| Chaves de integração | `CodigoMunicipio` (código IBGE de 7 dígitos, 100% preenchido e aderente a `15xxxxx` em PA 2018–2021) + `Ano`, com validação cruzada por `UF` e `Município` normalizado. |
| Variáveis relevantes | `Ano` (inteiro, ano de recolhimento), `UF` (texto, 2 letras), `CodigoMunicipio` (código 7 dígitos), `Município` (texto em caixa alta, exceto `Santa Izabel do Pará`), `ValorRecolhido` (numérico em reais — R$, formato decimal com vírgula). |
| Limitações conhecidas | 1) O `metadados-cfem.ods` documenta delimitador ponto e vírgula, mas o CSV real usa vírgula; 2) O dicionário PDF legado (`app.anm.gov.br/.../Dicionário de Dados - CFEM.pdf`) retornou HTTP 502 na verificação e não listava `CodigoMunicipio` nem `DataCriacao` (incluídos em `12/09/2025` no ODS); 3) `CPF_CNPJ` contém CPFs sem mascaramento (1.524 linhas `PF` no PA 2018–2021), exigindo descarte dessa coluna na Silver/Gold; 4) Nulos em `Processo`/`AnoDoProcesso` (1.010 no PA 2018–2021), `QuantidadeComercializada` (10) e `UnidadeDeMedida` (3, além de espaços finais em `"m3 "` e `"t  "`); 5) 23 linhas excedentes integralmente idênticas nas 14 colunas no PA 2018–2021 (R$ 57.208,55 ou 0,00050% do total) sem identificador único de guia; 6) 208 linhas globais em 2018–2021 (R$ 2.669.299,49) com `UF` e `Município` vazios e `CodigoMunicipio = 0`, não atribuíveis a qualquer UF; 7) O ano refere-se ao recolhimento, que pode diferir do período de extração, e valores estão em reais correntes. |
| Justificativa de seleção | Fonte primária oficial da arrecadação mineral no local de extração, indicada no desenho científico, com cobertura integral do período 2018–2021, 0 nulos nas colunas analíticas no Pará, presença verificada de `CodigoMunicipio` de 7 dígitos e 100% de compatibilidade territorial com os municípios do IBGE no Pará. |
| Hipóteses científicas atendidas | H1, H2 e H3 (`cfem_revenue_brl`, obtida pela soma anual de `ValorRecolhido` por município no Pará). |
| Método de extração | Download HTTP direto (`GET`) via `requests` com stream, registro de data/hora UTC, tamanho em bytes e checksum SHA-256 antes de persistência imutável na Bronze (a implementar na Missão 03). |
| Controle de integridade | SHA-256 verificado na coleta de 06/12/2026: `f954fd91d98a08e5627b32641defd8033f2afc52cf80df8a21f211c2cc16da26` (`83.918.433` bytes). |

## Mapeamento técnico das 14 colunas reais (`CFEM_Arrecadacao_2017_2021.csv`)

| # | Coluna real | Tipo bruto / formato | Vazios (global) | Vazios (PA 2018–2021) | Uso previsto na pesquisa |
|---|---|---|---|---|---|
| 1 | `Ano` | Texto numérico (`AAAA`) | 0 | 0 | Chave temporal (`year`) |
| 2 | `Mês` | Texto numérico (`1`–`12`) | 0 | 0 | Diagnóstico/auditoria; agregado para ano na Gold |
| 3 | `Processo` | Texto numérico (`NNNNNN`) | 9.070 | 1.010 | Não utilizado na Gold |
| 4 | `AnoDoProcesso` | Texto numérico (`AAAA`) | 9.070 | 1.010 | Não utilizado na Gold |
| 5 | `Tipo_PF_PJ` | Texto (`PF` / `PJ`) | 0 | 0 | Não utilizado na Gold |
| 6 | `CPF_CNPJ` | Texto numérico (11 ou 14 dígitos) | 0 | 0 | Descartar na Silver por minimização de dados pessoais |
| 7 | `Substância` | Texto em caixa alta (42 distintas no PA) | 0 | 0 | Diagnóstico descritivo; fora da Gold principal |
| 8 | `UF` | Texto (2 letras) | 220 | 0 | Filtro territorial (`UF == "PA"`) |
| 9 | `CodigoMunicipio` | Texto numérico (7 dígitos IBGE; `0` se sem UF) | 0 | 0 | Chave municipal (`municipality_code`) |
| 10 | `Município` | Texto (caixa alta; 1 exceção em caixa mista) | 220 | 0 | Validação cruzada do vínculo territorial |
| 11 | `QuantidadeComercializada` | Numérico com vírgula decimal | 458 | 10 | Não utilizado na Gold |
| 12 | `UnidadeDeMedida` | Texto com espaços finais (`g  `, `t  `, `m3 `, etc.) | 87 | 3 | Não utilizado na Gold |
| 13 | `ValorRecolhido` | Numérico em R$ com vírgula decimal | 0 | 0 | Soma anual -> `cfem_revenue_brl` |
| 14 | `DataCriacao` | Timestamp (`AAAA-MM-DD hh:mm:ss`) | 0 | 0 | Diagnóstico de guia/duplicidade; fora da Gold |
