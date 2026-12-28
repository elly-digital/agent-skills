---
name: documentation-standards
description: Write or review structured project documentation, decisions, stories, tasks, status summaries, and review records for clarity, concision, traceability, and semantic consistency.
---

# Documentation Standards

## Apply semantic boundaries

- Status: one value from the artifact's defined lifecycle. Put explanations, next actions and blockers in their own sections.
- Context: the facts or problem motivating the work.
- Objective: the outcome to achieve.
- Decision: the selected solution, its applicable conditions and material rationale.
- Scope: the deliverables and boundaries.
- Acceptance criteria: observable evidence that the outcome is satisfied.
- Blocker: an actual impediment, its impact and the condition that resolves it.
- Evidence: observed results and relevant source references. Distinguish facts from assumptions and proposals.

Include only sections useful to the artifact. Keep indexes and directly related summaries consistent with the authoritative record.

## Write decisions affirmatively

State what will happen, who or what owns the behavior, and under which conditions. Use precise subjects and verbs. Leave alternatives in a trade-off section only when they explain a material choice. Keep explicit exclusions when needed to enforce security, architecture, or scope.

Before: "We will not query the database on every request or call the identity provider to validate every token."

After: "The API validates the token signature and expiration locally using the issuer's public keys." (Use only if this is the approved decision; record additional required validation separately.)

If a decision remains open, label it as a proposal or open question with an owner and resolution condition; never convert a guess into a decision.

## Record time only when meaningful

Use Git history for routine creation, edit and decision timestamps. Retain dates that change interpretation or operations: deadlines, expiry, effective dates, observation windows, incident chronology, or mandatory audit requirements. Keep exact commit or review references when they identify evidence rather than merely duplicate edit history.

## Final check

Read each field for its intended purpose. Replace narrative statuses, redundant prohibitions and repeated explanations. Confirm that each decision can be understood and executed without the conversation that produced it.
