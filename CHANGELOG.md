# Histórico de mudanças

## 1.0.0 — 2026-12-06

Versão final de entrega acadêmica consolidando todas as missões (00 a 08):

- Auditoria integral dos requisitos acadêmicos, validação do pipeline em checkout isolado limpo (`git archive HEAD`), verificação do histórico Git contra exposição de dados brutos ou pessoais e registro final em `docs/missions/mission_08_report.md`.
- Documentação no `README.md` dos procedimentos de obtenção, verificação SHA-256 e tratamento de eventuais atualizações nas fontes oficiais.

## Alterações desde 0.1.0 — Missão 07 (2026-12-06)

- Consolidado o documento científico final em `docs/research/research_report.md` (21 seções, cinco referências verificadas, hipóteses H1–H3 v1.0 preservadas).
- Criado o guia didático de apresentação acadêmica em `docs/presentation_guide.md` (roteiro de ~10 minutos e 15 perguntas e respostas).
- Adicionada a seção `Entregáveis acadêmicos` ao `README.md` com links relativos funcionais e auditadas as 13 decisões em `docs/decisions/operational_decisions.csv` (`docs/missions/mission_07_report.md`).

## Alterações desde 0.1.0 — Missão 06 (2026-12-06)

- Criado e executado o notebook descritivo `notebooks/municipal_mining_economy.ipynb` com as 10 seções acadêmicas, 4 gráficos Plotly alimentados exclusivamente pela Gold, dicionário de dados, relação com H1–H3 e limitações.
- Atualizados `Makefile` (`make notebook` apontando diretamente para o notebook final) e `notebooks/README.md`.
- Registrada a entrega técnica no relatório `docs/missions/mission_06_report.md` mantendo documentada a escolha pelo notebook descritivo diante da divergência do enunciado sobre dashboards.

## Alterações desde 0.1.0 — Missão 05 (2026-12-06)

- Implementada a camada Gold via DuckDB (`src/mineracao_economia_para/gold/build.py`) integrando `ibge_pib_municipios.parquet` e `anm_cfem.parquet` por `LEFT JOIN` em `(municipality_code, year)`.
- Gerado `data/gold/municipal_mining_economy.parquet` (`576` registros × `9` colunas, `261` com CFEM e `315` nulos preservados, reconciliação integral de R$ 11.411.587.924,52) e manifesto `data/metadata/gold_manifest.json`.
- Criado o dicionário completo da Gold em `docs/data_dictionary/municipal_mining_economy.md` com mapeamento às hipóteses H1, H2 e H3.
- Adicionados testes da Gold e do fluxo completo `--stage all` (`tests/test_gold.py`), alvos `make gold` e `make pipeline`, decisões `DEC-012` e `DEC-013` e relatório `docs/missions/mission_05_report.md`.

## Alterações desde 0.1.0 — Missão 04 (2026-12-06)

- Implementada a camada Silver (`src/mineracao_economia_para/silver/{anm,ibge}.py`) e os schemas Pandera (`src/mineracao_economia_para/validation/schemas.py`).
- Gerados `data/silver/anm_cfem.parquet` (261 município-anos, descarte de `CPF_CNPJ` na leitura e reconciliação exata de R$ 11.411.587.924,52) e `data/silver/ibge_pib_municipios.parquet` (576 município-anos com conversão para reais de PIB e VABs).
- Adicionados testes offline da Silver (`tests/test_silver.py`), alvo `make silver`, `--stage silver`, manifesto `data/metadata/silver_manifest.json` e relatório `docs/missions/mission_04_report.md`.
- Registradas e verificadas as decisões `DEC-009` a `DEC-011` em `docs/decisions/operational_decisions.csv`.

## Alterações desde 0.1.0 — Missão 03 (2026-12-06)

- Formalizada a aprovação das fontes ANM e IBGE em `config/sources.yaml`, `config/project.yaml` e `ROADMAP.md`.
- Implementada a ingestão da camada Bronze (`src/mineracao_economia_para/bronze/ingest.py`) com leitura das URLs configuradas, reaproveitamento verificado dos arquivos da Missão 02, download HTTP em streaming com tratamento de falhas, proteção contra sobrescrita silenciosa e geração de `data/metadata/bronze_manifest.json`.
- Estendida a CLI (`--stage bronze`) e adicionado o alvo `make bronze`.
- Adicionados nove testes automatizados offline para a Bronze em `tests/test_bronze.py` e registradas as decisões `DEC-006` a `DEC-008`.
- Validada a execução real e reexecução idempotente da Bronze com preservação dos hashes SHA-256 de referência e isolamento dos dados brutos via `.gitignore`.

## Alterações desde 0.1.0 — Missão 02 (2026-12-06)

- Realizada coleta diagnóstica e verificação de integridade (SHA-256, tamanho, encoding, delimitador e leiaute) dos arquivos oficiais da ANM (`CFEM_Arrecadacao_2017_2021.csv`) e do IBGE (`base_de_dados_2010_2021_txt.zip`).
- Preenchidas as fichas técnicas em `docs/datasets/anm_cfem.md` e `docs/datasets/ibge_pib_municipios.md` e atualizado o parecer de seleção em `docs/datasets/source_catalog.md`.
- Registradas e verificadas cinco hipóteses operacionais (`DEC-001` a `DEC-005`) em `docs/decisions/operational_decisions.csv`, documentando discrepâncias reais de metadados, cobertura de 261/576 município-anos e compatibilidade 1:1 para os 78 municípios do Pará com CFEM em 2018–2021.
- Documentados o diagnóstico completo, o mapeamento das colunas da Gold e o material didático no relatório `docs/missions/mission_02_report.md`.

## Alterações desde 0.1.0 — Missão 01 (2026-12-06)

- Registradas as regras de simplicidade acadêmica, transparência sobre IA e revisão de commits.
- Documentados a pergunta proposta, H1–H3 v1.0, as comparações anuais e o modelo conceitual da Gold.
- Identificados os recursos da ANM e do IBGE e verificadas as definições e unidades por documentação oficial. Reunidas cinco referências e material para a apresentação oral.

## 0.1.0 — 2026-12-06

- Criada a estrutura Medallion com diretórios locais e pacotes Python para Bronze, Silver, Gold e validação.
- Adicionados cadastro de candidatas, configuração de caminhos, logging JSON e CLI de verificação estrutural.
- Configurados instalação isolada com dependências fixadas, scripts POSIX e PowerShell, Makefile, Pytest, Ruff e workflow de CI.
- Registrados requisitos acadêmicos, pendência com o professor, quadro de hipóteses, ficha de dataset, registro operacional, documentação de arquitetura e roteiro de missões.
