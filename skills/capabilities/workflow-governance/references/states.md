# Estados e transições

Utilize o vocabulário oficial do projeto. O padrão abaixo serve de referência quando o projeto ainda não o definiu e deve ser aprovado antes da migração dos registros existentes.

| Status | Significado |
|---|---|
| `draft` | Trabalho em definição. |
| `ready-for-review` | Definição concluída, aguardando aprovação. |
| `approved` | Autorizado para execução. |
| `in-progress` | Execução iniciada. |
| `blocked` | Impedimento não resolvido impede a próxima ação permitida. |
| `ready-for-validation` | Execução concluída, aguardando a validação ou revisão exigida. |
| `completed` | Critérios de aceite e aprovações obrigatórias satisfeitos. |
| `cancelled` | Trabalho intencionalmente descontinuado. |

Transições típicas: draft → ready-for-review → approved → in-progress → ready-for-validation → completed.

Retorne para draft quando houver mudanças de refinamento que exigem nova aprovação ou para in-progress quando houver correções na implementação. Transicione para blocked somente diante de impedimento real; registre separadamente estado anterior, causa, responsável ou decisão necessária e condição de desbloqueio. Retome o estado anterior aplicável ao resolver o impedimento. O cancelamento exige autoridade correspondente.

Registre a ordem e as dependências planejadas separadamente do status. Uma tarefa futura que aguarda sua vez na ordem planejada não está automaticamente bloqueada. O status não é um relatório de progresso.

Em fluxos cuja aprovação é inferida da branch principal, consulte a referência de aprovação para interpretar o estado efetivo sem duplicar o histórico do Git.
