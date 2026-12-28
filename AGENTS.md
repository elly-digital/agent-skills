# Agent routing

Use this repository to develop public, project-independent Agent Skills. The user's request, repository instructions and approved project contracts determine authority and scope.

## Identify the role

Honor an explicitly requested role. Otherwise identify the primary outcome from the current request and conversation:

| Primary outcome | Role skill |
|---|---|
| Technical analysis, refinement, decomposition or code review | `tech-lead` |
| Implementation, tests or executing a technical task | `developer` |
| Documentation audit, consistency or governance | `structured-documentation-analyst` |

When the match is clear, load the role directly. When it is ambiguous, resolve from context or ask only if the choice materially affects the delivery. For work outside these roles, use the applicable project role rather than inventing a role. Designing skills uses the skill specialist responsibility: define triggers, minimize context and validate behavior.

Load the installed role skill by name; when working in this repository, read its `SKILL.md` under `skills/roles/`. Then load only the capabilities named by the role that the activity requires (under `skills/capabilities/` here). If a capability is unavailable, use its approved project equivalent or report the gap. Never assume installation or fetch arbitrary third-party skills without authorization.

## Contribute

- Keep roles focused on responsibility, boundaries and capability selection; keep reusable procedures in capabilities.
- Use English for public skills. Keep names globally unique and identical to their directory names.
- Preserve project-specific policy in the consumer's AGENTS.md; never include internal credentials, details or private links in public skills.
- Update the README catalog when adding, renaming or removing a skill.
- Run `python3 scripts/validate_skills.py` before opening a PR. Use a dedicated branch for review; keep main as the accepted distribution source. Human approval and merge remain distinct from creating a PR.
- Agent-created commits include `Agent: <identifier>` and `Role: <active role>` trailers.
