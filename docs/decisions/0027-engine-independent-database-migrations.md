# ADR-0027 — Separate migration history checks from database execution

- Status: Accepted with Design R1
- Decision evidence: Developer reply after Gate 2 in the issue #30 Codex conversation, “Aprovo o Design R1 e a ADR-0027. Avance para as Tasks.”
- Date: 2026-12-16
- Change: [Issue #30](https://github.com/versat-labs/versat-ai-harness/issues/30), `database-migration-standards`
- Related: [ADR-0004](0004-versioned-snapshots-and-lockfiles.md), [ADR-0009](0009-execution-adapters.md), [ADR-0011](0011-root-portable-plugin-package.md), [ADR-0015](0015-explicit-test-execution-and-skill-evaluations.md), [ADR-0024](0024-private-local-pre-pr-validation.md) and [ADR-0026](0026-remove-business-domains.md)

## Context

The only database technology in the Standards index is PostgreSQL. An application can own persistent data without a matching catalog entry. A file extension cannot tell a reviewer whether an old service still needs a field, or whether a failed operation committed part of a backfill.

The team approved common validation in the Harness and execution in each consumer. The architecture needs to define where one team's evidence ends and the other team's responsibility begins.

## Decision

Resolve a shared Standard through the existing core layer. Its migration obligations apply when a service owns persistent changes. Technology guidance can add controls. Preserve exact provider adoption and the existing project identity schema.

Use a versioned, declarative history per service in the consumer repository. The history identifies the starting state, target scope and ordered changes. It references immutable migration artifacts in their native formats. A read-only Harness validator compares committed inputs with trusted prior history and checks the declared changes. It treats migration contents as bytes. It has no database client, tool commands or deployment credentials.

Consumers keep their migration framework and authoritative record of applied changes. Their automated tests exercise both application versions on representative data. Their deployment pipeline verifies the release, target, authorization, history and results before advancing. It provides exclusion across concurrent attempts, reconciles uncertain outcomes and controls destructive operations. A successful history check grants no execution authority.

## Alternatives

- Extending only the PostgreSQL rule would leave stores outside the technology catalog uncovered.
- A common migration runner would require engine-specific decisions about locking, consistency and recovery. It would also give the Harness a new privileged execution role.
- Written guidance alone leaves duplicate identities and edited released artifacts undetected until a consumer supplies its own checks.

## Consequences

Teams maintain a small record alongside their native migrations. They can generate that record during authoring and review the committed result. The reference release must be available for comparison. Reviewers remain responsible for identifying undeclared changes and checking compatibility claims. A consumer must demonstrate safe execution on its actual engine before promoting a release.

Consumers without persistent state need no migration files or tools. When they adopt the new provider, their lock still records the shared Standard. Existing pinned consumers keep their current behavior. Restoring an earlier provider cannot undo a data change.
