# ADR-0028 — Separate package resolution and advisory collection from dependency policy

- Status: Accepted with Design R1
- Decision evidence: Developer reply in the issue #31 Codex conversation, “Aprovo o Design técnico R1 e a ADR-0028 da Issue #31. Avance para as Tasks.”
- Change: [Issue #31](https://github.com/versat-labs/versat-ai-harness/issues/31), approved Proposal and Requirements R2
- Related decisions: ADR-0004, ADR-0007, ADR-0009, ADR-0011, ADR-0015, ADR-0017, ADR-0018, ADR-0024 and ADR-0026

## Context

A package manager can reproduce a vulnerable build. An advisory service can flag the same vulnerable version on both sides of a change. A current comparison needs the two resolved package sets, a common observation and a trusted decision about exceptions. Today the provider verifies Standards integrity and the private candidate verifier checks declared file digests. Neither observation answers those questions.

The team wants an ordinary update to use the current validation command, PR review and evidence. Private consumers must retain local-only execution. Routine validation cannot install arbitrary candidate code, create external updates or assume that a configured monitor is active.

## Decision

Resolve one dependency Standard through the core index. Apply it to managed package sets discovered from native inputs. Keep each ecosystem's resolution and lock format authoritative. The Python reference separates direct requirements from a generated, fully pinned and hashed installation file. Only an explicit maintenance operation proposes edits.

Use bounded execution adapters for Git inputs, native package resolution and advisory observations. Keep deterministic evaluation in the provider's validators. Evaluate both revisions against the same current observations. An identical finding must match the advisory, package, version and scope. A new high or critical finding blocks by default. Existing stricter controls retain precedence. Incomplete required evidence remains unverified.

Use the existing full validation and visibility routes. Extend the existing private candidate record with a sanitized dependency result when applicable, including freshness and graph binding. Keep raw package details restricted. No new approval stage, inventory service or publication authority follows from this decision.

Separate optional recurring proposals from required read-only checks. Teams may use a different manager, advisory source or update service if they preserve these outcomes. The example produces a local reviewable change without enabling a schedule or writing to a remote repository.

## Alternatives and consequences

- A central package graph and resolver would duplicate native metadata and require equivalent handling of every platform, marker and dependency syntax. An adapter must instead demonstrate that it covers the applicable inputs or return an explicit gap.
- Comparing two saved scan summaries would mix dependency changes with newly published advisories. Using a single observation for the union costs extra work on a cold run but allows the same package and version to be assessed once.
- Blocking every historical finding would couple unrelated changes to existing debt. Comparing only edited manifest lines would miss transitive changes. The selected approach requires a verifiable target, including during adoption.
- A hosted bot as the only check would leave disabled integrations and local-only consumers uncovered. Separate scheduled proposals add an optional maintenance tool while keeping the ordinary delivery decision independent of it.

A lost feed or unverifiable baseline can delay delivery. A bounded cache and a documented recovery path limit interruption without certifying stale data. Old providers keep their existing contract until a reviewed migration. No accepted ADR is superseded.
