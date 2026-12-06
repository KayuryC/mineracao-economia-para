# Relatório da Missão 06 — Analytical Presentation

**Status da missão:** Concluída em 6 de dezembro de 2026. Notebook descritivo final criado, executado de ponta a ponta sem erros e validado sobre `data/gold/municipal_mining_economy.parquet`.

## 1. Artefato entregue

- Notebook único: [municipal_mining_economy.ipynb](../../notebooks/municipal_mining_economy.ipynb) (`106.620` bytes com saídas executadas preservadas).
- Estrutura em 10 seções cobrindo identificação da pesquisa, fontes oficiais (ANM e IBGE), arquitetura do pipeline com contagens reais, carregamento da Gold, qualidade e cobertura (`576` registros, `144` municípios, `0` duplicatas, `315` nulos preservados na CFEM), 4 visualizações descritivas em Plotly, dicionário das 9 colunas, mapeamento às hipóteses H1–H3, 9 limitações explícitas e encerramento.

## 2. Validação da execução

- Execução integral via `nbconvert --to notebook --execute --inplace` utilizando o kernel Python 3.12 do ambiente virtual `.venv`.
- Todas as células de código executaram sem erros, gerando as tabelas de qualidade/cobertura e os 4 gráficos Plotly (`application/vnd.plotly.v1+json`):
  1. Municípios do Pará com e sem registro de CFEM por ano (2018–2021).
  2. Arrecadação anual registrada da CFEM no Pará em R$ correntes.
  3. Dez municípios do Pará com maior CFEM acumulada registrada na ANM (2018–2021).
  4. Dez municípios do Pará com maior PIB total em 2021 em R$ correntes.
- Verificações confirmadas: ausência de caminhos absolutos da máquina local, ausência de dados pessoais (`CPF_CNPJ`), ausência de números hardcoded nos gráficos, ausência de testes estatísticos ou gráficos inferenciais de H1–H3 e mensagem clara orientando executar `make pipeline` caso a Gold esteja ausente.

## 3. Decisão sobre formato de apresentação

- Diante da divergência registrada no enunciado acadêmico sobre apresentação via notebook versus dashboard/app e da exclusão de modelos/testes estatísticos, manteve-se o **notebook descritivo** como solução de menor risco, sem Streamlit nem dashboard web.

## 4. Abertura e testes

- Alvo `make notebook` atualizado no [Makefile](../../Makefile) e documentado em [notebooks/README.md](../../notebooks/README.md).
- `make check` aprovado após as alterações.
