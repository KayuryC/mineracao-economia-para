# Missão 01 — Research Design

## 1. Resumo executivo

A Missão 00 foi aprovada pelo Product Owner. Esta entrega registra o desenho observacional de uma pesquisa sobre arrecadação mineral e economia dos municípios do Pará. Os metadados permitem manter a pergunta e as três hipóteses propostas antes de qualquer exploração. A correspondência entre os registros reais permanece em aberto. O agente de IA consultou a documentação e a bibliografia, redigiu a proposta a partir da atribuição do PO e executou as validações técnicas.

## 2. Status da missão

**Entrega técnica concluída. Aprovação científica pendente.** O roadmap conserva a Missão 01 em `IN_PROGRESS` até a manifestação do PO, conforme o critério de aceite da etapa. A Missão 02 está `PENDING`.

## 3. Pergunta científica proposta

Qual é a relação entre a arrecadação da CFEM e os indicadores econômicos dos municípios do Pará entre 2018 e 2021?

## 4. Recortes da pesquisa

Estudo quantitativo e observacional. O universo pretendido compreende os municípios do Pará. Cada observação representa um município em um dos quatro anos civis de 2018 a 2021. O recurso da ANM cobre nominalmente 2017–2021. O IBGE oferece os componentes setoriais na edição de 2021. Assim, o recorte proposto comporta as três comparações sem acrescentar outra fonte. [Verificação documental](../datasets/source_catalog.md)

## 5. Quadro das três hipóteses

| ID e versão | Formulação proposta | Limite de interpretação |
|---|---|---|
| H1 v1.0 | Municípios com maior arrecadação de CFEM tendem a apresentar maior PIB total. | O porte da economia pode elevar ambos os valores absolutos. |
| H2 v1.0 | Municípios com maior arrecadação de CFEM tendem a apresentar maior PIB per capita. | O PIB por habitante é uma média da produção econômica. |
| H3 v1.0 | Municípios com maior arrecadação de CFEM tendem a apresentar maior participação da indústria na economia municipal. | O VAB industrial inclui outras atividades além da extração mineral. |

Em cada ano, uma associação positiva seria compatível com a respectiva hipótese. Ausência de associação positiva ou direção negativa contrariaria a expectativa. Cobertura insuficiente ou padrão visual ambíguo pode deixar o exame inconclusivo. O plano prevê dispersões descritivas, com um ponto por município e identificação da cobertura anual. [Quadro completo de variáveis, fontes e critérios](../research/research_hypotheses.md)

## 6. Fontes de dados

| Produtor e recurso proposto | Evidência consultada | Medida pretendida |
|---|---|---|
| ANM · `CFEM_Arrecadacao_2017_2021.csv` | Índice público e dicionário do Sistema Arrecadação | Recolhimento em R$ atribuído ao município da extração, totalizado pelo ano do pagamento. |
| IBGE · `base_de_dados_2010_2021_txt.zip` | PDF de leiaute contido no ZIP da edição de 2021 e metadados oficiais | Município, código de sete dígitos, UF, ano, PIB total e VABs em mil reais e PIB per capita em reais por habitante. |

A consulta ao ZIP alcançou apenas a documentação. Os registros de arrecadação, distribuição e as observações do PIB não foram explorados. [Catálogo, endereços oficiais e pendências](../datasets/source_catalog.md)

## 7. Referências bibliográficas verificadas

Caitano e Morales (2022) contextualizam os royalties em municípios paraenses. A ANM (2026) distingue arrecadação e distribuição, e seu dicionário descreve a localização, o tempo e o valor recolhido. O IBGE (2023, edição referente a 2021) define os indicadores econômicos. Hernán e Robins (2020) fundamentam o limite causal das comparações observacionais. A bibliografia registra títulos, autores, datas, endereços e contribuição das cinco obras. [Referências](../references.md) · [Fundamentação bibliográfica](../research/literature_review.md)

## 8. Limitações identificadas

- O recolhimento pode ocorrer em período diferente da produção que lhe deu origem. A arrecadação também depende da substância e da base de cálculo. O valor da produção mineral e a receita efetivamente recebida pela prefeitura exigem medidas próprias.
- As fontes documentam anos e campos, mas a presença de cada município-ano depende de verificação. O dicionário da ANM consultado identifica o município pelo nome. O acesso direto ao ODS de metadados retornou HTTP 403. O catálogo federal exige JavaScript. O índice e o dicionário PDF permitiram verificar o recurso.
- Diferenças de porte e composição econômica podem explicar padrões entre municípios. Os valores estão a preços correntes. Uma elevação nominal entre anos não comprova crescimento real.
- Valores ausentes e denominador zero tornam certas comparações indefinidas. O planejamento preserva esses casos para documentação e avaliação.

## 9. Modelo conceitual da Gold

A tabela proposta `municipal_mining_economy` tem chave `municipality_code` + `year`. O nome do município identifica o ponto no gráfico. CFEM e PIB total sustentam a comparação de H1, o PIB per capita atende a H2, e os VABs industrial e total permitem calcular a participação usada em H3. Essa participação é 100 × VAB industrial / VAB total, para denominador disponível e diferente de zero. O desenho registra as nove colunas, as unidades e a origem de cada uma. [Modelo e plano de análise](../research/research_design.md#modelo-conceitual-da-gold)

## 10. Arquivos alterados

| Arquivos | Alteração |
|---|---|
| `AGENTS.md` | Simplicidade acadêmica, autoria, qualidade e versionamento. |
| `config/project.yaml`, `config/sources.yaml` | Recorte proposto e cadastro das duas fontes. |
| `docs/research/research_design.md`, `research_hypotheses.md`, `literature_review.md` no mesmo diretório | Desenho, Gold conceitual, hipóteses e fundamentação. |
| `docs/datasets/source_catalog.md`, `docs/references.md` | Evidências das fontes e referências verificadas. |
| `README.md`, `ROADMAP.md`, `CHANGELOG.md` | Entrada do projeto, estado da entrega e histórico. |
| `docs/missions/mission_01_report.md` | Único arquivo novo, com evidências e material para apresentação. |

## 11. Testes e validações

| Verificação | Evidência local |
|---|---|
| Ponto de partida | `git ls-remote origin refs/heads/main` confirmou a revisão inicial `ba5f891`. A árvore de trabalho estava limpa. |
| Dependências e estilo | `make check` executou pip check e Ruff. Dependências consistentes, lint e formatação aprovados. |
| Testes existentes | Pytest aprovou 18 testes, com zero falhas e zero ignorados. |
| Fundação | A CLI verificou cinco diretórios e duas fontes, com saída 0. |
| Consistência documental | Conferência local da pergunta e das três hipóteses com o texto da atribuição, dos dois produtores no YAML, das cinco referências e dos destinos de links locais. Relatório com 17 seções e 20 itens de aceite. |
| Integridade do escopo | Revisão dos diffs por responsabilidade. A entrega altera documentação e configurações. Os testes, as dependências e o código das camadas foram preservados. |

## 12. Commits realizados

- `ca6a402` — Regras permanentes de simplicidade acadêmica e desenvolvimento.
- `737d94a` — Pergunta, recortes e redação inicial de H1–H3.
- `6eccb2a` — Fontes, documentação de variáveis e bibliografia.
- `fd69bad` — Relatório da missão, README, changelog e roadmap.

O fechamento documental acrescenta a evidência de publicação e CI ao histórico da entrega.

## 13. Situação do push e da CI

O push não destrutivo de `ba5f891` a `fd69bad` publicou os quatro commits em `origin/main`. A consulta `git ls-remote` confirmou a revisão `fd69bad7bc86c24d0076835c810155f083e27330`. O GitHub Actions concluiu com sucesso os jobs de Ubuntu e Windows nesse commit de entrega. [Execução 47671135198](https://github.com/KayuryC/mineracao-economia-para/actions/runs/47671135198)

## 14. Checklist dos critérios de aceitação

- [x] AGENTS atualizado com diretrizes de simplicidade.
- [x] Qualidade, autoria e versionamento documentados.
- [x] Uma pergunta preliminar registrada.
- [x] Recortes espacial e temporal descritos.
- [x] Exatamente três hipóteses registradas em v1.0.
- [x] Variáveis identificadas por hipótese.
- [x] Condições de sustentação e refutação documentadas.
- [x] Duas fontes prioritárias identificadas.
- [x] Cinco referências bibliográficas verificadas.
- [x] Limitações científicas documentadas.
- [x] Modelo conceitual da Gold documentado.
- [x] Planejamento de dispersões anuais documentado.
- [x] Material didático para o PO produzido.
- [x] Documentação consistente com os recortes e as fontes.
- [x] Testes existentes aprovados.
- [x] Linting e formatação aprovados.
- [x] Roadmap e changelog atualizados.
- [x] Commits organizados por responsabilidade.
- [x] Push realizado ou impedimento documentado.
- [x] Relatório final produzido.

## 15. Explicação para apresentação acadêmica

Queremos saber se, em um mesmo ano, os municípios paraenses onde se recolhe mais CFEM também costumam apresentar economias maiores ou com maior presença da indústria. CFEM significa Compensação Financeira pela Exploração de Recursos Minerais. É o valor devido pelo aproveitamento econômico desses recursos. O recolhimento é atribuído ao lugar da extração. Já a distribuição segue regras de repasse e pode beneficiar outros municípios. Por isso, usamos o arquivo de arrecadação da ANM.

O IBGE fornece a outra metade da comparação. Imagine uma fábrica que compra materiais e vende um produto acabado. Ao descontar do que produziu o valor dos insumos e serviços consumidos, encontramos o valor que a fábrica acrescentou à economia. Esse é o princípio do VAB. Somando o VAB das atividades municipais e os impostos líquidos de subsídios sobre produtos, chegamos ao PIB municipal.

As três hipóteses olham para aspectos diferentes da mesma economia. H1 usa o PIB total para descrever seu tamanho. H2 considera o tamanho da população ao comparar a arrecadação com o PIB por habitante já publicado pelo IBGE. Esse quociente pode ser alto mesmo quando a renda está concentrada. H3 pergunta qual fração do valor adicionado vem da indústria, que inclui mineração, construção e transformação, entre outras atividades.

O período de 2018 a 2021 foi proposto antes de olhar os números. A ANM lista os recolhimentos desse intervalo e o IBGE fornece a divisão por setor necessária a H3. Para integrar as bases, será preciso identificar o mesmo município nas duas fontes, somar recolhimentos válidos por ano e ligar o total à linha daquele município e ano no IBGE. Se faltar a correspondência, a lacuna deve ficar visível. Registrar zero exigiria evidência de arrecadação zero.

Com a Gold validada, cada ponto de um gráfico poderá mostrar um município. Olhar os pontos de um ano por vez permitirá descrever se maior arrecadação costuma acompanhar um PIB maior, uma média por habitante maior ou uma parcela industrial maior. Isso não revela quanto uma família recebeu nem o que teria acontecido ao mesmo município sem mineração. Essas perguntas exigem outras medidas e outro desenho de pesquisa.

## 16. Decisões que aguardam aprovação

O PO deverá deliberar sobre a pergunta, o intervalo inclusivo, as hipóteses v1.0, as duas fontes prioritárias, as definições dos indicadores e a proposta de uma Gold municipal anual. A apresentação preliminar é um notebook descritivo. A divergência de escopo sobre dashboards aguarda esclarecimento com o professor.

## 17. Preparação para a Missão 02

Após aprovação científica e autorização expressa, a avaliação das fontes poderá verificar versões, termos de uso, acesso reproduzível, cobertura municipal, chaves, duplicidades e distinção entre ausência e zero. Se uma limitação inviabilizar alguma hipótese, preservar a v1.0 e apresentar evidência e proposta de revisão ao PO.
