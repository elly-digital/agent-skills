# Registros de execução

## Finalidade

Registre o resultado relevante da execução, e não a narrativa do trabalho realizado. A granularidade do registro deve ser proporcional à complexidade, ao risco e à necessidade de compreender, validar ou dar continuidade à entrega.

## Seleção de informações

- Descreva o que mudou no comportamento ou no contrato, as decisões técnicas relevantes, as evidências que comprovam os critérios de aceite e os impedimentos ainda existentes. Registre somente o que acrescenta conhecimento ao artefato.
- Preserve o escopo, o objetivo e o contexto já definidos. Ao atualizar o registro, acrescente ou corrija as informações que mudaram; mantenha evidências anteriores relevantes e registros de revisão conforme o lifecycle.
- Utilize o histórico e o diff do Git para datas rotineiras, autoria, sequência de alterações e relação completa dos arquivos modificados. Destaque arquivos, símbolos, comandos ou trechos de logs quando necessários para esclarecer a entrega, diagnosticar um problema ou reproduzir uma validação.
- Preserve datas com significado operacional, técnico, de negócio ou auditoria, como expiração de um certificado ou uma janela de manutenção. Mantenha a referência exata da implementação revisada quando exigida para rastreabilidade.
- Registre resultados reais de validação, incluindo falhas, limitações ou verificações pendentes que impactem o aceite. Use nomes de cenários, contagens ou referências a evidências quando úteis; não reproduza saídas completas sem necessidade.

## Granularidade: Task e Subtask

A Task concentra o resultado agregado e as evidências comuns. Registre na Subtask somente o resultado ou a evidência que lhe é específica. Se uma Subtask simples estiver suficientemente descrita na Task e sua conclusão puder ser verificada, a atualização do estado ou do checklist pode bastar, conforme o ciclo de vida do projeto.

Evite repetir contexto, descrições, testes e conclusões em todos os níveis. Uma referência curta à evidência compartilhada é suficiente. Preserve os critérios de conclusão, dependências e checkpoints de revisão de cada artefato.

## Seleção por natureza do trabalho

Identifique a natureza real da alteração pelo seu objetivo, não apenas pelo prefixo da branch. Selecione as informações relevantes da tabela; ela não define seções obrigatórias nem substitui o formato do projeto.

| Tipo | O que o registro precisa explicar |
|---|---|
| `feature` | Capacidade entregue, comportamento e condições de uso, decisões técnicas que alteram o contrato e validações relevantes. |
| `fix` | Comportamento incorreto, ponto e causa identificados, impacto concreto, correção aplicada e evidência de que o problema foi resolvido. |
| `refactor` | Motivação, melhoria estrutural obtida e evidência de preservação do comportamento ou contrato. |
| `chore` | Necessidade operacional, ajuste realizado e resultado. |
| `docs` | Informação acrescentada ou corrigida e razão relevante da mudança. |

Em um fix, investigue o ponto responsável pelo problema, utilizando referências de arquivo, símbolo, configuração ou contrato quando elas ajudarem a localizar a causa. Explique por que aquele ponto prejudicava o comportamento esperado e como a correção elimina o problema. Diferencie causa comprovada de hipótese; quando a causa ainda não estiver confirmada, registre a incerteza e a validação necessária. Não encerre um defeito como resolvido sem as evidências exigidas.

Em uma feature, concentre-se no que o sistema passou a oferecer e nas decisões relevantes para compreender a capacidade. O relato das etapas de implementação, sem consequência para o uso ou para o contrato, fica no histórico do Git.

## Exemplos

Exemplos ilustrativos, com resultados hipotéticos de validação.

### Feature

- **Execução:** A sessão é renovada automaticamente; o refresh token permanece no servidor.
- **Evidência:** Cenários de renovação e expiração aprovados.

### Fix

- **Problema e causa:** O cálculo do TTL da sessão utilizava milissegundos, mas o DynamoDB exige segundos.
- **Impacto:** Sessões expiradas permaneciam armazenadas além do período previsto.
- **Correção:** Normalizado o cálculo do TTL para segundos.
- **Evidência:** Testes de cálculo e persistência do TTL aprovados.

### Refactor

- **Execução:** Centralizada a validação de tokens, antes duplicada em três módulos.
- **Evidência:** Testes de regressão aprovados; contratos atuais preservados.

## Verificação final

Antes de persistir o registro, verifique se o leitor consegue identificar a entrega, sua relevância e como validá-la, sem depender da conversa anterior. Remova datas rotineiras, descrições de investigação e repetição de evidências que não ajudam a tomar uma decisão. Preserve informações críticas de diagnóstico, risco, rastreabilidade ou aceite.
