# Catálogo de fontes e parecer de seleção

A pesquisa utiliza exatamente dois datasets públicos de órgãos distintos, avaliados tecnicamente na Missão 02 em **6 de dezembro de 2026** a partir dos arquivos reais obtidos diretamente nos endereços oficiais.

## Parecer de seleção (Missão 02)

As duas fontes prioritárias cumprem todos os critérios acadêmicos e técnicos para responder à pergunta de pesquisa sobre o Pará entre 2018 e 2021:

1. **ANM — Arrecadação da CFEM (`CFEM_Arrecadacao_2017_2021.csv`)**: [Ficha técnica completa](anm_cfem.md)
2. **IBGE — PIB dos Municípios (`base_de_dados_2010_2021_txt.zip`)**: [Ficha técnica completa](ibge_pib_municipios.md)

**Recomendação ao PO:** aprovar a seleção definitiva dessas duas fontes para implementação da camada Bronze na Missão 03. Não há necessidade científica de uma terceira fonte.

## Resumo comparativo verificado

| Critério | ANM — CFEM Arrecadação | IBGE — PIB dos Municípios |
|---|---|---|
| URL de download verificada | `https://dadosabertos.anm.gov.br/CFEM/CFEM_Arrecadacao_2017_2021.csv` | `https://ftp.ibge.gov.br/Pib_Municipios/2021/base/base_de_dados_2010_2021_txt.zip` |
| Data/hora da coleta (UTC) | `2026-12-06T16:37:24.939621+00:00` | `2026-12-06T16:37:25.831439+00:00` |
| Tamanho (bytes) | `83.918.433` | `7.050.962` (ZIP) / `84.065.850` (TXT interno) |
| Checksum SHA-256 | `f954fd91d98a08e5627b32641defd8033f2afc52cf80df8a21f211c2cc16da26` | `d83d0d2c2600f61f70ce0ff6d0584f5c2986e1102c43efcf5fa22698281e9df6` (ZIP) |
| Formato e encoding | CSV (`cp1252`, separador `,`, aspas `"`, decimal `,`) | ZIP com TXT posicional de 1.256 bytes/linha (`cp1252`, decimal `.`) e PDF |
| Dimensão total | `624.357` linhas × `14` colunas | `66.825` linhas × `43` colunas |
| Recorte `PA`, 2018–2021 | `25.228` recolhimentos (`78` municípios, `261` município-anos) | `576` registros (`144` municípios × `4` anos) |
| Licenciamento / termos | Dados abertos (PDA/ANM, LAI nº 12.527/2011; portal gov.br em CC BY-ND 3.0) | Dados estatísticos abertos (PDA/IBGE, LAI nº 12.527/2011, uso público com citação) |

## Achados relevantes na comparação entre documentação e arquivos reais

- **Delimitador da ANM:** o arquivo `metadados-cfem.ods` da própria ANM descreve o CSV como separado por ponto e vírgula, porém a inspeção direta de `CFEM_Arrecadacao_2017_2021.csv` demonstrou delimitador **vírgula** com campos entre aspas duplas e vírgula como separador decimal.
- **Presença de `CodigoMunicipio` na ANM:** o dicionário PDF legado citado na Missão 01 (`app.anm.gov.br/.../Dicionário de Dados - CFEM.pdf`) retornou HTTP 502 nesta verificação e não trazia `CodigoMunicipio`. Entretanto, o arquivo `metadados-cfem.ods` (agora acessível em `https://dadosabertos.anm.gov.br/CFEM/metadados-cfem.ods`) registra a inclusão de `CodigoMunicipio` e `DataCriacao` em `12/09/2025`, confirmada nas 14 colunas reais do CSV.
- **Compatibilidade territorial plena:** todos os `78` municípios do Pará presentes na ANM (2018–2021) correspondem 1:1 tanto por `CodigoMunicipio` quanto por normalização simples de `Município` aos `144` municípios do Pará no IBGE, sem ambiguidades nem divergências ortográficas. Nos nomes brutos, `77` diferem apenas por caixa alta na ANM e `1` (`Santa Izabel do Pará`) coincide integralmente.
- **Cobertura e interpretação de ausências:** dos `576` município-anos do IBGE no Pará (2018–2021), `261` possuem recolhimentos na ANM e `315` não possuem registro. Não há valores iguais a zero na ANM. Além disso, há `208` registros globais em 2018–2021 com `UF` e `Município` vazios e `CodigoMunicipio = 0`, impossibilitando imputação automática de zero para municípios ausentes.
- **Qualidade e proteção de dados pessoais:** o CSV da ANM inclui CPFs completos na coluna `CPF_CNPJ`, que não deve propagar além da Bronze/inspeção inicial. Também existem `23` linhas excedentes integralmente duplicadas nas 14 colunas no recorte PA 2018–2021 (impacto de R$ 57.208,55 ou 0,00050% do total), cujo tratamento será decidido formalmente na Missão 04.

## Candidatas fora do escopo

Anuário Mineral Brasileiro, produção mineral e Cadastro Mineiro permaneceram fora do recorte de arrecadação. FAPESPA, Novo CAGED e RAIS permaneceram apenas no histórico preliminar. O cadastro estrutural das duas fontes selecionadas permanece em [config/sources.yaml](../../config/sources.yaml), preservando o contrato da fundação até a implementação da Bronze.
