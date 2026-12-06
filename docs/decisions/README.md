# Registro de decisões operacionais

Use o CSV em UTF-8, com vírgula como separador. Use aspas duplas em campos com vírgulas ou quebras de linha. Cada linha representa uma hipótese operacional sobre uma ação nos dados. O arquivo começa apenas com o cabeçalho.

| Campo | Significado |
|---|---|
| decision_id | Identificador estável para rastrear a decisão. |
| date | Data do registro inicial no formato AAAA-MM-DD. |
| layer | Camada afetada pela ação. |
| action_considered | Operação em avaliação e seu alcance. |
| operational_hypothesis | Premissa verificável que justificaria a ação. |
| verification_method | Verificação e critério de decisão definidos antes da investigação. |
| verification_result | Resultado observado e abrangência da verificação. |
| decision_taken | Decisão efetiva e justificativa. |
| discarded_alternative | Outra opção avaliada e motivo do descarte. |
| evidence_reference | Referência recuperável ao relatório, consulta ou artefato e sua versão. |
| hypothesis_status | Estado da premissa, por exemplo PENDING, SUPPORTED, REFUTED ou INCONCLUSIVE. |
| responsible | Pessoa ou papel responsável pelo registro. |

Abra o registro antes da ação com hipótese, método e responsável. Mantenha vazios os campos que dependem de observação. Após investigar, anexe a evidência, interprete o resultado, justifique a decisão e identifique a alternativa descartada. Preserve registros refutados e mudanças no histórico Git. As escolhas de infraestrutura ficam no relatório da missão.
