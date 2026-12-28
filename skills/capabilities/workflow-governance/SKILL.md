---
name: workflow-governance
description: Defina ou aplique ciclos de vida e transições de histórias, tarefas, revisões e aprovações, padronizando status e distinguindo dependências planejadas de impedimentos reais.
---

# Workflow Governance

## Identificação do ciclo de vida

Utilize o vocabulário oficial e as regras de transição do projeto. Quando o ciclo de vida estiver indefinido, proponha um vocabulário controlado para aprovação humana antes de padronizar os registros existentes. O status representa um único estado processável por máquina, e não um relatório de progresso.

Padrão sugerido para artefatos de entrega, quando não houver política definida no projeto:

| Status | Significado |
|---|---|
| draft | Trabalho em definição. |
| ready-for-review | Definição concluída, aguardando aprovação. |
| approved | Autorizado para execução. |
| in-progress | Execução iniciada. |
| blocked | Um impedimento não resolvido impede a próxima ação permitida. |
| ready-for-validation | Execução concluída, aguardando a validação ou revisão exigida. |
| completed | Critérios de aceite e aprovações obrigatórias satisfeitos. |
| cancelled | Trabalho intencionalmente descontinuado. |

Transições típicas: draft → ready-for-review → approved → in-progress → ready-for-validation → completed. Retorne para draft quando houver mudanças de refinamento ou para in-progress quando houver correções na implementação. Transicione para blocked somente diante de um impedimento real; registre separadamente o estado anterior, a causa, o responsável ou decisão necessária e a condição de desbloqueio. Retome o estado anterior aplicável ao resolver o impedimento. O cancelamento exige a autoridade correspondente.

## Aplicação do ciclo de vida

- Diferencie aprovação do refinamento, progresso de execução e aceite da implementação. Utilize a etapa de aprovação reconhecida pelo projeto (por exemplo, uma definição aprovada e integrada à branch principal).
- Marque o trabalho como concluído somente quando as evidências e o aceite exigidos estiverem disponíveis.
- Registre dependências planejadas e ordem de execução separadamente do status; uma tarefa futura que aguarda sua vez na ordem planejada não está automaticamente bloqueada.
- Utilize um campo controlado separado para os resultados de revisão quando exigido; registre a revisão exata analisada e os problemas identificados de forma acionável.
- Atualize o artefato oficial e os índices diretamente afetados em conjunto. Registre aprovação, merge ou implantação somente quando houver evidências.
- Preserve as etapas de aprovação humana e a política de branches do projeto. Quando autorizado a criar commits em nome do usuário, siga sua convenção de atribuição de autoria e diferencie commits, revisão, merge e implantação.
