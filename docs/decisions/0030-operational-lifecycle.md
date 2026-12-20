# ADR-0030 — Record operational stage in the project manifest

- Status: Accepted with Design R2
- Decision evidence: The developer replied “Sim” to the joint approval request for Design R2 and ADR-0029 and ADR-0030 in the issue #25 Codex conversation.
- Change: [Issue #25](https://github.com/versat-labs/versat-ai-harness/issues/25), approved Proposal and Requirements R4
- Extends [ADR-0026](0026-remove-business-domains.md) by replacing only its project manifest version for new adopters. Retains [ADR-0004](0004-versioned-snapshots-and-lockfiles.md), [ADR-0007](0007-composable-project-templates.md) and [ADR-0025](0025-routine-product-releases.md).

## Context

An early MVP may need only development resources. An internal MVP already relied on by staff can suffer a production outage. A release number, database, repository visibility or risk rating cannot distinguish them. The closed v2 manifest rejects additional project fields.

## Decision

Introduce project manifest v3 with required `project.lifecycle_stage` values `development`, `production` and `deprecated`. Bootstrap obtains confirmation from the product owner. Maintenance records explicit adoption. Store the reason, evidence references, commitments, deferred controls and reassessment triggers with the living product specification. The schema can establish a valid value. Only owner review and relevant observations can establish its accuracy.

Keep the index at v2 and the Standards lock at v1. Preserve the union of core, profile, technology and criticality. Apply stage within the resolved policy. Use criticality to determine the rigor of applicable controls. Resource ownership independently determines Terraform applicability.

| Evidence and intent | Required behavior |
| --- | --- |
| Development only, no live use or production destination | Allow a single development environment and documented operational deferrals. Retain review, tests, baseline security and explicit commitments. |
| Real internal or customer use, including an MVP | Require production obligations. Resolve a conflicting declaration before claiming readiness. |
| First production promotion | Require production evidence before promotion, even before first traffic. Obtain owner review of the transition. |
| Deprecated, still serving or retirement unverified | Retain production protections until verified shutdown. Preserve retention, access and disposal obligations after retirement. |
| Missing, invalid or contradictory facts | Withhold the affected readiness decision. Report the conflict and request review without rewriting the declaration. |

Reassess actual use, target and commitments at planning, validation, release review and promotion, including promotions without a release. Reevaluate on deprecation and reactivation. A test destination cannot lower a live product's obligations. A release without rollout cannot change the stage. A changed decision invalidates affected evidence.

## Alternatives and consequences

A default development phase could silently remove protections. Deriving stage from criticality or branch names would misclassify real workloads. Adding a resolution axis would make controls disappear when an input changes. A required owner-reviewed declaration plus evidence makes deferrals visible at the cost of an explicit schema migration.

Upgrade the provider, manifest, reviewed validation assets and exact lock together. Reject mixed contracts with remediation. Earlier pinned consumers continue unchanged. Rollback restores the previous compatible set and reassesses the actual service. It cannot reverse a deployment or exempt a live workload.
