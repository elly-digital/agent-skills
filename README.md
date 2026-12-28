# Elly Digital Agent Skills

Reusable roles and capabilities for software delivery, technical refinement and documentation governance.

## Install

Review the skills in this repository before installing them. Install the initial collection in the current project:

```sh
npx skills add elly-digital/agent-skills --skill '*' -a codex -a claude-code
```

Add `-g` for user-wide installation. Select only the agents and skills you need. For a role, install its relevant capabilities alongside it; role skills do not install dependencies automatically.

```sh
npx skills add elly-digital/agent-skills --skill tech-lead --skill documentation-standards --skill workflow-governance -a codex
```

Use `npx skills update` to update installed skills. For reproducible project installation, preserve the CLI lockfile and follow the consumer's dependency policy.

## Catalog

### Roles

| Skill | Responsibility |
|---|---|
| [tech-lead](skills/roles/tech-lead/SKILL.md) | Technical refinement, design and review |
| [developer](skills/roles/developer/SKILL.md) | Authorized implementation and validation |
| [structured-documentation-analyst](skills/roles/structured-documentation-analyst/SKILL.md) | Documentation consistency and governance |

### Capabilities

| Skill | Responsibility |
|---|---|
| [documentation-standards](skills/capabilities/documentation-standards/SKILL.md) | Semantic fields, assertive decisions and relevant evidence |
| [workflow-governance](skills/capabilities/workflow-governance/SKILL.md) | Controlled states, transitions and checkpoints |

## Adopt in a project

Copy the routing rules from [AGENTS.md](AGENTS.md) into your project's AGENTS.md, retaining your project-specific roles, architecture, approval checkpoints and repository conventions. Select a role by intent, then load only the capabilities required by the activity. A role is an entry point, not a mandatory sequence or authority escalation.

## Distribution

GitHub's default branch is the distribution source. The [skills.sh directory](https://skills.sh/) discovers public repositories through real CLI installations; there is no independent upload step. The workflow validates pull requests and, after changes reach main, validates an installation from the public repository in an isolated temporary consumer. This smoke test does not guarantee immediate directory indexing. Check the directory after the first genuine installation; if indexing is pending, install the collection in a real consumer project and allow time for discovery.

See [the catalog's publishing guidance](https://www.skills.sh/contact) and the [CLI reference](https://www.skills.sh/docs/cli).

## Contribute

Add or update skills via a pull request. Run `python3 scripts/validate_skills.py` locally and review the role-to-capability mapping and examples. The initial catalog covers the roles and capabilities above; additional roles and operational skills should be introduced incrementally through reviewed PRs.

Licensed under [Apache 2.0](LICENSE).
