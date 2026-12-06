# Fontes prioritárias do desenho de pesquisa

A proposta usa dois datasets públicos produzidos por órgãos distintos. A consulta documental de 06/12/2026 verificou a cobertura anunciada, o significado das medidas e suas unidades. A seleção definitiva e a completude das observações aguardam a Missão 02.

## ANM — Arrecadação da CFEM

No Sistema Arrecadação, o recurso indicado é `CFEM_Arrecadacao_2017_2021.csv`. A partição inclui no nome os quatro anos propostos. O CSV geral e essa partição são publicações sobrepostas da arrecadação. Usar apenas a partição para o recorte. Distribuição descreve repasses a beneficiários e autuação descreve cobranças fiscalizatórias. Somar essas modalidades à arrecadação mudaria o significado da variável. [Portal da ANM](https://www.gov.br/anm/pt-br/acesso-a-informacao/dados-abertos/bases-de-dados) · [Catálogo federal](https://dados.gov.br/dados/conjuntos-dados/sistema-arrecadacao) · [Diretório oficial de arquivos](https://dadosabertos.anm.gov.br/CFEM/)

O dicionário define `UF` e `Município` pelo local de extração da substância. `Ano` e `Mês` referem-se ao recolhimento. `ValorRecolhido` está em reais. A proposta usa a soma anual dessa medida após validar a unidade de registro. O número do processo e seu ano de abertura têm outra finalidade. O dicionário consultado não identifica um código IBGE na arrecadação. A presença de identificadores no leiaute efetivamente distribuído será verificada na próxima missão. [Dicionário de dados da CFEM, seção de arrecadação](https://app.anm.gov.br/dadosabertos/arrecadacao/Dicion%C3%A1rio%20de%20Dados%20-%20CFEM.pdf)

## IBGE — Produto Interno Bruto dos Municípios

Na edição de 2021, o arquivo `base_de_dados_2010_2021_txt.zip` reúne o período proposto. O PDF `layout_da_base_de_dados_2010_2021_em_formato_txt.pdf`, distribuído no próprio ZIP, documenta as posições, os tipos e as unidades. A consulta se limitou ao leiaute, que pode ser lido separadamente da tabela de observações. Ele identifica o ano, a UF, o código municipal de sete dígitos, o nome do município e as quatro medidas econômicas abaixo. [Publicação do IBGE](https://www.ibge.gov.br/estatisticas/economicas/contas-nacionais/9088-produto-interno-bruto-dos-municipios.html?edicao=38672) · [Índice da edição de 2021](https://ftp.ibge.gov.br/Pib_Municipios/2021/base/)

| Medida publicada | Unidade original | Significado |
|---|---|---|
| PIB municipal | Mil reais, a preços correntes | Valor adicionado por todas as atividades, acrescido dos impostos líquidos de subsídios sobre produtos. |
| PIB per capita | Reais por habitante, a preços correntes | PIB dividido pela população residente estimada utilizada pelo IBGE na edição. |
| VAB da indústria | Mil reais, a preços correntes | Valor gerado pelas atividades industriais após descontar o consumo intermediário. |
| VAB total | Mil reais, a preços correntes | Soma do valor adicionado das atividades do município. Denominador da participação industrial. |

Os metadados do agregado 5938 do SIDRA corroboram a periodicidade anual e as unidades do PIB total e dos VABs. O PIB per capita está no leiaute do arquivo escolhido. As quatro medidas virão da mesma publicação municipal. [Metadados do IBGE](https://servicodados.ibge.gov.br/api/v3/agregados/5938/metadados)

## Questões de viabilidade

O catálogo federal requer JavaScript e a tentativa de ler `metadados-cfem.ods` diretamente retornou HTTP 403. A identificação do arquivo e das variáveis da ANM se apoia no índice oficial e no dicionário PDF. A cobertura anunciada pelos órgãos sustenta o período proposto. Restam verificar as condições de reutilização, a versão dos arquivos, os registros por município e ano, a correspondência territorial, a cardinalidade e o significado das ausências. Uma linha da ANM sem vínculo ou um município do IBGE sem registro de CFEM exige investigação antes de qualquer imputação.

Anuário Mineral, produção mineral e Cadastro Mineiro ficaram fora do recorte proposto. FAPESPA, Novo CAGED e RAIS permanecem apenas no histórico de candidatas. O SIDRA foi usado para consulta de metadados do próprio PIB. [Cadastro das duas fontes](../../config/sources.yaml)
