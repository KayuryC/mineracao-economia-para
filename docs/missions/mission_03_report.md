# Relatório da Missão 03 — Bronze Layer

**Status da missão:** Concluída em 6 de dezembro de 2026. Camada Bronze funcional, testada e verificada sobre os arquivos reais da ANM e do IBGE, aguardando autorização expressa do Product Owner (PO) para iniciar a Missão 04 (Silver Layer).

## 1. O que foi implementado

- **Aprovação formal das fontes:** atualização de [config/sources.yaml](../../config/sources.yaml) para `status: approved` com URLs, formato, codificação e checksums SHA-256 de referência da Missão 02, além de atualização de `research.status: approved` em [config/project.yaml](../../config/project.yaml) e de Missão 02 para `COMPLETED` em [ROADMAP.md](../../ROADMAP.md).
- **Extensão compatível da configuração:** [settings.py](../../src/mineracao_economia_para/common/settings.py) passou a aceitar os status `candidate` e `approved` e a expor `load_sources()`, reutilizando o leitor YAML existente.
- **Módulo de ingestão da Bronze:** criação de [ingest.py](../../src/mineracao_economia_para/bronze/ingest.py) e exportação em [__init__.py](../../src/mineracao_economia_para/bronze/__init__.py) com funções simples e testáveis para:
  - Ler URLs e checksums diretamente de `config/sources.yaml`.
  - Reutilizar snapshots válidos já existentes em `data/bronze/{anm,ibge}/` sem novos downloads.
  - Reaproveitar os arquivos já baixados na Missão 02 em `data/metadata/local/mission_02/` após verificar integridade por SHA-256.
  - Baixar via `requests` em streaming quando necessário (ambiente limpo ou ausência local), tratando erros HTTP, timeouts, downloads vazios e downloads incompletos por divergência de `Content-Length`, com escrita atômica via arquivo temporário `.part`.
  - Preservar o arquivo ZIP original do IBGE sem descompactação na Bronze.
  - Impedir sobrescrita silenciosa caso um arquivo existente divirja do checksum esperado, e registrar divergências de atualização na origem sem corromper o controle de versão de referência.
  - Gerar o manifesto [bronze_manifest.json](../../data/metadata/bronze_manifest.json) com origem, formato, caminho relativo, tamanho em bytes, SHA-256, status, datas UTC de coleta/verificação e `Last-Modified` da fonte.
- **CLI e Makefile:** extensão de [pipeline.py](../../src/mineracao_economia_para/pipeline.py) com `--stage bronze` (mantendo `--check` operacional) e inclusão do alvo `make bronze` no [Makefile](../../Makefile).

## 2. Arquivos coletados e respectivos hashes

| Fonte | Arquivo em `data/bronze/` | Tamanho (bytes) | SHA-256 verificado | Status no manifesto | `Last-Modified` da origem |
|---|---|---|---|---|---|
| `anm` | `data/bronze/anm/CFEM_Arrecadacao_2017_2021.csv` | `83.918.433` | `f954fd91d98a08e5627b32641defd8033f2afc52cf80df8a21f211c2cc16da26` | `reused_mission_02_cache` -> `reused_bronze` | `Sun, 06 Dec 2026 09:03:15 GMT` |
| `ibge` | `data/bronze/ibge/base_de_dados_2010_2021_txt.zip` | `7.050.962` | `d83d0d2c2600f61f70ce0ff6d0584f5c2986e1102c43efcf5fa22698281e9df6` | `reused_mission_02_cache` -> `reused_bronze` | `Tue, 19 Dec 2023 13:00:01 GMT` |

Ambos os arquivos coincidem integralmente com os checksums de referência registrados na Missão 02.

## 3. Comandos de execução

Com o ambiente virtual configurado (`make install`):

```sh
make bronze
```

Ou diretamente sem Make:

```sh
.venv/bin/python -m mineracao_economia_para.pipeline --stage bronze
```

Verificação estrutural e suíte completa de qualidade:

```sh
make check
```

## 4. Evidências de reprodutibilidade

- **Primeira execução (`make bronze`):** validou por SHA-256 os dois arquivos locais da Missão 02 em `data/metadata/local/mission_02/`, copiou-os de forma atômica para `data/bronze/anm/` e `data/bronze/ibge/` sem repetir downloads externos e gravou [bronze_manifest.json](../../data/metadata/bronze_manifest.json) com `collected_at_utc` (`2026-12-06T17:05:32.933003+00:00` para ANM e `2026-12-06T17:05:33.028485+00:00` para IBGE).
- **Segunda execução (`make bronze`):** detectou os dois snapshots válidos em `data/bronze/`, registrou `status: "reused_bronze"`, preservou os mesmos timestamps `collected_at_utc` e confirmou com `shasum -a 256` que os hashes permaneceram idênticos.
- **Reprodução de snapshot específico vs reexecução em fonte atualizada:**
  - *Reproduzir o snapshot exato da pesquisa:* requer os arquivos cujos checksums coincidam com `expected_sha256` (`f954fd91...` e `d83d0d2c...`), garantindo que os números das camadas Silver e Gold reflitam exatamente o recorte congelado em `06/12/2026`.
  - *Reexecutar em instalação nova com fonte atualizada na origem:* como a ANM atualiza o CSV diariamente, um clone novo em data posterior pode receber um arquivo com novo SHA-256. O pipeline não mascara essa diferença: grava o arquivo baixado, sinaliza `matches_reference_snapshot: false` e `status: "downloaded_diverged"` no manifesto e emite aviso em log (`WARNING`), permitindo identificar claramente se uma diferença futura decorre de atualização da fonte pública.

## 5. Decisões operacionais

As três novas hipóteses da Missão 03 (`DEC-006`, `DEC-007` e `DEC-008`) foram abertas previamente e verificadas em [operational_decisions.csv](../decisions/operational_decisions.csv):

| ID | Premissa verificada | Resultado | Status |
|---|---|---|---|
| `DEC-006` | Reaproveitamento íntegro dos arquivos locais da Missão 02 | SHA-256 e tamanhos confirmados idênticos; cópia verificada sem novo download. | `SUPPORTED` |
| `DEC-007` | Idempotência e preservação na reexecução da Bronze | Segunda execução retornou `reused_bronze`, manteve hashes e preservou o ZIP intacto. | `SUPPORTED` |
| `DEC-008` | Isolamento no Git e proteção de dados pessoais | `git status --ignored` confirmou `data/bronze/` e `data/metadata/local/` ignorados; manifesto e logs sem PII. | `SUPPORTED` |

## 6. Testes executados

- **Novos testes automatizados ([test_bronze.py](../../tests/test_bronze.py)):** 9 testes offline com arquivos temporários e mocks HTTP cobrindo cálculo de SHA-256 em blocos, reaproveitamento de cache local, reexecução idempotente, download simulado, divergência de hash na origem, erros HTTP (503), timeout, download incompleto/vazio com limpeza de temporários, bloqueio de sobrescrita silenciosa em caso de divergência local e execução da CLI `--stage bronze`.
- **Validação completa (`make check`):** `ruff check .` (`All checks passed!`), `pip check` (`No broken requirements found`), `ruff format --check .`, `pytest` (`27 passed, 0 failed`) e `pipeline --check` (saída `0`).
- **Privacidade e versionamento:** verificado com `git status --short --ignored` que `data/bronze/anm/`, `data/bronze/ibge/` e `data/metadata/local/` permanecem fora do Git; nem logs nem manifesto contêm dados de `CPF_CNPJ`.

## 7. Commits e situação do push

Os commits da Missão 03 foram estruturados por responsabilidade no padrão Conventional Commits a partir de `819c71f` e publicados de forma não destrutiva em `origin/main` (`https://github.com/KayuryC/mineracao-economia-para.git`), com árvore de trabalho limpa após o push e sem arquivos brutos versionados.

## 8. Limitações e pendências

- A execução real da coleta desta missão reaproveitou os snapshots validados na Missão 02 (coletados via HTTP no mesmo dia `06/12/2026`); o caminho de download HTTP completo em uma instalação limpa foi validado na coleta da Missão 02 e pelos testes automatizados com mocks em `tests/test_bronze.py`.
- O arquivo `CFEM_Arrecadacao_2017_2021.csv` na Bronze preserva a coluna original `CPF_CNPJ` (com CPFs sem mascaramento) por exigência de imutabilidade dos dados brutos; **essa coluna deverá ser descartada na camada Silver (Missão 04)** por não ser necessária à pesquisa.
- As camadas Silver e Gold permanecem não implementadas, aguardando autorização do PO para iniciar a **Missão 04**.

## 9. Explicação simples da Bronze para apresentação acadêmica

A camada Bronze funciona como o "cofre de documentos originais" do projeto. Em vez de alterar os arquivos logo após baixar, nós os guardamos exatamente como vieram da ANM (o CSV da CFEM) e do IBGE (o arquivo ZIP do PIB municipal), sem abrir o ZIP e sem apagar colunas. Para ter certeza de que nada foi corrompido no caminho, o código calcula uma "impressão digital" matemática de cada arquivo, chamada checksum SHA-256, e anota tudo em um manifesto (`bronze_manifest.json`) com a origem, a data e o tamanho.

Se rodarmos o comando `make bronze` outra vez, o programa confere essa impressão digital e percebe que os arquivos já estão corretos, evitando baixar dezenas de megabytes de novo sem necessidade. Além disso, os arquivos brutos ficam guardados apenas no computador local (fora do GitHub), protegendo o repositório contra arquivos pesados e evitando publicar CPFs presentes na tabela original da ANM, que serão removidos na etapa seguinte (Silver).
