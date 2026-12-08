# ADR-0025 — Classify routine product releases by their generated Git changes

- Status: Accepted with Design R1 of `harness-release-workflow` on 2026-12-08
- Decision evidence: The developer approved Design R1 and ADR-0025 together in the release mechanism chat. The approval is recorded in the Design review.
- Related decisions: ADR-0011, ADR-0013, ADR-0017, ADR-0021 and ADR-0024

## Context

Releasing v0.6.0 required another dossier after the product changes had already passed through SDD. The archive selector rejects an empty selection on ready PRs and main pushes. The quality validator expects a new Unreleased entry when version files change. Consumers have their own product metadata and validation obligations. A private consumer's existing candidate report requires an SDD change ID and approved Tasks digest.

## Decision

Treat a routine release as applying a reproducible transformation to a reviewed product tree. Put the eligibility rule in the index-resolved Standards. Use the same offline calculation to prepare the patch and to recognize it in the local and CI validation entry points. Load the product contract and release inputs from the trusted comparison base. Keep ordinary SDD delivery for changes to the mechanism, its configuration or product behavior.

Distribute a single release skill through the Harness. A consumer adopts the capability through an exact provider and its own reviewed release configuration. Use a separate versioned candidate report variant for a private product release, retaining the evidence, visibility and independent-control guarantees of ADR-0024. Use the current maintainer's Git and GitHub authority for the protected PR, annotated tag and release. The operator can resume after the chat or network connection ends.

## Alternatives considered

A release label or path allowlist alone cannot distinguish a version update from another edit in the same manifest. Publishing on each push would assign release intent to ordinary merges and require a standing publisher. An additional version-only dossier duplicates previously reviewed product work. A dedicated release PR lets maintainers choose a coherent set of changes and lets reviewers inspect the exact transformation.

## Consequences

New product-version formats require a reviewed adapter or contract evolution. Updates to stable publication guidance can be made in a functional PR. The ordinary release can then touch only the declared version fields and changelog. A GitHub release records availability of the repository artifact. Rollout, registry distribution and announcement delivery retain their own owners and permissions.
