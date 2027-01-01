# Elly Digital Agent Skills

Papéis e capacidades reutilizáveis para desenvolvimento de software, refinamento técnico e governança documental.

## Instalação

Revise as Skills deste repositório antes de instalá-las. Instale a coleção inicial no projeto atual:

```sh
npx skills add elly-digital/agent-skills --skill '*' -a codex -a claude-code
```

Adicione `-g` para instalação global no ambiente do usuário. Selecione apenas os agentes e as Skills de que precisa. Ao instalar um papel, instale também suas capacidades relevantes; as Skills de papéis não instalam dependências automaticamente.

```sh
npx skills add elly-digital/agent-skills --skill tech-lead --skill documentation-standards --skill workflow-governance -a codex
```

Utilize `npx skills update` para atualizar as Skills instaladas. Para tornar a instalação de um projeto reproduzível, preserve o arquivo de lock da CLI e siga a política de dependências do projeto consumidor.

## Catálogo

### Papéis (Roles)

| Skill | Responsabilidade |
|---|---|
| [tech-lead](skills/roles/tech-lead/SKILL.md) | Refinamento técnico, desenho de soluções e revisão |
| [developer](skills/roles/developer/SKILL.md) | Implementação autorizada e validação |
| [structured-documentation-analyst](skills/roles/structured-documentation-analyst/SKILL.md) | Consistência e governança documental |

### Capacidades (Capabilities)

| Skill | Responsabilidade |
|---|---|
| [documentation-standards](skills/capabilities/documentation-standards/SKILL.md) | Responsabilidade semântica dos campos, decisões assertivas e evidências relevantes |
| [workflow-governance](skills/capabilities/workflow-governance/SKILL.md) | Estados controlados, transições e etapas de aprovação |

## Organização das capacidades

O `SKILL.md` de cada capacidade reúne regras essenciais e indica quando consultar os arquivos temáticos de `references/`. O agente carrega apenas a referência relevante. Ao evoluir uma regra operacional, altere sua referência responsável; crie novas referências somente para temas distintos e mantenha os links de entrada atualizados.

- [Estados e transições](skills/capabilities/workflow-governance/references/states.md)
- [Aprovação pela branch principal](skills/capabilities/workflow-governance/references/refinement-approval.md)
- [Execução e revisão](skills/capabilities/workflow-governance/references/execution-review.md)
- [Responsabilidade dos campos](skills/capabilities/documentation-standards/references/semantic-fields.md)
- [Redação assertiva](skills/capabilities/documentation-standards/references/decision-writing.md)
- [Relevância temporal e evidências](skills/capabilities/documentation-standards/references/time-and-evidence.md)
- [Registros de execução](skills/capabilities/documentation-standards/references/execution-records.md)
- [Navegação e carregamento de contexto](skills/capabilities/documentation-standards/references/context-navigation.md)

## Adoção em um projeto

Copie as regras de roteamento do [AGENTS.md](AGENTS.md) para o AGENTS.md do seu projeto, preservando os papéis específicos, a arquitetura, as etapas de aprovação e as convenções do repositório. Selecione o papel pela intenção da solicitação e carregue apenas as capacidades exigidas pela atividade. O papel é um ponto de entrada, não uma sequência obrigatória nem uma ampliação de autoridade.

## Distribuição

A branch principal do GitHub é a fonte de distribuição. O [catálogo skills.sh](https://skills.sh/) descobre repositórios públicos a partir de instalações reais pela CLI; não há uma etapa independente de envio de arquivos. O workflow valida os pull requests e, após as mudanças chegarem à main, verifica uma instalação do repositório público em um ambiente consumidor temporário e isolado. Esse teste de instalação não garante indexação imediata no catálogo. Confira o catálogo após a primeira instalação real; se a indexação estiver pendente, instale a coleção em um projeto consumidor real e aguarde a descoberta.

Consulte as [orientações de publicação do catálogo](https://www.skills.sh/contact) e a [referência da CLI](https://www.skills.sh/docs/cli).

## Contribuição

Adicione ou atualize Skills por meio de pull requests. Execute `python3 scripts/validate_skills.py` localmente e revise o mapeamento entre papéis e capacidades, bem como os exemplos. Introduza papéis e capacidades adicionais de forma incremental, por meio de PRs revisados.

O conteúdo metodológico é escrito em português do Brasil (PT-BR). Os nomes de papéis e Skills, identificadores de status, código e scripts permanecem em inglês.

Distribuído sob a licença [Apache 2.0](LICENSE).
