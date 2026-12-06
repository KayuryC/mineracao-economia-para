# Mineração e Economia Municipal no Pará

Projeto acadêmico da disciplina de Ciência de Dados sobre mineração e economia municipal no Pará. A pergunta proposta é **“Qual é a relação entre a arrecadação da CFEM e os indicadores econômicos dos municípios do Pará entre 2018 e 2021?”** O desenho prevê comparar municípios dentro de cada ano pelo PIB total, pelo PIB per capita e pela participação da indústria no valor adicionado bruto. A pergunta, o recorte e as três hipóteses aguardam aprovação científica do Product Owner. [Desenho da pesquisa](docs/research/research_design.md) · [Hipóteses v1.0](docs/research/research_hypotheses.md)

## O que já pode ser executado

O pacote executa integralmente o pipeline Medallion (**Bronze**, **Silver** e **Gold**), preservando os originais em `data/bronze/`, padronizando as bases em `data/silver/` e gerando a tabela analítica `data/gold/municipal_mining_economy.parquet` (`576` linhas × `9` colunas) com [dicionário documentado](docs/data_dictionary/municipal_mining_economy.md). Consulte os relatórios da [Missão 03](docs/missions/mission_03_report.md), [Missão 04](docs/missions/mission_04_report.md) e [Missão 05](docs/missions/mission_05_report.md).

## Entregáveis acadêmicos

| Entregável | Localização |
|---|---|
| Documento de pesquisa | [docs/research/research_report.md](docs/research/research_report.md) |
| Pipeline reproduzível | [src/](src/) e [instruções de instalação e execução](#instalação) |
| Gold documentada | [Notebook descritivo](notebooks/municipal_mining_economy.ipynb) e [dicionário de dados](docs/data_dictionary/municipal_mining_economy.md) |
| Registro de decisões | [docs/decisions/operational_decisions.csv](docs/decisions/operational_decisions.csv) |

Guia de estudo para apresentação oral: [docs/presentation_guide.md](docs/presentation_guide.md).

## Percurso acadêmico

A pesquisa deverá explicitar espaço e tempo, examinar exatamente três hipóteses testáveis e integrar as duas bases públicas propostas em uma tabela Gold principal. Os quatro entregáveis são o documento de pesquisa com fundamentação bibliográfica, o pipeline reexecutável, a Gold documentada e o registro de decisões. Cada tabela Gold terá dicionário e vínculo com as hipóteses examináveis. Consulte os [requisitos acadêmicos](docs/requirements/academic_requirements.md).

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

As fontes selecionadas na Missão 02 são a arrecadação da CFEM por local de extração (ANM) e o PIB dos Municípios com abertura setorial (IBGE). A integridade dos arquivos, os termos de uso, o recorte 2018–2021 no Pará e a compatibilidade territorial 1:1 foram verificados nos dados reais, aguardando aprovação do PO para a implementação da Bronze na Missão 03. Consulte o [catálogo](docs/datasets/source_catalog.md), as [referências](docs/references.md), o [relatório da Missão 01](docs/missions/mission_01_report.md) e o [relatório da Missão 02](docs/missions/mission_02_report.md).

## Instalação

Requer Git, CPython 3.12 com `venv` e acesso à rede para instalar as dependências. Execute na raiz do clone. GNU Make é opcional.

```sh
git clone https://github.com/KayuryC/mineracao-economia-para.git
cd mineracao-economia-para
make install
make check
make bronze
make silver
make gold
make pipeline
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
python -m mineracao_economia_para.pipeline --stage bronze
python -m mineracao_economia_para.pipeline --stage silver
python -m mineracao_economia_para.pipeline --stage gold
python -m mineracao_economia_para.pipeline --stage all
```

| Comando | Efeito ou equivalente com a venv ativa |
|---|---|
| `make install` | Cria ou reutiliza a venv, instala dependências de desenvolvimento e verifica conflitos |
| `make test` | `python -m pytest` |
| `make lint` | `python -m ruff check .` |
| `make format` | `python -m ruff format .` |
| `make check` | Executa pip check, lint, conferência do formato, testes e verificação estrutural |
| `make bronze` | `python -m mineracao_economia_para.pipeline --stage bronze` |
| `make silver` | `python -m mineracao_economia_para.pipeline --stage silver` |
| `make gold` | `python -m mineracao_economia_para.pipeline --stage gold` |
| `make pipeline` | Executa Bronze, Silver e Gold sequencialmente |
| `make notebook` | `python -m notebook notebooks/municipal_mining_economy.ipynb` |

A verificação emite eventos JSON em stderr. Código 0 indica estrutura válida, 1 indica falha de configuração ou estrutura e 2 indica uso inválido da CLI. Na instalação editável, a raiz é descoberta pelo pacote. Use `--root CAMINHO` para verificar outro checkout. Exporte `PROJECT_LOG_LEVEL` para ajustar o log, conforme `.env.example`.

## Qualidade, reprodutibilidade e desenvolvimento

Preserve cada arquivo Bronze e sua origem. Registre previamente a hipótese operacional para exclusões, imputações, junções e agregações. Conserve evidências, alternativas e hipóteses refutadas. Na Silver, valide tipos e chaves. Na Gold, declare granularidade e cardinalidade. Consulte o [registro de decisões](docs/decisions/README.md).

Em uma instalação limpa (`make install && make pipeline`), a camada Bronze baixa os arquivos diretamente das fontes oficiais (`CFEM_Arrecadacao_2017_2021.csv` da ANM e `base_de_dados_2010_2021_txt.zip` do IBGE) e valida os checksums SHA-256 de referência (`f954fd91...` e `d83d0d2c...`) registrados em [sources.yaml](config/sources.yaml) e [bronze_manifest.json](data/metadata/bronze_manifest.json). Caso algum órgão publique revisão posterior na origem, o pipeline preserva o novo arquivo sem sobrescrever snapshots existentes e sinaliza a divergência no manifesto (`matches_reference_snapshot: false`). Não publique os arquivos Bronze no Git, pois o CSV da ANM contém `CPF_CNPJ` sem mascaramento (descartado na leitura da Silver).

As dependências diretas são declaradas em `pyproject.toml`. Os dois arquivos de instalação usam a mesma resolução de versões diretas e transitivas em `constraints.txt`. Para instalar apenas a base, use `python -m pip install -r requirements.txt`. Os testes executam localmente com entradas controladas. Dados e artefatos gerados ficam fora do Git. Metadados selecionados e revisados podem ser versionados.

## Situação da entrega (v1.0.0) e escopo

As Missões 00 a 08 estão concluídas (`COMPLETED` no [roadmap](ROADMAP.md)), com a entrega consolidada em [mission_08_report.md](docs/missions/mission_08_report.md). Diante da divergência no enunciado da disciplina sobre o formato final de apresentação (notebook vs dashboard/app), adotou-se o notebook descritivo [municipal_mining_economy.ipynb](notebooks/municipal_mining_economy.ipynb) sem testes estatísticos, modelos preditivos ou dashboards web.

Para desenvolver ou revisar, leia a [constituição do projeto](AGENTS.md), siga o [guia de contribuição](CONTRIBUTING.md) e execute `make check` antes de propor mudanças.
