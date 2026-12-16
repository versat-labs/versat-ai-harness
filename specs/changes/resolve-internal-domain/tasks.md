---
sdd_version: 3
change: resolve-internal-domain
tasks:
  - id: TASK-001
    description: Update the project schema, shared base and guided bootstrap inputs.
    requirements: [REQ-001, REQ-004]
    status: pending
  - id: TASK-002
    description: Retire the domain catalog and verify the four remaining Standards layers.
    requirements: [REQ-002, REQ-003]
    status: pending
  - id: TASK-003
    description: Update fixtures and cover composition, provider success and failure paths.
    requirements: [REQ-001, REQ-002, REQ-003]
    status: pending
  - id: TASK-004
    description: Document the compatibility boundary and account for the retired policies.
    requirements: [REQ-001, REQ-002, REQ-003, REQ-004]
    status: pending
  - id: TASK-005
    description: Rehearse migration and rollback with a pinned legacy consumer.
    requirements: [REQ-002, REQ-003, REQ-004]
    status: pending
  - id: TASK-006
    description: Observe guided bootstrap and verify the complete candidate against the approved plan.
    requirements: [REQ-001, REQ-002, REQ-003, REQ-004]
    status: pending
review:
  revision: 2
  state: awaiting-approval
  blockers: []
  upstream:
    proposal: 52c19113289295adfdbeb0c4460701e2f4e3f6c0163fc6ec53a46e1594e91f23
    design: ed5316f825c56982e5f0476706231bed3e13f974611e81e5e8d9497dcee3c4b1
  approval: null
validation:
  plan_digest: null
  results: []
  assessments: []
  findings: []
closure: active
---

# Remove business domains from the Harness

[Issue #77](https://github.com/versat-labs/versat-ai-harness/issues/77) · [Requirements R2](requirements.md) · [Design R2](design.md) · [ADR-0026](../../../docs/decisions/0026-remove-business-domains.md)

Revision 2 retains the six tasks and their acceptance criteria. The implementation from `514e94e` is present. Pending status means each task needs confirmation against the integrated tree after [PR #76](https://github.com/versat-labs/versat-ai-harness/pull/76). Reuse the existing work and correct any integration defects within the approved scope. Preserve the previous evidence as history and record fresh results separately.

- [ ] TASK-001 — Update the project schema, shared base and guided bootstrap inputs.

  Set the project schema and base manifest to version 2. Remove the domain property and its requirement. Review the bootstrap Skill and its examples against the selected schema. Keep product discovery, the unresolved lock placeholder and the existing composition rules. Align the English, Portuguese and Spanish bootstrap instructions. Preserve the optional release guidance for products with an established version.

  **Done when** all five profiles inherit the revised identity, including hybrid composition. The original visibility options work, missing required fields and extra properties fail, and new project instructions ask for no classification. Verify with CHECK-001, CHECK-002 and CHECK-004.

- [ ] TASK-002 — Retire the domain catalog and verify the four remaining Standards layers.

  Advance the canonical index to version 2 and retire its domain mapping and active domain documents. Update `scripts/testing/provider.py` to resolve the distinct union of core, profile, technologies and criticality. Keep the version 1 lock format, provenance checks, exact path and digest comparison and CLI contract. Diagnose obsolete fields, incompatible versions and stale domain paths without rewriting inputs.

  **Done when** the revised base with an exact lock reports the expected sorted selection. Invalid contexts and stale inputs yield actionable failures before suites start. CHECK-001 and CHECK-003 cover current and legacy inputs.

- [ ] TASK-003 — Update fixtures and cover composition, provider success and failure paths.

  Extend the consumer, CI and security tests named in CHECK-001. Update both Skill fixture families under `tests/skills/`. Confirm that the shared consumer snapshot includes `scripts/release` and the security fixture includes `validators/release`. Run the product release regressions with the merged provider. Use the shipped base manifest byte-for-byte and derive expected paths independently from the index. Retain all profile and criticality combinations, visibility controls, core artifact and security policies, and passing and failing Python suite examples.

  **Done when** the maintained tests exercise the full CHECK-001 matrix, including overlapping technology paths, malformed locks, dirty providers and obsolete inputs. Assert the specific exit and reason for each failure and prove that an invalid provider prevents execution of a sentinel command.

- [ ] TASK-004 — Document the compatibility boundary and account for the retired policies.

  Verify that ADR-0003 points to ADR-0026, ADR-0025 remains the release decision and both Unreleased entries are preserved. Align the architecture overview, Standards and validator references, composition and validation guides, examples and Unreleased breaking-change entry. Update maintenance guidance in all three languages with the review, adoption and recovery sequence.

  **Done when** CHECK-004 traces all twelve prior rules to migration guidance using the 0.6.0 source. Readers can locate applicable obligations in their own specifications or policies, preserve existing pins, recognize obsolete inputs and reverse an upgrade. Historical evidence stays intact.

- [ ] TASK-005 — Rehearse migration and rollback with a pinned legacy consumer.

  Rerun the local `tests/execution/check_domain_migration.py` exercise outside ordinary discovery. Follow CHECK-003 using the exact 0.6.0 commit and a clean candidate snapshot. Retain an untouched control and the original bytes. Test the legacy field and stale lock separately, then migrate a finance project and restore its previous provider, manifest and lock together.

  **Done when** both incompatible combinations fail as specified, the migrated selection verifies, unrelated settings and the control remain unchanged, and rollback restores the original bytes and successful selection. Record both provider identities. Missing history leaves this check unverified.

- [ ] TASK-006 — Observe guided bootstrap and verify the complete candidate against the approved plan.

  Use the two versioned synthetic briefs under `tests/skills/bootstrap/` with a fresh snapshot of the integrated provider. Exercise the shared library and ERP sequentially under CHECK-002, with one supervised attempt per case and a 600-second limit per attempt including review. Inspect actual questions, reuse of supplied context, generated files and independently verified locks. Record missing suites and unavailable observations. Keep all attempts.

  **Done when** all four required Design checks pass on current inputs. Run `./scripts/validate/run.sh --quality-base origin/main` for CHECK-001 and reconcile the observed bootstrap and migration results with CHECK-004. Assess all 14 acceptance scenarios and three retained regression obligations individually. Resolve open findings and rerun affected checks after any input change.

## Dependencies

| Task | Prerequisites | Reason |
| --- | --- | --- |
| TASK-001 | Approved Tasks and explicit implementation request | Establish the new identity contract. |
| TASK-002 | TASK-001 contract | Update the reader and index together with the new manifest. |
| TASK-003 | TASK-001 and TASK-002 changes | Exercise the integrated provider and update existing consumers used by tests. |
| TASK-004 | TASK-001 and TASK-002 changes | Document actual inputs, selection and recovery diagnostics. |
| TASK-005 | TASK-003 fixtures and TASK-004 instructions | Rehearse the documented sequence against the two providers. |
| TASK-006 | Candidate from TASK-001 through TASK-005 | Assess the complete candidate and close the earlier tasks against their required evidence. |

Dependencies refer to available work products. Final checks can establish completion for several tasks together. Keep the schema, resolver and fixture changes in the same reviewed delivery. An intermediate state with incompatible contracts is unsuitable for adoption.

## Risks and limits

The primary risks are silent loss of business obligations and mixing old and new provider inputs. Preserve prior pins and require the documented policy review and rollback exercise. Use disposable local consumers only. Publishing a release, modifying real consumers, submitting a PR and merging remain outside this plan.

## Planning review

Tasks R2 awaits review against approved Design R2 and ADR-0026.

Superseded R1 retained for traceability. The developer replied “Aprovo as Tasks R1. Avance para a implementação.” in the issue #77 chat. [Prior plan, approvals and evidence](https://github.com/versat-labs/versat-ai-harness/blob/514e94ec1fefa3fcc01d1107566c34f3efeea08b/specs/archive/resolve-internal-domain/tasks.md) are preserved in the archived commit at digest `e8f01779cfa0f2328cc5ac3482a7d0ffbe0fed0160d8475fb3d0574002f6705d`. The original ADR reference belongs to that revision. The earlier approval applies only to R1.

## Progress

The branch integrates the release workflow from `e55cc15`. This plan awaits review before renewed execution.

## Validation evidence

[Previous evidence](../../../docs/validation/resolve-internal-domain/) belongs to the prior inputs. No results from the first delivery have been credited to R2.

## Delivery

The PR remains a draft. Repeat the selected delivery validation and documentary archive checks on the integrated tree before submitting for review.
