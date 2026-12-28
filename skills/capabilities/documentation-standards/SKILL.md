---
name: documentation-standards
description: Escreva ou revise documentação estruturada de projetos, decisões, histórias, tarefas, resumos de status e registros de revisão com clareza, concisão, rastreabilidade e consistência semântica.
---

# Documentation Standards

## Separação das responsabilidades semânticas

- Status: um único valor do ciclo de vida definido para o artefato. Registre explicações, próximas ações e impedimentos em suas próprias seções.
- Contexto: os fatos ou o problema que motivam o trabalho.
- Objetivo: o resultado a alcançar.
- Decisão: a solução escolhida, suas condições de aplicação e a justificativa relevante.
- Escopo: as entregas e fronteiras do trabalho.
- Critérios de aceite: evidências observáveis de que o resultado foi alcançado.
- Impedimento: uma dificuldade real que impede o avanço, seu impacto e a condição para resolvê-la.
- Evidências: resultados observados e referências relevantes às fontes. Diferencie fatos de suposições e propostas.

Inclua somente as seções úteis ao artefato. Mantenha os índices e resumos diretamente relacionados consistentes com o registro oficial.

## Redação assertiva das decisões

Declare o que será feito, quem ou o que é responsável pelo comportamento e em quais condições. Utilize sujeitos e verbos precisos. Registre alternativas em uma seção de avaliação de opções somente quando explicarem uma escolha relevante. Preserve exclusões explícitas quando necessárias para assegurar segurança, arquitetura ou escopo.

Antes: "Não consultaremos o banco de dados a cada requisição nem chamaremos o provedor de identidade para validar cada token."

Depois: "A API valida localmente a assinatura e a expiração do token utilizando as chaves públicas do emissor." (Utilize somente se essa for a decisão aprovada; registre separadamente outras validações obrigatórias.)

Quando uma decisão estiver em aberto, identifique-a como proposta ou questão pendente, com responsável e condição para sua resolução. Uma suposição não constitui uma decisão.

## Relevância das datas

Utilize o histórico do Git para datas rotineiras de criação, alteração e decisão. Preserve datas que alterem a interpretação ou a operação, como prazos, expiração, vigência, períodos de observação, cronologia de incidentes ou requisitos obrigatórios de auditoria. Mantenha as referências exatas de commits ou revisões quando identificarem evidências em vez de simplesmente duplicar o histórico de alterações.

## Verificação final

Revise cada campo conforme sua finalidade. Substitua status narrativos, proibições redundantes e explicações repetidas. Confirme que cada decisão pode ser compreendida e executada sem acesso à conversa que a originou.
