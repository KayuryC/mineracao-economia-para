# Relatório da Missão 00 — Project Foundation

## 1. Resumo executivo

A versão 0.1.0 estabelece a base técnica e documental para a pesquisa sobre mineração e economia municipal no Pará. A instalação isolada, a leitura dos YAML e a validação dos diretórios foram executadas no macOS Apple Silicon. O catálogo mantém seis candidatas e o registro de decisões sobre dados contém apenas o cabeçalho. A fundação está pronta para revisão técnica pelo PO.

## 2. Status da missão

**COMPLETED.** Os 30 critérios de aceitação da fundação foram atendidos. A entrega aguarda aprovação do Product Owner.

## 3. Arquitetura implementada

Inventário de 53 arquivos destinados ao versionamento. O interpretador local em `.runtime/` e o ambiente `.venv/` ficam fora do Git.

```text
mineracao-economia-para/
├── .env.example
├── .github/
│   ├── pull_request_template.md
│   └── workflows/
│       └── ci.yml
├── .gitignore
├── .python-version
├── AGENTS.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── Makefile
├── README.md
├── ROADMAP.md
├── app/
│   └── README.md
├── config/
│   ├── project.yaml
│   └── sources.yaml
├── constraints.txt
├── data/
│   ├── bronze/
│   │   └── .gitkeep
│   ├── gold/
│   │   └── .gitkeep
│   ├── metadata/
│   │   └── .gitkeep
│   └── silver/
│       └── .gitkeep
├── docs/
│   ├── architecture/
│   │   └── architecture.md
│   ├── data_dictionary/
│   │   └── README.md
│   ├── datasets/
│   │   ├── dataset_template.md
│   │   └── source_catalog.md
│   ├── decisions/
│   │   ├── README.md
│   │   └── operational_decisions.csv
│   ├── missions/
│   │   └── mission_00_report.md
│   ├── references.md
│   ├── requirements/
│   │   └── academic_requirements.md
│   └── research/
│       ├── literature_review.md
│       ├── research_design.md
│       └── research_hypotheses.md
├── logs/
│   └── .gitkeep
├── notebooks/
│   └── README.md
├── pyproject.toml
├── requirements-dev.txt
├── requirements.txt
├── scripts/
│   ├── bootstrap.ps1
│   └── bootstrap.sh
├── src/
│   └── mineracao_economia_para/
│       ├── __init__.py
│       ├── bronze/
│       │   └── __init__.py
│       ├── common/
│       │   ├── __init__.py
│       │   ├── logging.py
│       │   ├── paths.py
│       │   └── settings.py
│       ├── gold/
│       │   └── __init__.py
│       ├── pipeline.py
│       ├── silver/
│       │   └── __init__.py
│       └── validation/
│           └── __init__.py
└── tests/
    ├── __init__.py
    ├── conftest.py
    ├── test_paths.py
    ├── test_pipeline.py
    └── test_settings.py
```

## 4. Arquivos criados e responsabilidades

| Arquivos na árvore | Responsabilidade |
|---|---|
| README.md, AGENTS.md, ROADMAP.md, CHANGELOG.md, CONTRIBUTING.md | Entrada do projeto, regras permanentes, sequência de missões, histórico e contribuição. |
| .gitignore, .env.example, .python-version | Exclusões de artefatos, exemplo de nível de log e série Python esperada. |
| pyproject.toml, constraints.txt, requirements.txt, requirements-dev.txt | Empacotamento, ferramentas, resolução de versões e seletores de instalação. |
| Makefile, scripts/bootstrap.sh, scripts/bootstrap.ps1 | Comandos operacionais e criação de ambiente em POSIX e Windows. |
| .github/workflows/ci.yml, .github/pull_request_template.md | Verificações em push/PR para main e evidências solicitadas na revisão. |
| config/project.yaml, config/sources.yaml | Nome, caminhos portáveis e catálogo preliminar com campos pendentes. |
| src/.../pipeline.py, common/{paths,settings,logging}.py | CLI, resolução dos diretórios, configuração validada e eventos JSON. |
| Arquivos __init__.py em src/ e tests/ | Identificação dos pacotes e seus papéis. |
| tests/conftest.py e test_{settings,paths,pipeline}.py | Checkout temporário, configuração, estrutura e códigos de saída da CLI. |
| data/*/.gitkeep, logs/.gitkeep | Preservação dos diretórios vazios no clone. |
| docs/research/{research_design,research_hypotheses,literature_review}.md | Desenho de pesquisa, quadro H1–H3 e preparação da revisão bibliográfica. |
| docs/datasets/{source_catalog,dataset_template}.md | Catálogo preliminar e ficha de avaliação. |
| docs/decisions/{README.md,operational_decisions.csv} | Fluxo das hipóteses operacionais e registro CSV UTF-8. |
| docs/{architecture/architecture,requirements/academic_requirements,references}.md | Contratos das camadas, requisitos e referências oficiais. |
| docs/data_dictionary/README.md, notebooks/README.md, app/README.md | Estrutura do dicionário, apresentação preliminar e condicionante da interface. |
| docs/missions/mission_00_report.md | Inventário, resultados, aceite e pendências. |

## 5. Stack configurada

| Componente | Versão verificada | Uso |
|---|---|---|
| macOS arm64, Git, GNU Make | 27.2.1, 2.54.0 e 3.81 | Execução local e controle de versão |
| CPython, pip | 3.12.16 e 26.3 | Ambiente isolado e instalação |
| Pandas, DuckDB | 3.1.2 e 2.0.1 | Manipulação e SQL em missões futuras |
| PyArrow | 26.0.1 | Suporte a Apache Parquet importado |
| Pandera, Requests, PyYAML | 0.36.0, 2.34.2 e 6.0.4 | Schemas futuros, HTTP futuro e configuração atual |
| Pytest, Ruff | 9.2.0 e 0.17.6 | Testes, lint e formato |
| Jupyter Notebook, Plotly | 7.6.6 e 7.2.0 | Ambiente de apresentação futura |
| uv | 0.13.13 | Provisionamento isolado do Python e geração das restrições |
| GitHub Actions | checkout@v6, setup-python@v6 | Workflow da fundação em Linux e Windows |

Streamlit depende de aprovação. A versão de Parquet é uma propriedade de futuros arquivos de dados. A Missão 00 verificou o suporte da biblioteca.

## 6. Decisões técnicas

- O remoto estava vazio. O clone foi feito na raiz de trabalho e a branch principal é `main`.
- A máquina fornecia Python 3.9 e 3.11. Para atender à preferência por 3.12 sem instalação global, foi provisionado um interpretador local ignorado pelo Git. Um novo integrante pode usar seu próprio CPython 3.12.
- O pacote usa instalação editável para que a CLI encontre as configurações a partir de qualquer diretório. O parâmetro `--root` permite validar outro checkout.
- Foram adicionados `constraints.txt`, gerado para múltiplas plataformas a partir de `pyproject.toml`, e `tests/conftest.py`, que fornece diretórios temporários. As duas entradas de instalação compartilham a mesma resolução. PyYAML lê os arquivos de configuração.
- O notebook é a abordagem descritiva preliminar. O PO mantém as decisões sobre pergunta, período, indicadores, hipóteses e seleção das fontes.

## 7. Testes e validações

| Validação | Comando executado | Resultado | Evidência |
|---|---|---|---|
| Instalação local | `make install` | Aprovada | Pacote 0.1.0 instalado em modo editável em .venv. |
| Dependências | `make check` → `python -m pip check` | Aprovada | No broken requirements found. |
| Importações | `python -c` importando Pandas, Pandera/Pandas, PyArrow/Parquet, DuckDB, Requests, YAML, Notebook e Plotly | Aprovadas | Importações na venv e versões na seção 5. |
| Jupyter | `python -m notebook --version` | Aprovada | 7.6.6 |
| Linting | `make check` → `python -m ruff check .` | Aprovado | All checks passed! |
| Formatação | `make format` e `python -m ruff format --check .` | Aprovada | Código de saída 0. |
| Testes | `make check` → `python -m pytest` | **18 aprovados, 0 reprovados, 0 ignorados** | 7 de caminhos, 6 de configuração/importação e 5 da CLI. |
| Fundação | `python -m mineracao_economia_para.pipeline --check` | Aprovada | Evento JSON INFO, 5 diretórios, 6 fontes candidatas, camadas por implementar. |
| Instalação do zero | `git archive HEAD`, extração em diretório temporário, `make install` e `make check` | Aprovada | Nova venv criada pelo bootstrap, 18 testes aprovados e CLI com saída 0. |
| Revisão pré-commit | `git status`, `git diff --cached --check`, inventário e inspeção dos arquivos | Aprovada | 53 arquivos, links locais resolvidos, CSV de decisões com 12 colunas e zero linhas de dados. Nenhum dataset, arquivo grande ou padrão de segredo identificado. |
| Remoto inicial | `git ls-remote --symref` e `git clone` | Verificado | Nenhuma referência anunciada e Git confirmou repositório vazio. |

Os testes cobrem a CLI instalada a partir de outro diretório, YAML inválido, campos ausentes, caminhos externos e sobrepostos, fonte duplicada, arquivo no lugar de diretório, config ausente, log inválido e invocação sem ação. A situação do CI remoto consta na seção 8.

## 8. Estado do Git

- Branch local `main`. Remote `origin` em [KayuryC/mineracao-economia-para](https://github.com/KayuryC/mineracao-economia-para).
- Commit de fundação `87ba086be36844b2d5b2ea4d88e3f7d5ca6fc689`, com a mensagem `chore: initialize data science project foundation`.
- Push realizado com `git push -u origin main`. O Git confirmou a criação de `main` no remoto e o rastreamento de `origin/main`.
- Após esse push, `git status --short --branch` retornou apenas `## main...origin/main`, com diretório de trabalho limpo.
- CI remoto do commit de fundação aprovado em Ubuntu e Windows. Ambos concluíram instalação, pip check, Ruff, Pytest e verificação do pipeline. [Execução 47667672649](https://github.com/KayuryC/mineracao-economia-para/actions/runs/47667672649)
- O fechamento documental atualiza este relatório e o roadmap em um commit posterior. Consulte o histórico de `main` para identificar a revisão publicada.

## 9. Critérios de aceitação

- [x] Repositório oficial identificado e configurado.
- [x] Estrutura de diretórios criada.
- [x] Ambiente virtual configurado.
- [x] Dependências instaladas e verificadas.
- [x] README completo.
- [x] AGENTS.md completo.
- [x] ROADMAP.md criado.
- [x] CHANGELOG.md criado.
- [x] CONTRIBUTING.md criado.
- [x] Gitignore configurado.
- [x] Requisitos acadêmicos documentados.
- [x] Divergência de escopo registrada.
- [x] Arquitetura documentada.
- [x] Catálogo preliminar de fontes criado.
- [x] Documentação científica inicial criada.
- [x] Template de hipóteses científicas criado.
- [x] Template de documentação dos datasets criado.
- [x] Registro de decisões operacionais criado.
- [x] Configurações centralizadas.
- [x] Logging funcional.
- [x] Verificação inicial do pipeline funcional.
- [x] Testes automatizados implementados.
- [x] Testes executados com sucesso.
- [x] Linting executado com sucesso.
- [x] Formatação verificada.
- [x] GitHub Actions configurado.
- [x] Documentação de instalação reproduzível.
- [x] Primeiro commit criado.
- [x] Push realizado ou impedimento devidamente documentado.
- [x] Relatório da missão produzido.

## 10. Limitações e pendências

O sandbox exigiu acesso de rede autorizado para Git e instalação das dependências. O bootstrap POSIX e as verificações foram exercitados em macOS arm64. A validação remota é registrada separadamente. O PowerShell não estava disponível localmente. As versões de hipóteses e a bibliografia científica permanecem pendentes. Cabe ao PO esclarecer com o professor a divergência sobre o formato de apresentação da Gold.

## 11. Instruções de execução

Com Git e Python 3.12 disponíveis, execute na raiz do clone.

```sh
make install
make check
.venv/bin/python -m mineracao_economia_para.pipeline --check
```

Para Windows ou execução sem Make, siga os comandos de instalação, testes e verificação no [README](../../README.md#instalação). A suíte de testes e a CLI funcionam sem acesso a datasets ou credenciais.

## 12. Preparação para a próxima missão

A Missão 01 aguarda aprovação desta entrega e autorização expressa do PO. Ao iniciar, consultar o enunciado acadêmico, o quadro H1–H3, as pendências e o roadmap. Delimitar a pergunta e a estratégia bibliográfica antes de explorar resultados. Levar as escolhas de período, variáveis e hipóteses ao PO. Missões 01–08 seguem PENDING.
