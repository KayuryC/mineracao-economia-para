# Relatório Final de Entrega — Missão 08 (Quality Assurance & Final Delivery)

**Status final do projeto:** Concluído na versão **1.0.0** em 6 de dezembro de 2026. Todas as nove missões (00 a 08) atendem aos critérios técnicos e acadêmicos, permanecendo preservada apenas a divergência documental externa do enunciado sobre dashboards versus notebook descritivo.

## 1. Status final do projeto

- **Versão publicada:** `1.0.0` ([pyproject.toml](../../pyproject.toml), [CHANGELOG.md](../../CHANGELOG.md), [ROADMAP.md](../../ROADMAP.md)).
- **Estado geral:** `COMPLETED` para as Missões 00 a 08.
- **Escopo respeitado:** exatamente dois datasets públicos (ANM e IBGE), uma pergunta científica, três hipóteses v1.0 preservadas sem alteração, uma tabela Gold principal (`municipal_mining_economy`), arquitetura Bronze-Silver-Gold e um notebook descritivo final, sem Machine Learning, testes estatísticos das hipóteses ou dashboards web.

## 2. Resumo das nove missões

| Missão | Escopo executado | Status | Relatório |
|---|---|---|---|
| 00 · Project Foundation | Repositório, ambiente Python 3.12, YAML, logs JSON, testes e CI | `COMPLETED` | [mission_00_report.md](mission_00_report.md) |
| 01 · Research Design | Pergunta delimitada, H1–H3 v1.0, desenho Gold e 5 referências | `COMPLETED` | [mission_01_report.md](mission_01_report.md) |
| 02 · Data Discovery & Source Assessment | Coleta diagnóstica, SHA-256, qualidade e compatibilidade 1:1 | `COMPLETED` | [mission_02_report.md](mission_02_report.md) |
| 03 · Bronze Layer | Ingestão reproduzível, checksums, manifesto e isolamento Git | `COMPLETED` | [mission_03_report.md](mission_03_report.md) |
| 04 · Silver Layer | Limpeza, descarte de `CPF_CNPJ`, Decimal e conversão × 1.000 | `COMPLETED` | [mission_04_report.md](mission_04_report.md) |
| 05 · Gold Layer | DuckDB `LEFT JOIN`, `industry_share_pct` e dicionário | `COMPLETED` | [mission_05_report.md](mission_05_report.md) |
| 06 · Analytical Presentation | Notebook descritivo com 4 gráficos Plotly executado sem erros | `COMPLETED` | [mission_06_report.md](mission_06_report.md) |
| 07 · Scientific Documentation | Documento científico de 21 seções, auditoria CSV e guia oral | `COMPLETED` | [mission_07_report.md](mission_07_report.md) |
| 08 · Quality Assurance & Final Delivery | Auditoria final, validação isolada, revisão do histórico e v1.0.0 | `COMPLETED` | Este documento |

## 3. Checklist dos requisitos do professor

| Requisito | Evidência verificada | Situação |
|---|---|---|
| Pergunta de pesquisa delimitada | Pará, 2018–2021, registrada em [research_report.md](../research/research_report.md) | Atendido |
| Recorte no Pará e temporal explícito | `UF = PA`, `2018–2021` em [project.yaml](../../config/project.yaml) e código | Atendido |
| Três hipóteses testáveis | `H1`, `H2`, `H3` v1.0 com critérios em [research_hypotheses.md](../research/research_hypotheses.md) | Atendido |
| Dois datasets públicos de fontes distintas | ANM e IBGE avaliados e aprovados em [source_catalog.md](../datasets/source_catalog.md) | Atendido |
| Integração das fontes | `LEFT JOIN` DuckDB em `(municipality_code, year)` com `0` órfãos | Atendido |
| Fundamentação bibliográfica | Cinco referências oficiais verificadas em [references.md](../references.md) | Atendido |
| Camadas Bronze, Silver e Gold | Módulos em `src/mineracao_economia_para/{bronze,silver,gold}` | Atendido |
| Apresentação documentada da Gold | [municipal_mining_economy.ipynb](../../notebooks/municipal_mining_economy.ipynb) (solução adotada diante da divergência sobre dashboards) | Atendido com ressalva documentada |
| Dicionário de dados e mapeamento H1–H3 | [municipal_mining_economy.md](../data_dictionary/municipal_mining_economy.md) | Atendido |
| Registro de decisões operacionais | `DEC-001` a `DEC-013` completos em [operational_decisions.csv](../decisions/operational_decisions.csv) | Atendido |
| Reprodutibilidade e quatro entregáveis | Validação em checkout isolado e seção `Entregáveis acadêmicos` no [README.md](../../README.md) | Atendido |

## 4. Localização dos quatro entregáveis

1. **Documento de pesquisa:** [docs/research/research_report.md](../research/research_report.md)
2. **Pipeline reproduzível:** [src/mineracao_economia_para/](../../src/mineracao_economia_para/) e instruções no [README.md](../../README.md)
3. **Gold documentada:** [notebooks/municipal_mining_economy.ipynb](../../notebooks/municipal_mining_economy.ipynb) e [docs/data_dictionary/municipal_mining_economy.md](../data_dictionary/municipal_mining_economy.md)
4. **Registro de decisões:** [docs/decisions/operational_decisions.csv](../decisions/operational_decisions.csv)

## 5. Estrutura final do repositório

```text
mineracao-economia-para/
├── config/                        # Parâmetros da pesquisa e fontes aprovadas
├── data/{bronze,silver,gold}/     # Dados locais ignorados pelo Git (.gitkeep versionado)
├── data/metadata/                 # Manifestos bronze_manifest.json, silver_manifest.json, gold_manifest.json
├── docs/
│   ├── architecture/              # Contrato Medallion
│   ├── data_dictionary/           # Dicionário da Gold (municipal_mining_economy.md)
│   ├── datasets/                  # Fichas técnicas ANM/IBGE e parecer de seleção
│   ├── decisions/                 # Registro operacional (13 decisões)
│   ├── missions/                  # Relatórios das missões 00 a 08
│   ├── requirements/              # Matriz de requisitos e divergência sobre dashboards
│   ├── research/                  # Desenho, hipóteses, revisão e relatório científico final
│   └── presentation_guide.md      # Guia de estudo e roteiro de apresentação
├── notebooks/                     # municipal_mining_economy.ipynb (executado)
├── src/mineracao_economia_para/   # Pacote Python (bronze, silver, gold, validation, common, pipeline.py)
└── tests/                         # 36 testes offline (bronze, silver, gold, paths, settings, pipeline)
```

## 6. Resultado real do pipeline

- **Bronze ANM:** `CFEM_Arrecadacao_2017_2021.csv` (`83.918.433` bytes, `624.357` linhas, SHA-256 `f954fd91d98a08e5627b32641defd8033f2afc52cf80df8a21f211c2cc16da26`).
- **Bronze IBGE:** `base_de_dados_2010_2021_txt.zip` (`7.050.962` bytes, `66.825` linhas internas, SHA-256 `d83d0d2c2600f61f70ce0ff6d0584f5c2986e1102c43efcf5fa22698281e9df6`).
- **Silver ANM (`anm_cfem.parquet`):** `261` registros (`78` municípios, `2018–2021`), soma `R$ 11.411.587.924,52`, `0` colunas pessoais (`CPF_CNPJ` descartada na leitura).
- **Silver IBGE (`ibge_pib_municipios.parquet`):** `576` registros (`144` municípios × `4` anos), soma de PIB `R$ 818.567.168.478,00`.
- **Gold (`municipal_mining_economy.parquet`):** `576` registros e `9` colunas (`144` municípios/ano; `261` com CFEM — `63` em 2018, `65` em 2019, `63` em 2020, `70` em 2021 — e `315` nulos preservados), total CFEM `R$ 11.411.587.924,52` (diferença `R$ 0,00`), `industry_share_pct` de `1,1107%` a `93,8291%`.

## 7. Testes executados

- **`make check` após todas as alterações:** `ruff check .` (`All checks passed!`), `pip check` (`No broken requirements found`), `ruff format --check .` (`55 files already formatted`), `pytest` (`36 passed, 0 failed`) e `pipeline --check` (saída `0`).
- **Auditoria do histórico e arquivos:** inspeção dos `267` objetos e diffs do Git confirmou zero datasets brutos, zero Parquets, zero `.venv` e zero identificadores pessoais (`CPF_CNPJ`) versionados; `32` arquivos Markdown com links relativos válidos; `13` decisões operacionais válidas.

## 8. Resultado da execução do notebook

- `notebooks/municipal_mining_economy.ipynb` executado integralmente via `nbconvert --to notebook --execute --inplace` com o kernel Python 3.12 do `.venv` sobre a Gold gerada na validação final (`106.688` bytes, `0` erros, `4` gráficos Plotly renderizados em `application/vnd.plotly.v1+json`, zero caminhos absolutos locais e zero dados pessoais).

## 9. Evidências de reprodutibilidade

- **Dupla execução consecutiva (`make pipeline`):** ambas as rodadas reutilizaram os snapshots Bronze sem alterar os SHA-256 (`f954fd91...` e `d83d0d2c...`) e produziram o mesmo arquivo `data/gold/municipal_mining_economy.parquet` com SHA-256 idêntico (`c8550dd83b2eafc67dc511fa916ff28360fdc639d14146ce598dce89cb4c2cc0`).
- **Execução em checkout isolado:** extração limpa via `git archive HEAD` em diretório temporário com cópia somente-leitura dos snapshots aprovados executou `--stage all` do zero e produziu tabela Gold idêntica (`assert_frame_equal`).
- **Distinção de snapshots vs fontes vivas:** a reprodução exata dos números acima pressupõe os arquivos correspondentes aos hashes de referência de `06/12/2026`. Uma instalação nova que baixe versões futuras atualizadas dos portais da ANM ou do IBGE funcionará automaticamente e sinalizará eventual divergência de hash no manifesto Bronze.

## 10. Commits realizados

Sequência completa desde a fundação até a entrega `1.0.0` em `main`:

- Missão 00: `87ba086`, `ba5f891`
- Missão 01: `ca6a402`, `737d94a`, `6eccb2a`, `fd69bad`, `2cd32c6`
- Missão 02: `8bea9f2`, `819c71f`
- Missão 03: `cef0df7`, `9d63399`, `bd5ab00`, `c16dad3`
- Missão 04: `035b96c`, `002e7c2`, `26a06e8`
- Missão 05: `effc3f9`, `1e7f516`, `a9a8bee`
- Missão 06: `e98ed9a`, `b1b4430`, `4cc3f2a`
- Missão 07: `46cf22a`, `152aa01`, `3c972a3`
- Missão 08: commit final de entrega da versão `1.0.0` publicado após a criação deste relatório.

## 11. Situação do GitHub Actions

O workflow `.github/workflows/ci.yml` executa `pip check`, `ruff check .`, `ruff format --check .`, `pytest` e `pipeline --check` em `ubuntu-latest` e `windows-latest` a cada push em `main`. A verificação da execução correspondente ao push final da versão `1.0.0` consta na resposta de entrega ao Product Owner.

## 12. Limitações e pendências

- **Divergência externa do enunciado sobre dashboards:** mantida aberta para ciência do professor/PO; adotou-se o notebook descritivo sem dashboard web.
- **Cobertura parcial da CFEM (`315/576` nulos):** ausência de registro não equivale a arrecadação zero; `208` registros globais em 2018–2021 na ANM não possuem UF/município.
- **Duplicidades preservadas na ANM (`23` linhas, `0,000501%`):** mantidas por ausência de identificador único de guia na origem (`DEC-009`).
- **Preços correntes, escopo do VAB industrial e limite descritivo:** sem deflação, sem separação exclusiva da extrativa mineral no VAB e sem inferência causal ou testes estatísticos de H1–H3.

## 13. Instruções para instalação e execução

```sh
git clone https://github.com/KayuryC/mineracao-economia-para.git
cd mineracao-economia-para
make install
make check
make pipeline
```

No Windows ou sem Make, utilize os comandos equivalentes com `.venv` documentados no [README.md](../../README.md#sem-make).

## 14. Instruções para abrir o notebook

Após executar `make pipeline` para gerar `data/gold/municipal_mining_economy.parquet`:

```sh
make notebook
```

Ou manualmente: `.venv/bin/python -m notebook notebooks/municipal_mining_economy.ipynb`.

## 15. Arquivos prioritários para estudar antes da apresentação

1. [docs/presentation_guide.md](../presentation_guide.md) — Resumo didático, roteiro de 10 minutos e 15 perguntas/respostas.
2. [notebooks/municipal_mining_economy.ipynb](../../notebooks/municipal_mining_economy.ipynb) — Demonstração prática e visualizações.
3. [docs/research/research_report.md](../research/research_report.md) — Base científica e referências.
4. [docs/data_dictionary/municipal_mining_economy.md](../data_dictionary/municipal_mining_economy.md) — Dicionário e vínculo com H1–H3.
5. [docs/decisions/operational_decisions.csv](../decisions/operational_decisions.csv) — Justificativas de todas as 13 decisões operacionais.
