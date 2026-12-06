# Relatório da Missão 04 — Silver Layer

**Status da missão:** Concluída em 6 de dezembro de 2026. Camada Silver implementada, testada e verificada sobre os snapshots Bronze aprovados da ANM e do IBGE.

## 1. Resumo do que foi implementado

- **Schemas e proteções ([schemas.py](../../src/mineracao_economia_para/validation/schemas.py)):** criação dos contratos Pandera `build_silver_anm_schema` e `build_silver_ibge_schema` (tipagem, códigos IBGE de 7 dígitos, intervalo de anos 2018–2021, unicidade de `(municipality_code, year)`, `total_gva_brl > 0`) e da guarda `validate_no_pii_columns`.
- **Tratamento da ANM ([anm.py](../../src/mineracao_economia_para/silver/anm.py)):** leitura seletiva apenas das 5 colunas necessárias (`Ano`, `UF`, `CodigoMunicipio`, `Município`, `ValorRecolhido`) após validação SHA-256 do CSV Bronze, descartando `CPF_CNPJ` na leitura; filtragem de `UF = PA` e `2018–2021`; conversão decimal em `Decimal` exato; preservação das 25.228 linhas e agregação por `(municipality_code, year)` com gravação atômica em `data/silver/anm_cfem.parquet`.
- **Tratamento do IBGE ([ibge.py](../../src/mineracao_economia_para/silver/ibge.py)):** leitura em stream do TXT posicional diretamente dentro do ZIP Bronze (sem descompactar em disco e sem alterar a Bronze) conforme as posições do PDF oficial; filtragem de `PA` e `2018–2021`; multiplicação exata via `Decimal` por `1.000` para `gdp_brl`, `industry_gva_brl` e `total_gva_brl`, mantendo `gdp_per_capita_brl` em reais/hab.; gravação atômica em `data/silver/ibge_pib_municipios.parquet`.
- **Orquestração e CLI ([silver/\_\_init\_\_.py](../../src/mineracao_economia_para/silver/__init__.py), [pipeline.py](../../src/mineracao_economia_para/pipeline.py), [Makefile](../../Makefile)):** verificação cruzada territorial entre ANM e IBGE (`0` chaves órfãs da ANM), geração de [silver_manifest.json](../../data/metadata/silver_manifest.json), comando `--stage silver` e alvo `make silver`.

## 2. Resultados reais obtidos

| Tabela Silver | Linhas Bronze | Linhas filtradas | Linhas Silver | Colunas | Chave única | Reconciliação / soma principal |
|---|---:|---:|---:|---:|---|---|
| `data/silver/anm_cfem.parquet` | `624.357` | `25.228` | `261` (`78` municípios) | `3` | `(municipality_code, year)` | `R$ 11.411.587.924,52` (diferença `R$ 0,00`) |
| `data/silver/ibge_pib_municipios.parquet` | `66.825` | `576` | `576` (`144` mun. × `4` anos) | `7` | `(municipality_code, year)` | Soma PIB: `R$ 818.567.168.478,00` |

- **Compatibilidade territorial na Silver:** todas as `261` combinações `(municipality_code, year)` da ANM correspondem `1:1` a registros do IBGE (`unmatched_anm_keys = 0`), restando `315` município-anos no IBGE sem registro correspondente de CFEM.
- **Valores negativos, zerados e ausentes:** `0` nulos nas duas saídas finais; `0` valores negativos ou zerados em `ValorRecolhido` no recorte; `0` valores `<= 0` nas métricas econômicas do IBGE.
- **Privacidade:** `CPF_CNPJ` não é lido nem persistido na Silver; os Parquet finais, logs e manifesto não contêm identificadores pessoais ou empresariais.

## 3. Duplicidades e decisões operacionais

Todas as três decisões pré-Silver foram registradas antes da execução e concluídas como `SUPPORTED` em [operational_decisions.csv](../decisions/operational_decisions.csv):

- **`DEC-009` (23 linhas excedentes idênticas na ANM):** os 21 grupos (44 linhas no total, 23 excedentes) somam `R$ 57.208,55` (`0,000501%` do total estadual). Sem identificador único de guia no CSV público, não há evidência suficiente para provar duplicação indevida em vez de recolhimentos/parcelamentos legítimos com mesmos atributos. As 25.228 linhas foram preservadas integralmente antes da agregação, documentando-se o impacto local potencial (até `2,68%` em São Miguel do Guamá 2021 e `1,93%` em Castanhal 2019).
- **`DEC-010` (Privacidade e precisão monetária na ANM):** leitura seletiva sem `CPF_CNPJ` e soma em `Decimal` exato com reconciliação ao centavo (`R$ 11.411.587.924,52`).
- **`DEC-011` (Unidades monetárias do IBGE):** multiplicação por `1.000` de PIB total, VAB da Indústria e VAB total (de `R$ 1 000` para `R$`), mantendo PIB per capita em `R$ 1,00`/hab.

## 4. Testes, reexecução e comandos

- **Testes automatizados ([test_silver.py](../../tests/test_silver.py)):** 4 testes offline com fixtures sintéticas cobrindo filtragem por UF/ano, descarte de `CPF_CNPJ`, preservação de recolhimentos idênticos, conversão de unidades do IBGE, bloqueio por corrupção na Bronze, bloqueio por município sem correspondência e CLI `--stage silver`.
- **Execução real e reexecução:** `make silver` executado duas vezes consecutivas sobre a Bronze real produziu resultados idênticos (`261` e `576` linhas) sem alterar os snapshots Bronze.
- **`make check`:** `ruff check .`, `pip check`, `ruff format --check .`, `pytest` (`31 passed`) e `pipeline --check` aprovados.

## 5. Limitações

- As `23` linhas excedentes idênticas na ANM permanecem preservadas por ausência de identificador único de guia na fonte original.
- A cobertura de `261/576` município-anos na ANM reflete a base de arrecadação registrada, mantendo `315` município-anos sem registro explícito para tratamento via `LEFT JOIN` na Gold (Missão 05).
