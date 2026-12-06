# Histórico de mudanças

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
