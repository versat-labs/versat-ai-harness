# ADR-0026 — Resolve Standards without business domains

- Status: Accepted with Design R2
- Decision evidence: Developer reply in the PR #78 conversation, “Aprovo o Design R2 e a ADR-0026. Avance para a resolução dos conflitos do PR #78.”
- Prior review: The same decision was approved on the issue branch as ADR-0025 before [PR #76](https://github.com/versat-labs/versat-ai-harness/pull/76) assigned that number to product releases. The developer wrote “Aprovo o Design R1 e a ADR-0025. Avance para as Tasks.”
- Change: [Issue #77](https://github.com/versat-labs/versat-ai-harness/issues/77), `resolve-internal-domain`
- Supersedes [ADR-0003](0003-declarative-context-resolution.md)
- Preserves [exact adoption](0004-versioned-snapshots-and-lockfiles.md), [template composition](0007-composable-project-templates.md) and [visibility-based validation](0024-private-local-pre-pr-validation.md)

## Context

ADR-0003 made Standards selection reproducible by resolving project metadata through one index. Its single business domain forces a cross-functional product to select one area and a general-purpose library to invent one. In Harness 0.6.0 even the base template selects a value absent from the catalog. A placeholder can therefore prevent verification, while an arbitrary valid choice can silently select the wrong policies.

## Decision

Keep declarative resolution. Remove business classification from the project identity and the active Standards catalog. The provider computes the distinct union of the following index entries.

1. `core.always`
2. The selected profile
3. Every declared technology
4. The selected criticality

Use schema version 2 for the project manifest and Standards index. Both lose a field that earlier readers expected. Keep the lock format at version 1 because the exact provider pin and path, version and digest records keep their shape. Provider versions and commits remain independently pinned. Reject mixed contracts with migration guidance.

Project visibility continues to control validation and repository security procedures. In particular, `internal` remains a valid visibility. Product discovery records relevant business context. Teams retain applicable business obligations in their project specifications or governing policies. No classification is derived from the brief, repository name or visibility.

## Alternatives

- Registering `internal` with an empty selection would fix the copied template while leaving every project responsible for classifying itself.
- Optional or multiple domains would retain a second policy selection problem. A missing classification could quietly suppress a required control.
- Promoting all four documents to core would impose finance, marketing, sales and customer support obligations on unrelated projects.

## Consequences

The change breaks compatibility at explicit adoption. A team can continue using its exact previous provider. Before switching, it reviews the retired controls, records the location of those still applicable, updates the manifest and regenerates the lock from the selected provider in one reviewed change. Reverting that change restores the matching provider, identity and lock.

The provider verifies the technical selection and file integrity. Reviewers remain responsible for checking that business obligations are addressed. A successful verification cannot establish that a project retained its business controls.
