---
name: workflow-governance
description: Define or apply artifact lifecycles and transitions for stories, tasks, reviews, and approvals; normalize statuses and distinguish planned dependencies from actual blockers.
---

# Workflow Governance

## Identify the governing lifecycle

Use the project's authoritative vocabulary and transition rules. When a lifecycle is undefined, propose a controlled vocabulary for human approval before normalizing existing records. A status is a single machine-readable state, not a progress report.

Suggested default for delivery artifacts when no project policy exists:

| Status | Meaning |
|---|---|
| draft | Work is being defined. |
| ready-for-review | Definition is complete and awaiting approval. |
| approved | Authorized for execution. |
| in-progress | Execution has started. |
| blocked | An unresolved impediment prevents the next permitted action. |
| ready-for-validation | Execution is complete and awaits the required validation or review. |
| completed | Acceptance criteria and required approvals are satisfied. |
| cancelled | Work was intentionally discontinued. |

Typical transitions: draft → ready-for-review → approved → in-progress → ready-for-validation → completed. Return to draft for refinement changes or in-progress for implementation corrections. Move to blocked only for a genuine impediment; record the previous state, cause, owner or decision needed, and unblock condition separately. Resume the relevant prior state when resolved. Cancellation requires the applicable authority.

## Apply the lifecycle

- Keep refinement approval, execution progress and implementation acceptance distinct. Use the project's authorized checkpoint (for example, an approved definition merged to the default branch).
- Mark work complete only after required evidence and acceptance are available.
- Record planned dependencies and execution order separately from status; a future task waiting its planned turn is not automatically blocked.
- Apply review outcomes as a separate controlled field when required; record exact reviewed revision and actionable findings.
- Update the authoritative artifact and directly affected indexes together. Do not invent approval, merge or deployment evidence.
- Preserve the project's human checkpoints and branch policy. When authorized to commit on behalf of a user, follow their attribution convention and distinguish commits from review, merge and deployment.
