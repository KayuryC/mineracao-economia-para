# Mineração e Economia Municipal no Pará

Projeto acadêmico da disciplina de Ciência de Dados sobre a relação entre mineração e desenvolvimento socioeconômico nos municípios paraenses. O objetivo é construir, com fontes públicas, uma base analítica cuja origem e transformações possam ser reconstituídas. O tema e o recorte espacial estão definidos. A pergunta, o período, as hipóteses e os indicadores aguardam aprovação do Product Owner.

## O que já pode ser executado

A versão 0.1.0 instala o pacote e verifica as configurações e os diretórios do projeto. As camadas de dados estão reservadas para missões posteriores. O [relatório da Missão 00](docs/missions/mission_00_report.md) reúne evidências de execução.

## Percurso acadêmico

A pesquisa deverá explicitar espaço e tempo, formular pelo menos três hipóteses testáveis e integrar pelo menos dois datasets públicos de fontes distintas. Os quatro entregáveis são o documento de pesquisa com fundamentação bibliográfica, o pipeline reexecutável, a Gold documentada e o registro de decisões. Cada tabela Gold terá dicionário e vínculo com as hipóteses examináveis. Consulte os [requisitos acadêmicos](docs/requirements/academic_requirements.md).

```mermaid
flowchart TD
    A[Fontes públicas] --> B[Bronze · arquivos originais imutáveis]
    B --> S[Silver · tipos, chaves e qualidade]
    S --> G[Gold · integração e indicadores]
    G --> N[Notebook descritivo]
    M[Metadados e registro de decisões] -.-> B
    M -.-> S
    M -.-> G
```

O desenho prevê Python, Requests para HTTP, Pandas e DuckDB para transformação e integração, Pandera para schemas e PyArrow para persistência em Parquet. Jupyter Notebook e Plotly servirão à documentação descritiva. Streamlit aguarda esclarecimento com o professor e aprovação do PO. O desenvolvimento utiliza Pytest, Ruff, Git, GitHub e GitHub Actions. Consulte a [arquitetura](docs/architecture/architecture.md).

## Organização

| Caminho | Uso |
|---|---|
| `config/` | Parâmetros estruturais e cadastro preliminar de fontes |
| `src/mineracao_economia_para/` | Verificação do ambiente, utilitários e pacotes das camadas |
| `data/{bronze,silver,gold}/`, `data/metadata/` | Dados locais por estágio e metadados de rastreabilidade |
| `docs/{research,requirements,datasets}/` | Desenho científico, requisitos e fichas de fontes |
| `docs/{architecture,decisions,data_dictionary,missions}/` | Arquitetura, decisões, documentação da Gold e evidências |
| `scripts/`, `tests/`, `.github/` | Instalação, testes e integração contínua |
| `notebooks/`, `app/`, `logs/` | Apresentação futura, interface condicionada e logs locais |

A ANM tem prioridade na investigação de CFEM, Anuário Mineral Brasileiro, produção, arrecadação e Cadastro Mineiro. IBGE, SIDRA, FAPESPA, Novo CAGED e RAIS são candidatos à integração. A Missão 02 verificará acesso, cobertura, termos e chaves. Consulte o [catálogo](docs/datasets/source_catalog.md) e os [portais oficiais](docs/references.md).

## Instalação

Requer Git, CPython 3.12 com `venv` e acesso à rede para instalar as dependências. Execute na raiz do clone. GNU Make é opcional.

```sh
git clone https://github.com/KayuryC/mineracao-economia-para.git
cd mineracao-economia-para
make install
make check
```

No macOS/Linux, o bootstrap procura `python3.12` no PATH. Use `PYTHON=/caminho/para/python3.12 make install` para indicar outro executável. No Windows com PowerShell e o launcher Python, execute `.\scripts\bootstrap.ps1` e ative o ambiente com `.\.venv\Scripts\Activate.ps1`.

### Sem Make

No macOS/Linux, use os comandos abaixo. No Windows, crie o ambiente com `py -3.12 -m venv .venv` e ative-o como indicado acima. Os comandos iniciados com `python -m` são iguais nas duas plataformas.

```sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m pip check
python -m ruff check .
python -m ruff format --check .
python -m pytest
python -m mineracao_economia_para.pipeline --check
```

| Comando | Efeito ou equivalente com a venv ativa |
|---|---|
| `make install` | Cria ou reutiliza a venv, instala dependências de desenvolvimento e verifica conflitos |
| `make test` | `python -m pytest` |
| `make lint` | `python -m ruff check .` |
| `make format` | `python -m ruff format .` |
| `make check` | Executa pip check, lint, conferência do formato, testes e verificação estrutural |
| `make notebook` | `python -m notebook notebooks/` |

A verificação emite eventos JSON em stderr. Código 0 indica estrutura válida, 1 indica falha de configuração ou estrutura e 2 indica uso inválido da CLI. Na instalação editável, a raiz é descoberta pelo pacote. Use `--root CAMINHO` para verificar outro checkout. Exporte `PROJECT_LOG_LEVEL` para ajustar o log, conforme `.env.example`.

## Qualidade, reprodutibilidade e desenvolvimento

Preserve cada arquivo Bronze e sua origem. Registre previamente a hipótese operacional para exclusões, imputações, junções e agregações. Conserve evidências, alternativas e hipóteses refutadas. Na Silver, valide tipos e chaves. Na Gold, declare granularidade e cardinalidade. Consulte o [registro de decisões](docs/decisions/README.md).

As dependências diretas são declaradas em `pyproject.toml`. Os dois arquivos de instalação usam a mesma resolução de versões diretas e transitivas em `constraints.txt`. Para instalar apenas a base, use `python -m pip install -r requirements.txt`. Os testes executam localmente com entradas controladas. Dados e artefatos gerados ficam fora do Git. Metadados selecionados e revisados podem ser versionados.

## Próximas etapas e contribuição

O roteiro passa por desenho científico (01), avaliação de fontes (02), Bronze (03), Silver (04), Gold (05), apresentação (06), documentação (07) e entrega (08). A apresentação preliminar será um notebook descritivo. A divergência sobre dashboards depende de esclarecimento formal do professor. O PO autoriza cada nova missão. Consulte o [roadmap](ROADMAP.md).

Para desenvolver, leia a [constituição do projeto](AGENTS.md), siga o [guia de contribuição](CONTRIBUTING.md) e execute `make check` antes de propor mudanças.
