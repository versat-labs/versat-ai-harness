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
  revision: 1
  state: approved
  blockers: []
  upstream:
    proposal: 52c19113289295adfdbeb0c4460701e2f4e3f6c0163fc6ec53a46e1594e91f23
    design: e8f5659fee48f03de87e2ed0b8fc7c8718990594b4e1364c8923c6e847eb043d
  approval:
    source: "Developer reply in the issue #77 conversation following the Tasks R1 review"
    quote: "Aprovo as Tasks R1. Avance para a implementação."
    revision: 1
    digest: e8f01779cfa0f2328cc5ac3482a7d0ffbe0fed0160d8475fb3d0574002f6705d
validation:
  plan_digest: e8f01779cfa0f2328cc5ac3482a7d0ffbe0fed0160d8475fb3d0574002f6705d
  results:
  - check: CHECK-001
    result: pass
    evidence: docs/validation/resolve-internal-domain/package.log.txt
    revision: 'Issue #77 working tree on 0e8c64f, input SHA-256 f1ee4302b702d3ed944089776f37251accdc6c4d71ea20f89aaf7e94e36500ad'
    input_digest_before: f1ee4302b702d3ed944089776f37251accdc6c4d71ea20f89aaf7e94e36500ad
    input_digest_after: f1ee4302b702d3ed944089776f37251accdc6c4d71ea20f89aaf7e94e36500ad
    context:
      execution: local
      environment: macOS arm64, Python 3.11.4, Git, requirements-validation.txt
      observed: true
  - check: CHECK-002
    result: pass
    evidence: docs/validation/resolve-internal-domain/bootstrap.md
    revision: 'Issue #77 working tree on 0e8c64f, input SHA-256 f1a6aa2b4f8ac27bd42a3457ca991ccce84f197b50a74c0cdbc51b4a33daa62e'
    input_digest_before: f1a6aa2b4f8ac27bd42a3457ca991ccce84f197b50a74c0cdbc51b4a33daa62e
    input_digest_after: f1a6aa2b4f8ac27bd42a3457ca991ccce84f197b50a74c0cdbc51b4a33daa62e
    context:
      execution: local
      environment: macOS arm64, Python 3.11.4, Git, requirements-validation.txt
      observed: true
  - check: CHECK-003
    result: pass
    evidence: docs/validation/resolve-internal-domain/migration.json
    revision: 'Issue #77 working tree on 0e8c64f, input SHA-256 aa14c4cdcd17492e02106aca77436fa426587a3285bb788278de8c6142059ae7'
    input_digest_before: aa14c4cdcd17492e02106aca77436fa426587a3285bb788278de8c6142059ae7
    input_digest_after: aa14c4cdcd17492e02106aca77436fa426587a3285bb788278de8c6142059ae7
    context:
      execution: local
      environment: macOS arm64, Python 3.11.4, Git, requirements-validation.txt
      observed: true
  - check: CHECK-004
    result: pass
    evidence: docs/validation/resolve-internal-domain/review.md
    revision: 'Issue #77 working tree on 0e8c64f, input SHA-256 1ef23ac12c9c1646d3b705dca2bd7b5dc91e27031003f18865b219a1548893e2'
    input_digest_before: 1ef23ac12c9c1646d3b705dca2bd7b5dc91e27031003f18865b219a1548893e2
    input_digest_after: 1ef23ac12c9c1646d3b705dca2bd7b5dc91e27031003f18865b219a1548893e2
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
    evidence: docs/validation/resolve-internal-domain/package.log.txt
    explanation: The shared schema 2 base validated for all five composed profiles, including both hybrid modules.
  - obligation:
      local:
        requirement: REQ-001
        scenario: 2
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/resolve-internal-domain/bootstrap.md
    explanation: Both supervised runs reused their briefs, obtained a missing owner and preserved business context in
      the overview without a classification prompt or field.
  - obligation:
      local:
        requirement: REQ-001
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/resolve-internal-domain/package.log.txt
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
    evidence: docs/validation/resolve-internal-domain/review.md
    explanation: The active index and catalog have no business layer. The revised selection omitted all retired paths.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 2
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/resolve-internal-domain/package.log.txt
    explanation: Only the placeholder lock was replaced in the shipped base. Verification returned the expected sorted
      paths with exit 0.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/resolve-internal-domain/package.log.txt
    explanation: Every profile and criticality retained the core artifact and security rules. Empty technologies and
      both Python and FastAPI orders produced distinct paths.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 4
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/resolve-internal-domain/package.log.txt
    explanation: Invalid profile, criticality and technology returned exit 2 and identified the affected context.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 5
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/resolve-internal-domain/package.log.txt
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
    evidence: docs/validation/resolve-internal-domain/migration.json
    explanation: Independent field and path mutations failed with actionable messages and left both input copies unchanged.
  - obligation:
      local:
        requirement: REQ-003
        scenario: 2
    result: pass
    checks:
    - CHECK-003
    evidence: docs/validation/resolve-internal-domain/migration.json
    explanation: The migrated finance fixture verified without any domain entry and kept unrelated project settings.
  - obligation:
      local:
        requirement: REQ-003
        scenario: 3
    result: pass
    checks:
    - CHECK-003
    evidence: docs/validation/resolve-internal-domain/migration.json
    explanation: The control stayed verified. Restoring the saved inputs and previous checkout reproduced the original
      successful result and file bytes.
  - obligation:
      local:
        requirement: REQ-004
        scenario: 1
    result: pass
    checks:
    - CHECK-004
    evidence: docs/validation/resolve-internal-domain/review.md
    explanation: All twelve former controls have a review step in each maintenance guide, with applicability decided
      per project.
  - obligation:
      local:
        requirement: REQ-004
        scenario: 2
    result: pass
    checks:
    - CHECK-004
    evidence: docs/validation/resolve-internal-domain/review.md
    explanation: The ADR index and previous decision name ADR-0025. The architecture example validated and the updated
      references and Unreleased entry agree.
  - obligation:
      local:
        requirement: REQ-004
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    - CHECK-004
    evidence: docs/validation/resolve-internal-domain/review.md
    explanation: Locale coverage passed and the three guide pairs agree on required inputs, failure recovery, provider
      adoption and rollback.
  - obligation:
      regression:
        impact: 3
        scenario: 1
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/resolve-internal-domain/bootstrap.md
    explanation: Both agents used product context from their briefs before following up on the missing owner.
  - obligation:
      regression:
        impact: 4
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/resolve-internal-domain/package.log.txt
    explanation: Every profile and criticality pair included the shared agent artifact Standard.
  - obligation:
      regression:
        impact: 5
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    - CHECK-003
    evidence: docs/validation/resolve-internal-domain/migration.json
    explanation: The Python wrapper exposed both success and failure. The migration run independently verified both pinned
      checkouts.
  findings: []
closure: prepared
---

# Remove business domains from the Harness

[Issue #77](https://github.com/versat-labs/versat-ai-harness/issues/77) · [Requirements R2](requirements.md) · [Design R1](design.md) · [ADR-0025](../../../docs/decisions/0025-remove-business-domains.md)

- [x] TASK-001 — Update the project schema, shared base and guided bootstrap inputs.

  Set the project schema and base manifest to version 2. Remove the domain property and its requirement. Review the bootstrap Skill and its examples against the selected schema. Keep product discovery, the unresolved lock placeholder and the existing composition rules. Align the English, Portuguese and Spanish bootstrap instructions.

  **Done when** all five profiles inherit the revised identity, including hybrid composition. The original visibility options work, missing required fields and extra properties fail, and new project instructions ask for no classification. Verify with CHECK-001, CHECK-002 and CHECK-004.

- [x] TASK-002 — Retire the domain catalog and verify the four remaining Standards layers.

  Advance the canonical index to version 2 and retire its domain mapping and active domain documents. Update `scripts/testing/provider.py` to resolve the distinct union of core, profile, technologies and criticality. Keep the version 1 lock format, provenance checks, exact path and digest comparison and CLI contract. Diagnose obsolete fields, incompatible versions and stale domain paths without rewriting inputs.

  **Done when** the revised base with an exact lock reports the expected sorted selection. Invalid contexts and stale inputs yield actionable failures before suites start. CHECK-001 and CHECK-003 cover current and legacy inputs.

- [x] TASK-003 — Update fixtures and cover composition, provider success and failure paths.

  Extend the consumer, CI and security tests named in CHECK-001. Update both Skill fixture families under `tests/skills/`. Use the shipped base manifest byte-for-byte and derive expected paths independently from the index. Retain all profile and criticality combinations, visibility controls, core artifact and security policies, and passing and failing Python suite examples.

  **Done when** the maintained tests exercise the full CHECK-001 matrix, including overlapping technology paths, malformed locks, dirty providers and obsolete inputs. Assert the specific exit and reason for each failure and prove that an invalid provider prevents execution of a sentinel command.

- [x] TASK-004 — Document the compatibility boundary and account for the retired policies.

  Link ADR-0025 in the ADR index, mark ADR-0003 superseded and remove the pending implementation qualifier when the new contract is in place. Align the architecture overview, Standards and validator references, composition and validation guides, examples and Unreleased breaking-change entry. Update maintenance guidance in all three languages with the review, adoption and recovery sequence.

  **Done when** CHECK-004 traces all twelve prior rules to migration guidance using the 0.6.0 source. Readers can locate applicable obligations in their own specifications or policies, preserve existing pins, recognize obsolete inputs and reverse an upgrade. Historical evidence stays intact.

- [x] TASK-005 — Rehearse migration and rollback with a pinned legacy consumer.

  Add the local `tests/execution/check_domain_migration.py` exercise outside ordinary discovery. Follow CHECK-003 using the exact 0.6.0 commit and a clean candidate snapshot. Retain an untouched control and the original bytes. Test the legacy field and stale lock separately, then migrate a finance project and restore its previous provider, manifest and lock together.

  **Done when** both incompatible combinations fail as specified, the migrated selection verifies, unrelated settings and the control remain unchanged, and rollback restores the original bytes and successful selection. Record both provider identities. Missing history leaves this check unverified.

- [x] TASK-006 — Observe guided bootstrap and verify the complete candidate against the approved plan.

  Add the two versioned synthetic briefs under `tests/skills/` before capturing final inputs. Exercise the shared library and ERP sequentially under CHECK-002, with one supervised attempt per case and a 600-second limit per attempt including review. Inspect actual questions, reuse of supplied context, generated files and independently verified locks. Record missing suites and unavailable observations. Keep all attempts.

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

The developer approved Tasks R1 and explicitly requested implementation against Proposal and Requirements R2 and Design R1.

## Progress

The implementation and the four approved local checks are complete. The change stays on the issue branch. No real consumer, release, workflow configuration or remote setting was changed.

## Validation evidence

- [Package results](../../../docs/validation/resolve-internal-domain/package.log.txt) — 319 tests passed across four suites. The historical inventory warnings concern older dossiers. Both new Python helpers also passed explicit Ruff lint and format checks.
- [Guided bootstrap](../../../docs/validation/resolve-internal-domain/bootstrap.md) — one supervised library attempt and one ERP attempt. Consumer application suites remain unavailable in the empty projects.
- [Migration rehearsal](../../../docs/validation/resolve-internal-domain/migration.json) — the prior pin, negative cases, corrected lock, unchanged control and byte-identical rollback were exercised locally.
- [Policy and guide review](../../../docs/validation/resolve-internal-domain/review.md) — all twelve former controls and three languages were reviewed.

## Delivery

The approved implementation passed local delivery verification before this dossier moved to specs/archive/resolve-internal-domain/. The archive describes the reviewed branch based on 0e8c64f. Integration with the newer main revision, remote checks, independent review and merge remain pending.
