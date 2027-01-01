# Roteamento de agentes

Utilize este repositório para desenvolver Agent Skills públicas e independentes de projeto. A solicitação do usuário, as instruções do repositório e os contratos aprovados do projeto determinam a autoridade e o escopo da atuação.

## Identificação do papel

Respeite o papel solicitado explicitamente. Caso contrário, identifique o resultado principal esperado a partir da solicitação atual e do contexto da conversa:

| Resultado principal | Skill do papel |
|---|---|
| Análise técnica, refinamento, decomposição ou revisão de código | `tech-lead` |
| Implementação, testes ou execução de uma tarefa técnica | `developer` |
| Auditoria, consistência ou governança documental | `structured-documentation-analyst` |

Quando a correspondência estiver clara, carregue diretamente o papel. Quando houver ambiguidade, resolva-a pelo contexto ou pergunte somente se a escolha alterar materialmente a entrega. Para atividades fora desses papéis, utilize o papel aplicável do projeto em vez de inventar outro. O desenho de Skills é responsabilidade do Skill Specialist, que define gatilhos, minimiza o contexto e valida o comportamento.

Carregue a Skill do papel instalado pelo nome; ao trabalhar neste repositório, leia seu `SKILL.md` em `skills/roles/`. Em seguida, carregue apenas as capacidades indicadas pelo papel que a atividade exige (em `skills/capabilities/` neste repositório). Se uma capacidade estiver indisponível, utilize o equivalente aprovado pelo projeto ou informe a lacuna. Confirme a disponibilidade das Skills e obtenha autorização para instalar conteúdo externo.

## Navegação de contexto

Após cumprir as instruções de entrada obrigatórias, acesse diretamente a fonte conhecida. Se precisar descobrir a localização, consulte o índice mais próximo da necessidade. Carregue apenas os documentos pertinentes e amplie a leitura quando a atividade exigir. Para organizar ou revisar a navegação, utilize a referência de navegação da capability `documentation-standards`.

## Contribuição

- Mantenha os papéis focados em responsabilidades, limites de atuação e seleção de capacidades; concentre os procedimentos reutilizáveis nas capacidades.
- Escreva o conteúdo metodológico das Skills, o README.md e o AGENTS.md em português do Brasil (PT-BR). Mantenha em inglês os nomes de papéis e Skills, identificadores de status, código e scripts. Os nomes das Skills devem ser únicos em todo o catálogo e idênticos aos nomes de seus diretórios.
- Preserve as políticas específicas do projeto no AGENTS.md consumidor. O conteúdo público deve conter somente informações adequadas à distribuição pública, sem credenciais, detalhes internos ou links privados.
- Mantenha o `SKILL.md` como entrada concisa, com regras essenciais e links diretos para referências temáticas em `references/`. Carregue somente a referência que resolve a necessidade atual.
- Ao identificar um novo problema recorrente, amplie a referência responsável ou acrescente uma referência temática quando houver uma responsabilidade distinta. Atualize o roteamento no `SKILL.md`; evite duplicação normativa e subdivisões sem necessidade.
- Atualize o catálogo no README ao adicionar, renomear ou remover uma Skill.
- Execute `python3 scripts/validate_skills.py` antes de abrir um PR. Utilize uma branch dedicada à revisão; mantenha a main como fonte de distribuição aceita. A aprovação humana e o merge são etapas distintas da abertura do PR.
- Inclua as linhas de atribuição `Agent: <identifier>` e `Role: <active role>` nos commits criados por agentes.
