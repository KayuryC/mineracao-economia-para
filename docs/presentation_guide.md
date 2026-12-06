# Guia de Apresentação Acadêmica

Material de apoio direto para os estudantes explicarem e defenderem o projeto oralmente.

## 1. Resumo do projeto em linguagem simples

Este projeto organiza e cruza duas bases públicas oficiais para investigar a economia dos `144` municípios do Pará entre `2018` e `2021`. De um lado, pegamos quanto cada município arrecadou de **CFEM** (o royalty da mineração pago à ANM no local onde o minério foi extraído). Do outro, pegamos o tamanho da economia municipal no **IBGE** (PIB total, PIB por habitante e peso da indústria). Passamos esses dados por três camadas organizadas (Bronze, Silver e Gold) até gerar uma tabela limpa e pronta para visualização em notebook.

## 2. Pergunta científica e três hipóteses

- **Pergunta:** *Qual é a relação entre a arrecadação da CFEM e os indicadores econômicos dos municípios do Pará entre 2018 e 2021?*
- **H1 (Tamanho da economia):** Municípios que arrecadam mais CFEM tendem a ter maior **PIB total**?
- **H2 (Média por habitante):** Municípios que arrecadam mais CFEM tendem a ter maior **PIB per capita**?
- **H3 (Perfil produtivo):** Municípios que arrecadam mais CFEM tendem a ter maior **participação da indústria** no valor adicionado bruto?

Não testamos estatisticamente nem declaramos essas hipóteses verdadeiras ou falsas nesta entrega: construímos a base confiável e documentada para que possam ser analisadas com segurança.

## 3. Escolha e complementaridade dos datasets

- **ANM (Arrecadação da CFEM 2017–2021):** informa quanto foi recolhido em reais em cada município da extração (não confundir com a tabela de *distribuição*, que mostra repasses para outros municípios).
- **IBGE (PIB dos Municípios, edição 2021):** fornece a lista oficial completa dos `144` municípios do Pará e seus indicadores econômicos setoriais para 2018–2021 (a edição posterior de 2022–2023 não traz essa abertura do VAB no mesmo recorte).

## 4. Fluxo dos dados e principais arquivos de código

```text
ANM (624.357 linhas) + IBGE (66.825 linhas)
  └─▶ Bronze [src/mineracao_economia_para/bronze/ingest.py] -> originais imutáveis + SHA-256
        └─▶ Silver [src/mineracao_economia_para/silver/{anm,ibge}.py] -> 261 ANM + 576 IBGE (Parquet + Pandera)
              └─▶ Gold [src/mineracao_economia_para/gold/build.py] -> DuckDB LEFT JOIN -> 576 x 9 (municipal_mining_economy.parquet)
                    └─▶ Notebook [notebooks/municipal_mining_economy.ipynb] -> tabelas e 4 gráficos Plotly
```

- **Entrada única da CLI:** `src/mineracao_economia_para/pipeline.py` (`--check` e `--stage {bronze,silver,gold,all}`).
- **Validação de schemas:** `src/mineracao_economia_para/validation/schemas.py` (Pandera + bloqueio de PII).
- **Registro de decisões:** `docs/decisions/operational_decisions.csv` (`DEC-001` a `DEC-013`).

## 5. Decisões técnicas essenciais (como explicar)

- **Bronze, Silver e Gold:** Bronze guarda o dado bruto intacto com checksum SHA-256; Silver limpa, filtra Pará 2018–2021, remove `CPF_CNPJ` por privacidade, agrega a CFEM e padroniza unidades; Gold integra tudo numa única tabela analítica pronta para uso.
- **Por que agregar a CFEM antes de juntar:** a ANM tem uma linha por recolhimento (até 3.922 linhas no mesmo município e ano). Somamos antes por `(municipality_code, year)` para evitar multiplicar as linhas do PIB na hora da junção.
- **LEFT JOIN:** partimos das `576` linhas do IBGE (`144` municípios × `4` anos) para manter todos os municípios paraenses na base, trazendo a CFEM correspondente nos `261` casos pareados.
- **Valores ausentes (`315` nulos) vs zero:** não preencher nulo com zero porque ausência de linha na ANM não prova mineração zero (a ANM não publica linhas zeradas e tem registros nacionais sem município identificado).
- **Duplicidades preservadas na ANM:** encontramos `23` linhas repetidas nas 14 colunas (`R$ 57.208,55`, apenas `0,000501%` do total). Sem um número único da guia de pagamento no CSV, não dá para provar que são erros de exportação; por isso preservamos tudo (`DEC-009`) e documentamos a limitação.
- **Conversão monetária:** no IBGE, PIB total, VAB da indústria e VAB total vêm em `R$ 1 000` (multiplicamos por `1.000` na Silver), enquanto o PIB per capita já vem em `R$ 1,00`/hab. (não multiplicamos).
- **Participação industrial (%):** `(industry_gva_brl / total_gva_brl) * 100`, checando antes que `total_gva_brl > 0` para evitar divisão por zero.

## 6. Roteiro sugerido de apresentação (~10 minutos)

1. **Abertura e problema (1,5 min):** contexto da mineração no Pará, pergunta científica, recorte 2018–2021 e hipóteses H1–H3.
2. **Fontes e descobertas reais (2 min):** por que ANM (arrecadação) + IBGE (PIB 2021); o que descobrimos nos dados reais (vírgula na ANM apesar do ODS citar `;`, `CodigoMunicipio` presente, 100% de compatibilidade no Pará).
3. **Arquitetura e decisões críticas (3 min):** mostrar fluxo Bronze → Silver → Gold, remoção de `CPF_CNPJ`, conversão `× 1.000`, `LEFT JOIN` em DuckDB e por que `315` nulos não viram zero.
4. **Demonstração ao vivo do notebook (2,5 min):** abrir `notebooks/municipal_mining_economy.ipynb`, rodar/percorrer Seções 4, 5 e os 4 gráficos descritivos da Seção 6 (cobertura anual, arrecadação nominal, Top 10 CFEM e Top 10 PIB 2021).
5. **Limitações e encerramento (1 min):** preços correntes, indústria ≠ mineração, ausência ≠ zero, sem inferência causal, base pronta para análises futuras.

## 7. Quinze possíveis perguntas do professor (com respostas curtas)

1. **Por que vocês escolheram o período de 2018 a 2021?**  
   Porque a partição da ANM cobre 2017–2021 e a edição de 2021 do PIB do IBGE traz a abertura setorial do VAB necessária para H3.
2. **Qual a diferença entre arrecadação e distribuição da CFEM?**  
   Arrecadação registra onde o minério foi extraído; distribuição mostra o repasse financeiro entre municípios produtores, afetados, estados e União.
3. **Por que vocês não usaram apenas dois arquivos em vez de três camadas?**  
   Para separar os originais imutáveis (Bronze) da limpeza e padronização (Silver) e da tabela integrada final (Gold), garantindo rastreabilidade e reexecução segura.
4. **Como vocês garantem que os arquivos originais não foram adulterados?**  
   Calculando o checksum SHA-256 na coleta da Bronze e revalidando antes de processar a Silver.
5. **Por que o CSV da ANM não está no GitHub?**  
   Pelo tamanho (~80 MB) e porque contém `CPF_CNPJ` sem mascaramento; descartamos essa coluna na leitura da Silver por privacidade.
6. **Por que não removeram as 23 linhas duplicadas da ANM?**  
   Porque o CSV não traz ID único da guia de recolhimento; sem prova de erro e com impacto de apenas 0,000501%, preservamos e documentamos em `DEC-009`.
7. **Por que vocês multiplicaram o PIB por 1.000 e não o PIB per capita?**  
   Porque o leiaute oficial do IBGE define PIB e VABs em mil reais (`R$ 1 000`) e o PIB per capita já em reais por habitante (`R$ 1,00`).
8. **Como vocês ligaram os municípios entre ANM e IBGE?**  
   Pelo código IBGE de 7 dígitos (`municipality_code`) + `year`, após confirmar 100% de compatibilidade nos 78 municípios paraenses da ANM.
9. **Por que não usaram `INNER JOIN` na Gold?**  
   Porque excluiria 315 município-anos do Pará que não recolheram CFEM, distorcendo a cobertura estadual.
10. **Por que os 315 valores ausentes não foram preenchidos com zero?**  
    Porque ausência na base da ANM não comprova arrecadação zero, existindo inclusive registros nacionais sem UF/município.
11. **O VAB da indústria mede apenas mineração?**  
    Não; inclui também indústria de transformação, construção civil e serviços industriais de utilidade pública.
12. **Por que o denominador da participação industrial é o VAB total e não o PIB?**  
    Porque o PIB inclui impostos líquidos sobre produtos, enquanto o VAB total soma exatamente os VABs dos setores econômicos.
13. **Por que há um notebook em vez de um dashboard Streamlit?**  
    Porque o enunciado exclui modelos e dashboards definitivos de análise; o notebook descritivo atende à apresentação com menor risco de escopo.
14. **É possível afirmar que a mineração causou o aumento do PIB em Parauapebas ou Canaã dos Carajás?**  
    Não; o desenho é descritivo e observacional, não permite inferência causal.
15. **Como outro colega reproduz exatamente esses dados do zero?**  
    Instalando com `make install` e executando `make pipeline` e `make check` (observando os hashes SHA-256 no manifesto caso a fonte online tenha sido atualizada).
