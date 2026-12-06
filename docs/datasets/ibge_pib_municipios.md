# Ficha de dataset — IBGE PIB dos Municípios (2010–2021)

Avaliação técnica realizada em 06/12/2026 (Missão 02) a partir do pacote oficial distribuído pelo Instituto Brasileiro de Geografia e Estatística.

| Campo | Valor e evidência |
|---|---|
| Identificador do dataset | `ibge_pib_municipios_2010_2021` (fonte `ibge` em [config/sources.yaml](../../config/sources.yaml)) |
| Nome oficial | Produto Interno Bruto dos Municípios — Base de Dados 2010–2021 (edição de referência 2021) |
| Órgão responsável | Instituto Brasileiro de Geografia e Estatística (IBGE) — Coordenação de Contas Nacionais |
| Fonte | Portal estatístico do IBGE / FTP oficial da publicação de 2021 |
| URL | Recurso direto: `https://ftp.ibge.gov.br/Pib_Municipios/2021/base/base_de_dados_2010_2021_txt.zip` · Diretório: `https://ftp.ibge.gov.br/Pib_Municipios/2021/base/` · Portal: `https://www.ibge.gov.br/estatisticas/economicas/contas-nacionais/9088-produto-interno-bruto-dos-municipios.html?edicao=38672` |
| Data de acesso | Coleta concluída em `2026-12-06T16:37:25.831439+00:00` (`2026-12-06 13:37:25 -03:00`). Cabeçalho HTTP `Last-Modified`: `Tue, 19 Dec 2023 13:00:01 GMT`. |
| Licença ou termos de uso | Dados estatísticos públicos agregados disponibilizados pelo IBGE em conformidade com a Lei de Acesso à Informação (Lei nº 12.527/2011) e o Plano de Dados Abertos do IBGE, de livre acesso e reutilização mediante atribuição da fonte. A consulta direta a `https://www.ibge.gov.br/termos-de-uso.html` retornou HTTP 403 com desafio anti-bot; o acesso aos dados via `ftp.ibge.gov.br` é público e sem restrições. |
| Período disponível | 2010 a 2021 (anual): 5.565 municípios/ano em 2010–2012 (143 no PA) e 5.570 municípios/ano em 2013–2021 (144 no PA, após emancipação de Mojuí dos Campos). |
| Período selecionado | 2018 a 2021 (4 anos completos, compatível com a abertura setorial exigida por H3 e com a partição da CFEM). |
| Cobertura geográfica | Nacional (5.570 municípios em 2018–2021). No recorte `Sigla da Unidade da Federação = PA` e `Ano` em 2018–2021: 144 municípios em cada um dos 4 anos, totalizando 576 registros sem lacunas. |
| Granularidade | Município por ano civil (`Código do Município` + `Ano`), com unicidade estrita verificada nas 66.825 linhas nacionais e nas 576 linhas do Pará (2018–2021). |
| Formato original | Arquivo ZIP (`7.050.962` bytes) contendo dois arquivos: `PIB dos Municípios - base de dados 2010-2021.txt` (`84.065.850` bytes, texto de largura fixa com exatos `1.256` caracteres por linha, sem linha de cabeçalho, encoding `Windows-1252`/`cp1252`, separador decimal ponto `.`) e `layout_da_base_de_dados_2010_2021_em_formato_txt.pdf` (`84.367` bytes). |
| Volume de linhas | Total nacional (2010–2021): `66.825` linhas. Recorte `UF = PA` (2010–2021): `1.725` linhas. Recorte `UF = PA` (2018–2021): `576` linhas. |
| Volume de colunas | `43` variáveis posicionais descritas no PDF oficial de leiaute (incluindo identificação territorial, VABs setoriais, VAB total, impostos líquidos, PIB, PIB per capita e três principais atividades). |
| Chaves de integração | `Código do Município` (posição 47, tamanho 7, código IBGE de 7 dígitos) + `Ano` (posição 1, tamanho 4). |
| Variáveis relevantes | `Ano` (pos. 1, tam. 4), `Sigla da Unidade da Federação` (pos. 24, tam. 2), `Código do Município` (pos. 47, tam. 7), `Nome do Município` (pos. 55, tam. 40), `Valor adicionado bruto da Indústria, a preços correntes` (pos. 840, tam. 18, `R$ 1 000`), `Valor adicionado bruto total, a preços correntes` (pos. 897, tam. 18, `R$ 1 000`), `Produto Interno Bruto, a preços correntes` (pos. 935, tam. 18, `R$ 1 000`) e `Produto Interno Bruto per capita, a preços correntes` (pos. 954, tam. 18, `R$ 1,00`). |
| Limitações conhecidas | 1) Valores expressos a preços correntes (comparações válidas dentro de cada ano; não representam crescimento real entre anos sem deflação); 2) Três variáveis monetárias estão em milhares de reais (`R$ 1 000`) enquanto o PIB per capita está em reais por habitante (`R$ 1,00`), exigindo multiplicação por 1.000 apenas nas três primeiras; 3) O VAB da Indústria agrega extrativa mineral, transformação, construção e serviços industriais de utilidade pública, não isolando apenas mineração; 4) O PDF de notas informa que os dados de 2021 estão sujeitos a revisão em publicações posteriores; 5) Colunas auxiliares não utilizadas na pesquisa (`Região Metropolitana`, `Nome Concentração Urbana`) possuem vazios esperados fora dessas áreas. |
| Justificativa de seleção | Referência estatística oficial para a economia dos municípios brasileiros, fornecendo a lista canônica dos 144 municípios paraenses, os códigos IBGE de 7 dígitos e todas as métricas econômicas de H1, H2 e H3 na mesma edição metodológica (2021). |
| Hipóteses científicas atendidas | H1 (`gdp_brl`), H2 (`gdp_per_capita_brl`) e H3 (`industry_gva_brl`, `total_gva_brl`, `industry_share_pct`). |
| Método de extração | Download HTTP direto (`GET`) do arquivo ZIP oficial, verificação de SHA-256 do ZIP na Bronze e leitura posicional (`read_fwf`) na Silver com base nas coordenadas do PDF de leiaute. |
| Controle de integridade | SHA-256 do ZIP: `d83d0d2c2600f61f70ce0ff6d0584f5c2986e1102c43efcf5fa22698281e9df6` (`7.050.962` bytes). SHA-256 do TXT extraído: `2411424ed987140c727bbc52e44b08b579aa68dc96d0cf06253e8e7a47f0b393` (`84.065.850` bytes). SHA-256 do PDF de leiaute: `c6419085ac1084b3b16fc3f91f079a2a6233f72ae499821740a7ff6ffc675da0` (`84.367` bytes). |

## Verificação empírica das colunas econômicas no Pará (2018–2021)

| Posição (1-based) | Variável no leiaute oficial | Unidade original | Nulos (PA 2018–2021) | Mínimo observado | Máximo observado | Destino na Gold |
|---|---|---|---|---|---|---|
| `1` (tam. 4) | `Ano` | Ano civil | 0 | `2018` | `2021` | `year` |
| `24` (tam. 2) | `Sigla da Unidade da Federação` | Sigla UF | 0 | `PA` | `PA` | Filtro `PA` |
| `47` (tam. 7) | `Código do Município` | Identificador 7 dígitos | 0 | `1500107` | `1508407` | `municipality_code` |
| `55` (tam. 40) | `Nome do Município` | Texto | 0 | — | — | `municipality_name` |
| `840` (tam. 18) | `Valor adicionado bruto da Indústria, a preços correntes` | `R$ 1 000` | 0 | `1.307,134` mil R$ | `40.659.673,703` mil R$ | `industry_gva_brl` (× 1.000) |
| `897` (tam. 18) | `Valor adicionado bruto total, a preços correntes` | `R$ 1 000` | 0 | `43.507,280` mil R$ | `48.356.679,709` mil R$ | `total_gva_brl` (× 1.000) |
| `935` (tam. 18) | `Produto Interno Bruto, a preços correntes` | `R$ 1 000` | 0 | `44.627,880` mil R$ | `49.763.039,614` mil R$ | `gdp_brl` (× 1.000) |
| `954` (tam. 18) | `Produto Interno Bruto per capita, a preços correntes` | `R$ 1,00` | 0 | `5.391,06` R$/hab. | `894.806,28` R$/hab. | `gdp_per_capita_brl` |
