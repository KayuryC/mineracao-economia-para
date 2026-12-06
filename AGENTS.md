# Mineração e Economia Municipal no Pará

## Mandato

Este repositório sustenta uma pesquisa da disciplina de Ciência de Dados sobre mineração e desenvolvimento socioeconômico dos municípios do Pará, Brasil. O objetivo é chegar de uma pergunta delimitada a dados Gold documentados e reexecutáveis a partir das fontes públicas. A descrição do tema é o ponto de partida. Pergunta, hipóteses, indicadores e período aguardam decisão do Product Owner (PO).

O PO aprova escolhas científicas, decisões estratégicas, revisões metodológicas e o início de cada missão. Agentes e desenvolvedores respondem pela execução técnica autorizada, pelos testes e pela apresentação das evidências ao PO. Escreva documentação em português brasileiro e identificadores de código em inglês.

## Compromissos acadêmicos

Delimite a pergunta no espaço e no tempo. Registre uma única pergunta e exatamente três hipóteses científicas testáveis antes da exploração. Prefira dois datasets públicos de fontes distintas. Considere um terceiro apenas mediante necessidade científica comprovada. Ultrapassar três exige autorização expressa do PO. Priorize uma tabela Gold integrada principal. Construa um pipeline Bronze, Silver e Gold reexecutável do zero. Documente a bibliografia, as fontes, o dicionário da Gold, a relação entre tabelas e hipóteses, a apresentação dos dados e as decisões operacionais. Entregue o documento de pesquisa, o pipeline, a Gold documentada e o registro de decisões. Consulte a [matriz acadêmica](docs/requirements/academic_requirements.md).

Há uma divergência no enunciado sobre a apresentação da Gold e a exclusão de dashboards, testes estatísticos e modelos. Até o esclarecimento formal com o professor, planeje apenas a apresentação descritiva por notebook. Permanecem fora do trabalho autorizado testes estatísticos das hipóteses, Machine Learning, conclusões causais e dashboards definitivos.

## Integridade científica

- Nunca invente dados, metadados de fontes ou referências bibliográficas. Nunca fabrique resultados nem apresente dados simulados como reais.
- Formule as hipóteses iniciais antes de explorar resultados. Preserve a redação original e registre versão, evidência e aprovação de qualquer revisão.
- Diferencie associação e causalidade. Só atribua suporte empírico a uma hipótese após análise apropriada. Documente limitações, vieses e cobertura de cada fonte.
- Justifique exclusões de registros e qualquer tratamento de valores ausentes. Mantenha visíveis lacunas de informação e evidências contrárias.

## Engenharia e arquitetura

- Preserve a Bronze imutável e separada dos dados processados. Registre URL, data, formato e integridade de cada coleta. Leve as referências de origem até a Gold.
- Separe extração, transformação na Silver, validação e integração na Gold. Valide schemas, tipos, chaves e compatibilidade temporal. Avalie a cardinalidade antes de juntar tabelas e defina a granularidade antes de agregar.
- Centralize parâmetros e caminhos relativos à raiz. Mantenha funções pequenas, tipadas quando aplicável e testáveis. Propague falhas com contexto e use logging estruturado. Implemente idempotência nas operações reexecutáveis.
- Preserve evidências de falhas reais. Dados sintéticos identificados podem servir a testes isolados. Nunca os use para ocultar problemas nos dados.
- Priorize execução local e ambiente virtual. A stack prevista inclui Python, Pandas, DuckDB, Parquet/PyArrow, Pandera, Requests, Pytest, Ruff, Jupyter e Plotly. Streamlit depende de aprovação. Use Git, GitHub e GitHub Actions. Justifique mudanças de stack ao PO.
- Mantenha segredos, ambientes, dados coletados, produtos locais e logs fora do Git. Revise os metadados antes de versioná-los.

## Simplicidade acadêmica e autoria

Os estudantes de graduação devem conseguir explicar cada etapa, da definição da variável à interpretação da Gold. Escolha a solução mais simples que preserve a qualidade científica. Reutilize os componentes funcionais da fundação conforme a necessidade. Justifique qualquer tecnologia adicional com um problema concreto. Evite dependências, abstrações, padrões arquiteturais, módulos e documentos redundantes.

Escreva em linguagem natural, objetiva e tecnicamente precisa. Use comentários para esclarecer decisões, regras de negócio ou comportamentos não triviais. Elimine comentários óbvios, mensagens genéricas, textos promocionais, emojis e placeholders que perderam sua função. Registre o uso de inteligência artificial de acordo com as exigências da disciplina. Preserve a autoria real, as evidências e o histórico de desenvolvimento.

## Versionamento e publicação

Separe mudanças independentes em commits pequenos e coerentes com Conventional Commits. Revise o diff de cada commit, inclusive arquivos novos. Preserve a sequência real do trabalho. Mantenha temporários, ambientes virtuais, credenciais e datasets volumosos fora do Git. Execute as validações antes da publicação. Ao finalizar uma missão autorizada para publicação, faça push não destrutivo ao repositório oficial, confira a sincronização e o estado limpo da árvore de trabalho.

## Hipóteses operacionais

Antes de remover duplicatas ou outliers, tratar ausências, converter unidades, mudar granularidade, selecionar ou descartar colunas, juntar tabelas, agregar registros ou normalizar identificadores, siga o fluxo abaixo.

1. Formule uma hipótese operacional verificável.
2. Registre-a antes da ação no [CSV de decisões](docs/decisions/operational_decisions.csv).
3. Defina método de verificação e critério para interpretar o resultado.
4. Investigue, preservando a entrada e a evidência.
5. Registre resultado e localização da evidência.
6. Documente a decisão fundamentada e seu responsável.
7. Registre alternativas descartadas. Preserve hipóteses refutadas e seu histórico.

## Execução de missões

Antes de iniciar, leia este arquivo, o [roadmap](ROADMAP.md), os requisitos acadêmicos e os relatórios anteriores. Inspecione branch, remoto, alterações existentes e artefatos. Identifique dependências, riscos, critérios de aceite e limites da autorização.

Ao encerrar, execute testes, linting e verificação de formatação. Atualize documentação, changelog e roadmap. Registre decisões, limitações, pendências e evidências no relatório da missão. Diferencie validação local de execução remota. Revise o diff, faça commit quando autorizado e apresente o resultado ao PO. Aguarde autorização expressa antes da missão seguinte.
