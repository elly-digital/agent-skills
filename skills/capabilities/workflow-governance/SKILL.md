---
name: workflow-governance
description: Defina ou aplique ciclos de vida e transições de histórias, tarefas, revisões e aprovações, padronizando status e distinguindo dependências planejadas de impedimentos reais.
---

# Workflow Governance

## Regras essenciais

- Utilize os estados e transições oficiais do projeto; quando não definidos, proponha o vocabulário controlado antes de migrar registros.
- Trate status como um único valor. Separe dependências planejadas, impedimentos, evidências e resultados de revisão.
- Diferencie aprovação do refinamento, execução, aceite da implementação e operação em produção.
- Quando o projeto adotar a integração à branch principal como aprovação do refinamento, a presença da revisão do artefato na branch principal é evidência suficiente da aprovação. Derive esse estado do Git; dispense PR, commit ou ajuste direto na principal exclusivamente para registrar essa aprovação.
- Atualize estados de execução e índices diretamente afetados junto à mudança de trabalho que os justifica. Preserve a autoridade humana, os checkpoints e a política de branches do projeto.

## Referências sob demanda

| Quando consultar | Referência |
|---|---|
| Definir, interpretar ou atualizar status e transições | [Estados e transições](references/states.md) |
| Avaliar aprovação de refinamento, iniciar execução ou revisar um PR de status | [Aprovação e branch principal](references/refinement-approval.md) |
| Registrar validação, Code Review ou conclusão de trabalho | [Execução e revisão](references/execution-review.md) |
