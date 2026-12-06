# Arquitetura Medallion

O comando disponível na Missão 00 verifica configurações e diretórios. Os contratos abaixo orientam a implementação futura de cada camada.

| Etapa | Entrada e responsabilidade | Saída e controle |
|---|---|---|
| Bronze | Coletar das fontes aprovadas e preservar o arquivo no formato original. Identificar a versão de cada coleta. | Arquivo bruto imutável com URL, instante de coleta, formato e soma de verificação. Transformações leem cópias ou os originais em modo de leitura. |
| Silver | Limpar e tipar, padronizar unidades, investigar ausências e duplicatas, normalizar identificadores municipais e compatibilizar datas. | Parquet com schema validado. Decisões de descarte, preenchimento e harmonização exigem evidência. |
| Gold | Integrar fontes com regras explícitas de chave, cardinalidade e granularidade. Calcular apenas agregações e indicadores aprovados. | Tabelas analíticas em Parquet, dicionário e vínculo entre campos e hipóteses que poderão ser examinadas. |
| Apresentação | Ler os produtos Gold e o dicionário. | Notebook com descrição de cobertura, unidades, limitações e usos futuros. |

O pacote Python separa código de camada, validação e componentes comuns. Os caminhos operacionais ficam em `config/project.yaml`. O catálogo em `config/sources.yaml` distingue candidatos de seleções aprovadas. As decisões sobre dados ficam em `docs/decisions/`. Cada produto futuro deverá permitir identificar entrada, versão do código e regra aplicada. A reexecução deverá preservar os originais e evitar duplicar registros.
