# Aprovação de refinamento pela branch principal

## Contrato

Se o projeto define a integração do refinamento à branch principal (`main`, `master` ou equivalente) como seu checkpoint de aprovação, o conteúdo integrado representa a versão aprovada. A aprovação é um **estado derivado do Git**, e não uma pendência de escrita documental.

## Procedimento

1. Confirme a política do repositório, a branch principal remota atualizada e a presença da revisão pertinente da história e suas tarefas nessa branch. A revisão ainda exclusiva de uma branch de trabalho não herda a aprovação de uma versão anterior.
2. Interprete o refinamento integrado como aprovado mesmo que o status persistido antes do merge ainda indique `draft` ou `ready-for-review` (ou equivalentes). Respeite impedimentos, dependências, alterações de escopo e estados de execução comprovados.
3. Quando houver pedido autorizado de execução, identifique a primeira tarefa executável e prossiga pelos checkpoints do projeto. Não solicite novo aceite para o refinamento já integrado.
4. Reporte o estado efetivo com base na evidência do Git. Dispense PR, commit ou edição direta na branch principal cujo único objetivo seja trocar o status de revisão para aprovação ou copiar a data/referência do merge.
5. Quando o projeto exigir um status persistido ou um índice, reconcilie a informação no próximo trabalho substantivo relacionado, na branch apropriada (por exemplo, ao iniciar execução e registrar `in-progress`). Se o campo de aprovação for dispensável, prefira derivá-lo em vez de duplicá-lo; siga o contrato documental local.
6. Na revisão de um PR que apenas repete a aprovação já comprovada pela branch principal, recomende dispensar a alteração. Uma correção que resolve divergência operacional material ou exigência explícita de auditoria pode ser necessária, com motivo demonstrável e autorização aplicável.

## Exemplos

| Situação | Tratamento |
|---|---|
| TS na branch de refinamento, ausente da principal | Aguardando aprovação. |
| TS na principal com status textual de revisão | Refinamento aprovado; nenhum PR adicional de aprovação. |
| TS aprovada, primeira Task com dependência atendida | Inicie a Task quando solicitado; registre o avanço no trabalho de execução. |
| TS aprovada, Task com dependência real não atendida | Refinamento aprovado; aguarde a dependência. |
| Nova revisão de contrato ainda em PR | Somente a revisão integrada está aprovada. |
| Código integrado, operação em produção ainda não validada | Merge comprovado; aceite operacional depende das evidências exigidas. |

A integração do refinamento não equivale à aprovação do Code Review da implementação, à conclusão da história, à autorização de merge de código ou à liberação de deploy/apply. Cada etapa mantém seu próprio checkpoint.
