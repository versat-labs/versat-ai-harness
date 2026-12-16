---
sdd_version: 3
change: resolve-internal-domain
tasks:
  - id: TASK-001
    description: Update the project schema, shared base and guided bootstrap inputs.
    requirements: [REQ-001, REQ-004]
    status: completed
  - id: TASK-002
    description: Retire the domain catalog and verify the four remaining Standards layers.
    requirements: [REQ-002, REQ-003]
    status: completed
  - id: TASK-003
    description: Update fixtures and cover composition, provider success and failure paths.
    requirements: [REQ-001, REQ-002, REQ-003]
    status: completed
  - id: TASK-004
    description: Document the compatibility boundary and account for the retired policies.
    requirements: [REQ-001, REQ-002, REQ-003, REQ-004]
    status: completed
  - id: TASK-005
    description: Rehearse migration and rollback with a pinned legacy consumer.
    requirements: [REQ-002, REQ-003, REQ-004]
    status: completed
  - id: TASK-006
    description: Observe guided bootstrap and verify the complete candidate against the approved plan.
    requirements: [REQ-001, REQ-002, REQ-003, REQ-004]
    status: completed
review:
  revision: 2
  state: approved
  blockers: []
  upstream:
    proposal: 52c19113289295adfdbeb0c4460701e2f4e3f6c0163fc6ec53a46e1594e91f23
    design: ed5316f825c56982e5f0476706231bed3e13f974611e81e5e8d9497dcee3c4b1
  approval:
    source: "Developer reply following the Tasks R2 review for PR #78"
    quote: "Aprovo as Tasks R2. Avance para a revalidação e o novo arquivamento SDD."
    revision: 2
    digest: 4cc3fe58aff59c6df3e78b7be5fd07f55a708b125a86edee42502dda8865fd09
validation:
  plan_digest: 4cc3fe58aff59c6df3e78b7be5fd07f55a708b125a86edee42502dda8865fd09
  results:
  - check: CHECK-001
    result: pass
    evidence: docs/validation/resolve-internal-domain/r2/package.txt
    revision: 'PR #78 integrated tree on 7e02dbc3addd1acc2ec0d81066ede32eb60c0622, input SHA-256 2fdee91c84b3f06467cf2d0b77135c77b1f9d8829086831c8ce4c3c0aeb55f3e'
    input_digest_before: 2fdee91c84b3f06467cf2d0b77135c77b1f9d8829086831c8ce4c3c0aeb55f3e
    input_digest_after: 2fdee91c84b3f06467cf2d0b77135c77b1f9d8829086831c8ce4c3c0aeb55f3e
    context:
      execution: local
      environment: macOS arm64, Python 3.11.4, Git, requirements-validation.txt
      observed: true
  - check: CHECK-002
    result: pass
    evidence: docs/validation/resolve-internal-domain/r2/bootstrap.md
    revision: 'PR #78 integrated tree on 7e02dbc3addd1acc2ec0d81066ede32eb60c0622, input SHA-256 09cc466204deb7462acbe50675e46732b641c4e51a6f5ccb2b35d6971b7e5a87'
    input_digest_before: 09cc466204deb7462acbe50675e46732b641c4e51a6f5ccb2b35d6971b7e5a87
    input_digest_after: 09cc466204deb7462acbe50675e46732b641c4e51a6f5ccb2b35d6971b7e5a87
    context:
      execution: local
      environment: macOS arm64, Python 3.11.4, Git, requirements-validation.txt
      observed: true
  - check: CHECK-003
    result: pass
    evidence: docs/validation/resolve-internal-domain/r2/migration.json
    revision: 'PR #78 integrated tree on 7e02dbc3addd1acc2ec0d81066ede32eb60c0622, input SHA-256 7849e25e73eac33aae1aaccd3586870baf6538c807d7c61ae8ad8baa3365e6ef'
    input_digest_before: 7849e25e73eac33aae1aaccd3586870baf6538c807d7c61ae8ad8baa3365e6ef
    input_digest_after: 7849e25e73eac33aae1aaccd3586870baf6538c807d7c61ae8ad8baa3365e6ef
    context:
      execution: local
      environment: macOS arm64, Python 3.11.4, Git, requirements-validation.txt
      observed: true
  - check: CHECK-004
    result: pass
    evidence: docs/validation/resolve-internal-domain/r2/review.md
    revision: 'PR #78 integrated tree on 7e02dbc3addd1acc2ec0d81066ede32eb60c0622, input SHA-256 b269a4cde3a70a26a03ef541a08da6decfda711cff2d07762fdf4c8be4850c25'
    input_digest_before: b269a4cde3a70a26a03ef541a08da6decfda711cff2d07762fdf4c8be4850c25
    input_digest_after: b269a4cde3a70a26a03ef541a08da6decfda711cff2d07762fdf4c8be4850c25
    context:
      execution: local
      environment: macOS arm64, Python 3.11.4, Git, requirements-validation.txt
      observed: true
  assessments:
  - obligation:
      local:
        requirement: REQ-001
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/resolve-internal-domain/r2/package.txt
    explanation: The shared schema 2 base validated for all five composed profiles, including both hybrid modules.
  - obligation:
      local:
        requirement: REQ-001
        scenario: 2
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/resolve-internal-domain/r2/bootstrap.md
    explanation: Both supervised runs reused their briefs, obtained a missing owner and preserved business context in
      the overview without a classification prompt or field.
  - obligation:
      local:
        requirement: REQ-001
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/resolve-internal-domain/r2/package.txt
    explanation: Private, public and internal retained their asset selections. Missing owner and extra property were
      rejected.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    - CHECK-004
    evidence: docs/validation/resolve-internal-domain/r2/review.md
    explanation: The active index and catalog have no business layer. The revised selection omitted all retired paths.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 2
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/resolve-internal-domain/r2/package.txt
    explanation: Only the placeholder lock was replaced in the shipped base. Verification returned the expected sorted
      paths with exit 0.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/resolve-internal-domain/r2/package.txt
    explanation: Every profile and criticality retained the core artifact and security rules. Empty technologies and
      both Python and FastAPI orders produced distinct paths.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 4
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/resolve-internal-domain/r2/package.txt
    explanation: Invalid profile, criticality and technology returned exit 2 and identified the affected context.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 5
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/resolve-internal-domain/r2/package.txt
    explanation: The wrapper rejected pin, cleanliness, selection and integrity mutations before starting the sentinel.
      Its valid control executed the sentinel.
  - obligation:
      local:
        requirement: REQ-003
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    - CHECK-003
    evidence: docs/validation/resolve-internal-domain/r2/migration.json
    explanation: Independent field and path mutations failed with actionable messages and left both input copies unchanged.
  - obligation:
      local:
        requirement: REQ-003
        scenario: 2
    result: pass
    checks:
    - CHECK-003
    evidence: docs/validation/resolve-internal-domain/r2/migration.json
    explanation: The migrated finance fixture verified without any domain entry and kept unrelated project settings.
  - obligation:
      local:
        requirement: REQ-003
        scenario: 3
    result: pass
    checks:
    - CHECK-003
    evidence: docs/validation/resolve-internal-domain/r2/migration.json
    explanation: The control stayed verified. Restoring the saved inputs and previous checkout reproduced the original
      successful result and file bytes.
  - obligation:
      local:
        requirement: REQ-004
        scenario: 1
    result: pass
    checks:
    - CHECK-004
    evidence: docs/validation/resolve-internal-domain/r2/review.md
    explanation: All twelve former controls have a review step in each maintenance guide, with applicability decided
      per project.
  - obligation:
      local:
        requirement: REQ-004
        scenario: 2
    result: pass
    checks:
    - CHECK-004
    evidence: docs/validation/resolve-internal-domain/r2/review.md
    explanation: ADR-0026 supersedes ADR-0003. The architecture example passed schema validation. ADR-0025 and both Unreleased
      entries remain intact.
  - obligation:
      local:
        requirement: REQ-004
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    - CHECK-004
    evidence: docs/validation/resolve-internal-domain/r2/review.md
    explanation: Locale coverage passed and the three guide pairs agree on required inputs, failure recovery, provider
      adoption and rollback.
  - obligation:
      regression:
        impact: 3
        scenario: 1
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/resolve-internal-domain/r2/bootstrap.md
    explanation: Both agents identified their project from the brief and asked for its owner. The overviews preserve
      the importer and cross-team reconciliation problems.
  - obligation:
      regression:
        impact: 4
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/resolve-internal-domain/r2/package.txt
    explanation: Every profile and criticality pair included the shared agent artifact Standard.
  - obligation:
      regression:
        impact: 5
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    - CHECK-003
    evidence: docs/validation/resolve-internal-domain/r2/migration.json
    explanation: The Python wrapper exposed both success and failure. The migration run independently verified both pinned
      checkouts.
  findings: []
closure: prepared
---

# Remove business domains from the Harness

[Issue #77](https://github.com/versat-labs/versat-ai-harness/issues/77) · [Requirements R2](requirements.md) · [Design R2](design.md) · [ADR-0026](../../../docs/decisions/0026-remove-business-domains.md)

Revision 2 retains the six tasks and their acceptance criteria. The implementation from `514e94e` is present. Pending status means each task needs confirmation against the integrated tree after [PR #76](https://github.com/versat-labs/versat-ai-harness/pull/76). Reuse the existing work and correct any integration defects within the approved scope. Preserve the previous evidence as history and record fresh results separately.

- [x] TASK-001 — Update the project schema, shared base and guided bootstrap inputs.

  Set the project schema and base manifest to version 2. Remove the domain property and its requirement. Review the bootstrap Skill and its examples against the selected schema. Keep product discovery, the unresolved lock placeholder and the existing composition rules. Align the English, Portuguese and Spanish bootstrap instructions. Preserve the optional release guidance for products with an established version.

  **Done when** all five profiles inherit the revised identity, including hybrid composition. The original visibility options work, missing required fields and extra properties fail, and new project instructions ask for no classification. Verify with CHECK-001, CHECK-002 and CHECK-004.

- [x] TASK-002 — Retire the domain catalog and verify the four remaining Standards layers.

  Advance the canonical index to version 2 and retire its domain mapping and active domain documents. Update `scripts/testing/provider.py` to resolve the distinct union of core, profile, technologies and criticality. Keep the version 1 lock format, provenance checks, exact path and digest comparison and CLI contract. Diagnose obsolete fields, incompatible versions and stale domain paths without rewriting inputs.

  **Done when** the revised base with an exact lock reports the expected sorted selection. Invalid contexts and stale inputs yield actionable failures before suites start. CHECK-001 and CHECK-003 cover current and legacy inputs.

- [x] TASK-003 — Update fixtures and cover composition, provider success and failure paths.

  Extend the consumer, CI and security tests named in CHECK-001. Update both Skill fixture families under `tests/skills/`. Confirm that the shared consumer snapshot includes `scripts/release` and the security fixture includes `validators/release`. Run the product release regressions with the merged provider. Use the shipped base manifest byte-for-byte and derive expected paths independently from the index. Retain all profile and criticality combinations, visibility controls, core artifact and security policies, and passing and failing Python suite examples.

  **Done when** the maintained tests exercise the full CHECK-001 matrix, including overlapping technology paths, malformed locks, dirty providers and obsolete inputs. Assert the specific exit and reason for each failure and prove that an invalid provider prevents execution of a sentinel command.

- [x] TASK-004 — Document the compatibility boundary and account for the retired policies.

  Verify that ADR-0003 points to ADR-0026, ADR-0025 remains the release decision and both Unreleased entries are preserved. Align the architecture overview, Standards and validator references, composition and validation guides, examples and Unreleased breaking-change entry. Update maintenance guidance in all three languages with the review, adoption and recovery sequence.

  **Done when** CHECK-004 traces all twelve prior rules to migration guidance using the 0.6.0 source. Readers can locate applicable obligations in their own specifications or policies, preserve existing pins, recognize obsolete inputs and reverse an upgrade. Historical evidence stays intact.

- [x] TASK-005 — Rehearse migration and rollback with a pinned legacy consumer.

  Rerun the local `tests/execution/check_domain_migration.py` exercise outside ordinary discovery. Follow CHECK-003 using the exact 0.6.0 commit and a clean candidate snapshot. Retain an untouched control and the original bytes. Test the legacy field and stale lock separately, then migrate a finance project and restore its previous provider, manifest and lock together.

  **Done when** both incompatible combinations fail as specified, the migrated selection verifies, unrelated settings and the control remain unchanged, and rollback restores the original bytes and successful selection. Record both provider identities. Missing history leaves this check unverified.

- [x] TASK-006 — Observe guided bootstrap and verify the complete candidate against the approved plan.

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

The developer approved Tasks R2 against Design R2 and ADR-0026 and requested revalidation and documentary closure.

Superseded R1 retained for traceability. The developer replied “Aprovo as Tasks R1. Avance para a implementação.” in the issue #77 chat. [Prior plan, approvals and evidence](https://github.com/versat-labs/versat-ai-harness/blob/514e94ec1fefa3fcc01d1107566c34f3efeea08b/specs/archive/resolve-internal-domain/tasks.md) are preserved in the archived commit at digest `e8f01779cfa0f2328cc5ac3482a7d0ffbe0fed0160d8475fb3d0574002f6705d`. The original ADR reference belongs to that revision. The earlier approval applies only to R1.

## Progress

All six tasks were confirmed against the integrated tree at `7e02dbc` with the release changes from `e55cc15`. No further implementation changes were needed. All four local checks passed for Tasks R2, covering 14 acceptance scenarios and three regression obligations. [R1 evidence](../../../docs/validation/resolve-internal-domain/) remains historical.

## Validation evidence

- [Package](../../../docs/validation/resolve-internal-domain/r2/package.txt) — `./scripts/validate/run.sh --quality-base origin/main` passed 325 tests across four suites, including product release coverage. The inventory ran before these assessments were recorded. Its historical warnings concern other dossiers.
- [Guided bootstrap](../../../docs/validation/resolve-internal-domain/r2/bootstrap.md) — the library and ERP each reached the first planning review in one attempt. Independent lock and planning verification passed. Application readiness remains unverified for both synthetic projects.
- [Migration](../../../docs/validation/resolve-internal-domain/r2/migration.json) — `python tests/execution/check_domain_migration.py --previous 0e8c64ffa1897aa1142f74fb769edd802872a90a` passed both rejection cases, explicit adoption, unchanged control and byte-identical rollback.
- [Documentation](../../../docs/validation/resolve-internal-domain/r2/review.md) — reviewed all twelve obligations, the three languages and both integrated decisions.

## Delivery

The developer requested documentary closure on the existing draft PR #78. Independent review, CI and remote protection verification remain separate delivery requirements. No release, merge, deployment or consumer upgrade is recorded here.
