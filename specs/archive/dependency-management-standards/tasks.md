---
sdd_version: 3
change: dependency-management-standards
tasks:
  - id: TASK-001
    description: Integrate the current base and resolve the shared dependency Standard.
    requirements: [REQ-001, REQ-002, REQ-004, REQ-005]
    status: completed
  - id: TASK-002
    description: Discover package sets and bind them to the trusted target and candidate.
    requirements: [REQ-001, REQ-004]
    status: completed
  - id: TASK-003
    description: Migrate and verify the Harness and consumer Python dependency graphs.
    requirements: [REQ-001, REQ-002]
    status: completed
  - id: TASK-004
    description: Collect one advisory observation and evaluate introduced and inherited risk.
    requirements: [REQ-001, REQ-004]
    status: completed
  - id: TASK-005
    description: Integrate dependency checks into the Harness and full consumer validation paths.
    requirements: [REQ-001, REQ-002, REQ-004]
    status: completed
  - id: TASK-006
    description: Bind private change and release reports to current dependency evidence.
    requirements: [REQ-001, REQ-002, REQ-004]
    status: completed
  - id: TASK-007
    description: Deliver an optional recurring update example and a reversible adoption rehearsal.
    requirements: [REQ-001, REQ-002, REQ-004, REQ-005]
    status: completed
  - id: TASK-008
    description: Verify the complete candidate and assess acceptance and regression evidence.
    requirements: [REQ-001, REQ-002, REQ-004, REQ-005]
    status: completed
review:
  revision: 2
  state: approved
  blockers: []
  upstream:
    proposal: 722af72a5e8aed296aa81263a514f10babf0a93e1ffa416d7ed0f364d8c1e242
    design: 9a80fc6f9b4f559b1c17464f0aa033381b81fba5a96a3c9fae17f17c0dfb74e7
  approval:
    source: "Developer reply following Tasks R2 in the issue #31 Codex side conversation"
    quote: "Aprovo as Tasks R2 da Issue #31. Avance para a implementação."
    revision: 2
    digest: 4826f5ec214865405644e7821ad72916640f84a8619ecb7de0091ff4250e4bfb
validation:
  plan_digest: 4826f5ec214865405644e7821ad72916640f84a8619ecb7de0091ff4250e4bfb
  results:
  - check: CHECK-001
    result: pass
    evidence: docs/validation/dependency-management-standards/development.json
    revision: ff9a98f23e64bbb612d6837b0273700cccf2336f plus local changes identified by the input digests
    input_digest_before: 4b885ac4fb3c7f817a2e70d5563ae38139f830b4daadf436ab16209e597b7b98
    input_digest_after: 4b885ac4fb3c7f817a2e70d5563ae38139f830b4daadf436ab16209e597b7b98
    context:
      execution: local
      environment: macOS 26.5.2 arm64, CPython 3.11.4, pip 23.1.2, uv 0.13.10
      observed: true
  - check: CHECK-002
    result: pass
    evidence: docs/validation/dependency-management-standards/development.json
    revision: ff9a98f23e64bbb612d6837b0273700cccf2336f plus local changes identified by the input digests
    input_digest_before: a162e2571b1facc26f9440fa12682a488831cd21b83bb2c2292806cef0135d80
    input_digest_after: a162e2571b1facc26f9440fa12682a488831cd21b83bb2c2292806cef0135d80
    context:
      execution: local
      environment: macOS 26.5.2 arm64 with CPython 3.11.4 and Debian 12 arm64 with CPython 3.11.18 on local Docker Desktop, both using uv 0.13.10
      observed: true
  - check: CHECK-003
    result: pass
    evidence: docs/validation/dependency-management-standards/development.json
    revision: ff9a98f23e64bbb612d6837b0273700cccf2336f plus local changes identified by the input digests
    input_digest_before: e1c205e4803c290e315b8c7acb832790566362c4143e0797d15ed1d1355f1bad
    input_digest_after: e1c205e4803c290e315b8c7acb832790566362c4143e0797d15ed1d1355f1bad
    context:
      execution: local
      environment: macOS 26.5.2 arm64, CPython 3.11.4, pip 23.1.2, uv 0.13.10
      observed: true
  - check: CHECK-004
    result: pass
    evidence: docs/validation/dependency-management-standards/development.json
    revision: ff9a98f23e64bbb612d6837b0273700cccf2336f plus local changes identified by the input digests
    input_digest_before: 67e52dd670142898ffb45cc28048feea4b408f19de6df645d43f98c6c329c1b1
    input_digest_after: 67e52dd670142898ffb45cc28048feea4b408f19de6df645d43f98c6c329c1b1
    context:
      execution: local
      environment: macOS 26.5.2 arm64, CPython 3.11.4, pip 23.1.2, uv 0.13.10
      observed: true
  assessments:
  - obligation:
      local:
        requirement: REQ-001
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: Provider matrix tests count the shared Standard once. Empty repository discovery returns no dependency result. Existing provider cases
      reject broken locks.
  - obligation:
      local:
        requirement: REQ-001
        scenario: 2
    result: pass
    checks:
    - CHECK-001
    - CHECK-002
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: Temporary Git cases cover two roots, missing pairs, new and deleted inputs, symlinks, uncovered formats and a pinned native adapter.
  - obligation:
      local:
        requirement: REQ-001
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    - CHECK-002
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: Workflow tests select one full event check. The local wrapper and private report replays use the reviewed target. No hosted private
      validation was added.
  - obligation:
      local:
        requirement: REQ-001
        scenario: 4
    result: pass
    checks:
    - CHECK-001
    - CHECK-004
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: Inspection and targeted tests preserve offline and partial behavior. The ordinary command runs the required suites without a monitoring
      field.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 1
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: Two clean installations per project matched on each OS, with four installations on macOS and four on Linux.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 2
    result: pass
    checks:
    - CHECK-001
    - CHECK-002
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: The real consumer probes detected drift, missing transitive metadata, an invalid hash and a prohibited source. The restored lock passed.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    - CHECK-004
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: The graph test retains a library range and checks markers, extras and cycles. Consumer regression tests keep failing required checks
      effective.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 4
    result: pass
    checks:
    - CHECK-002
    - CHECK-004
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: All three guide paths reproduced drift and repair. The consumer reverted to its original tracked bytes and earlier provider.
  - obligation:
      local:
        requirement: REQ-004
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    - CHECK-003
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: Public observations include source, time and exact coverage counts. Low and moderate cases remain visible in restricted details.
  - obligation:
      local:
        requirement: REQ-004
        scenario: 2
    result: pass
    checks:
    - CHECK-001
    - CHECK-003
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: The public critical control blocked introduction. The synthetic transitive finding retains a path and remediation fallback without a
      patched version.
  - obligation:
      local:
        requirement: REQ-004
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    - CHECK-003
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: An unchanged affected version stayed visible. A stricter decision still blocked it.
  - obligation:
      local:
        requirement: REQ-004
        scenario: 4
    result: pass
    checks:
    - CHECK-001
    - CHECK-004
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: Authority tests exercise revoked evidence, unknown issuers, missing mitigation, changed scope and expiry. Both report variants enforce
      freshness.
  - obligation:
      local:
        requirement: REQ-004
        scenario: 5
    result: pass
    checks:
    - CHECK-001
    - CHECK-003
    - CHECK-004
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: Incomplete observations, unknown severity and old results cannot pass. The private replay checked omission and input mismatches.
  - obligation:
      local:
        requirement: REQ-005
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    - CHECK-002
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: Two proposals matched, two compatible pins were grouped and a major upgrade stayed separate. The rehearsal also checked pre-1.0 grouping,
      security priority and a conflict.
  - obligation:
      local:
        requirement: REQ-005
        scenario: 2
    result: pass
    checks:
    - CHECK-002
    - CHECK-004
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: Maintenance guidance separates activation from observed operation. The example remained inactive.
  - obligation:
      local:
        requirement: REQ-005
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    - CHECK-002
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: Validation ran without a scheduler. Proposal generation did not change the source or its provider reference.
  - obligation:
      regression:
        impact: 1
        scenario: 2
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: The clean provider fixture verified the expanded Standards lock.
  - obligation:
      regression:
        impact: 1
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: Profile selection retained overlapping technologies and the migration Standard.
  - obligation:
      regression:
        impact: 1
        scenario: 5
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: Provider contract cases exercise invalid references and dirty providers before execution.
  - obligation:
      regression:
        impact: 2
        scenario: 0
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: The hash-checked installations reproduced each reachable graph on macOS and Linux using the same reviewed inputs.
  - obligation:
      regression:
        impact: 3
        scenario: 0
    result: pass
    checks:
    - CHECK-001
    - CHECK-004
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: Library range support and separate compatibility tests remain in force. ADR-0027 remains indexed.
  - obligation:
      regression:
        impact: 4
        scenario: 0
    result: pass
    checks:
    - CHECK-001
    - CHECK-003
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: Public name authorization precedes lookups. The workflow uses read access. Shared summaries omit dependency paths.
  - obligation:
      regression:
        impact: 5
        scenario: 1
    result: pass
    checks:
    - CHECK-004
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: The component inventory binds versions, wheel hashes and notice digests. Grants and reviewer authority remain unverified.
  - obligation:
      regression:
        impact: 5
        scenario: 2
    result: pass
    checks:
    - CHECK-004
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: The distribution review above defers all four unresolved cases.
  - obligation:
      regression:
        impact: 6
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: Existing consumer and CI cases preserve seeded failures independently of package resolution.
  - obligation:
      regression:
        impact: 6
        scenario: 2
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: Targeted suite results cannot replace full checks.
  - obligation:
      regression:
        impact: 6
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: Runner cases preserve attempt history, timeouts, interruptions and empty-suite failures.
  - obligation:
      regression:
        impact: 6
        scenario: 4
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: Inspection with an unusable policy still succeeds without creating an attempt. SDD inspection reads input digests only.
  - obligation:
      regression:
        impact: 7
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    - CHECK-002
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: Visibility composition selects local Python assets only for a private consumer.
  - obligation:
      regression:
        impact: 7
        scenario: 2
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: Event selection tests check the public PR, default-branch and feedback paths separately.
  - obligation:
      regression:
        impact: 7
        scenario: 3
    result: pass
    checks:
    - CHECK-002
    - CHECK-004
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: The legacy workflow remains flagged for review. The original custom test and the prior checkout survive adoption and rollback.
  - obligation:
      regression:
        impact: 8
        scenario: 1
    result: pass
    checks:
    - CHECK-004
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: The three guides link to common prerequisites, commands, recovery and private execution instructions.
  - obligation:
      regression:
        impact: 8
        scenario: 2
    result: pass
    checks:
    - CHECK-002
    - CHECK-004
    evidence: docs/validation/dependency-management-standards/review.md
    explanation: Recorded per-language exit codes match the documented results. Both platform rehearsals confirmed adoption and rollback.
  findings: []
closure: prepared
---

# Tasks

[Issue #31](https://github.com/versat-labs/versat-ai-harness/issues/31) follows [Requirements R2](requirements.md), [Design R1](design.md) and [ADR-0028](../../../docs/decisions/0028-dependency-validation.md). Each task includes the maintained tests and guidance for the behavior it changes. The check references below reuse the [approved validation plan](design.md#validation-plan).

- [x] TASK-001 — Integrate the current base and resolve the shared dependency Standard.

  Fetch and integrate current main before implementation. Preserve PR #83, its migration Standard and ADR-0027. Recheck the approved impact references. Add `standards/core/dependencies.md` to `core.always`, link technology refinements and update the architecture overview, ADR index and Unreleased entry. Keep policy in Standards.

  **Done when** CHECK-001 provider cases resolve each applicable path once across the profile matrix, reject invalid locks before execution and preserve existing controls. CHECK-004 confirms the conditional scope, monitoring choice and unchanged approval process.

- [x] TASK-002 — Discover package sets and bind them to the trusted target and candidate.

  Implement read-only discovery in `scripts/dependencies/check.py` and pure scope checks in `validators/dependencies/`. Reuse validated event references, distinguish the private target tip from the quality merge base and compare the selected inputs before and after evaluation. Add temporary Git cases to `tests/execution/test_dependencies.py`.

  **Done when** CHECK-001 covers multiple roots, additions, deletions, staging guidance, reviewed exclusions and native equivalents. No-package projects need no setup. Unsafe paths, missing history, unsupported inputs, changed files and self-comparisons cannot yield a false delivery pass.

- [x] TASK-003 — Migrate and verify the Harness and consumer Python dependency graphs.

  Capture the unchanged target's trusted resolution before replacing the three direct pins. Record the base commit, manifest digest, target, tool versions, sources and observed edges. Move direct inputs to `requirements-validation.in` and generate the hashed `requirements-validation.txt` with pinned uv. Apply the same pattern to the reference consumer. Implement bounded pip verification and graph checks. Document regeneration and recovery in `docs/guides/project-validation.md`.

  **Done when** CHECK-001 rejects drift, surplus or missing packages, conflicting constraints, bad hashes and unauthorized sources without changing inputs. During [compatibility qualification](#compatibility-qualification), CHECK-002 compares two clean CPython 3.11 installations per target for both projects, including markers, extras and transitive paths. Routine validation needs no duplicate install. Library ranges and compatibility tests remain intact.

- [x] TASK-004 — Collect one advisory observation and evaluate introduced and inherited risk.

  Collect reviewed advisories for authorized coordinates in both graphs. Isolate the trusted cache and restricted diagnostics from shared output. Implement deterministic comparison, severity handling, stricter controls and exception expiry in `validators/dependencies/`. Add offline tests in `tests/validators/test_dependencies.py` and adapter tests with a fixed clock and synthetic responses. Document remediation and safe retry.

  **Done when** CHECK-001 distinguishes inherited, introduced, resolved and unverified cases for direct and transitive packages. It covers pagination, the five-minute collection bound, 24-hour freshness boundary, revoked or invalid authority, absent fixes and unavailable data. No unauthorized name leaves the project. CHECK-003 can trace a live decision without exposing restricted inputs.

- [x] TASK-005 — Integrate dependency checks into the Harness and full consumer validation paths.

  Wire the check into `scripts/validate/run.sh`, the existing GitHub workflow and the composed Python wrapper. Update provider snapshots, suite input scopes, validation asset instructions and the validation guide in English, Portuguese and Spanish. Extend `test_consumer.py`, `test_ci.py` and `test_runner.py` under `tests/execution/`.

  **Done when** CHECK-001 exercises outcomes 0, 1 and 2, preserves independent suite failures and attempts, and verifies one full assessment per applicable public event. Inspection stays offline, targeted runs remain partial, internal execution stays unchanged and the archive guard remains effective. CHECK-004 confirms the existing command explains how to repair a conflict and the guides distinguish routine validation from cross-platform qualification.

- [x] TASK-006 — Bind private change and release reports to current dependency evidence.

  Update `scripts/testing/pre_pr.py`, `validators/testing/candidate.py` and both candidate report schemas. Extend `test_private_candidate.py`. Document private adoption, legacy workflow conflicts, reference environment recovery and independent checks alongside the existing pre-PR instructions.

  **Done when** CHECK-001 accepts both valid report variants and rejects missing required fields, changed refs, stale observations, expired exceptions and mismatched inputs. Projects without managed packages retain their report shape. CHECK-002 exercises local-only composition, no hosted fallback, retained custom checks and pending readiness on unresolved service requirements.

- [x] TASK-007 — Deliver an optional recurring update example and a reversible adoption rehearsal.

  Add `propose.py` and an inactive weekly schedule example under `project-templates/artifacts/validation/dependencies/`. Generate reviewable patches in disposable copies and reuse normal checks. Complete `tests/execution/check_dependency_adoption.py` with public and private examples. Update the maintenance guides in English, Portuguese and Spanish with enablement, diagnosis, disablement and exact rollback steps.

  **Done when** CHECK-002 reproduces the same proposal twice for fixed inputs, groups compatible changes, isolates major and uncertain pre-1.0 changes, highlights security fixes and explains unsatisfiable constraints. It restores the prior consumer byte for byte without writing remotely. CHECK-004 distinguishes configuration from observed operation. Disabling the example leaves required validation intact.

- [x] TASK-008 — Verify the complete candidate and assess acceptance and regression evidence.

  Run all four methods from Design against the final reviewed inputs. This issue delivers the initial qualification, so run CHECK-002 on both macOS and Linux. Record the OS, architecture, Python version and, for Docker, image digest in the existing sanitized evidence under `docs/validation/dependency-management-standards/`. Keep raw attempts outside the checkout. Compare actual guide outcomes in all three languages. Review component provenance, notices and unresolved publication rights separately from the scan.

  **Done when** each required result is current, attributable and passing, all 16 acceptance scenarios and 17 retained regression obligations have individual supported assessments, and no open finding remains. Record missing evidence as unverified and leave this task incomplete until recovered. Keep subsequent archive preparation and external delivery decisions separate.

## Dependencies

| Task | Requires | Checks |
| --- | --- | --- |
| TASK-001 | Approved plan and explicit implementation request | CHECK-001, CHECK-004 |
| TASK-002 | TASK-001 | CHECK-001 |
| TASK-003 | TASK-002 | CHECK-001, CHECK-002 |
| TASK-004 | TASK-003 | CHECK-001, CHECK-003 |
| TASK-005 | TASK-004 | CHECK-001, CHECK-004 |
| TASK-006 | TASK-004 | CHECK-001, CHECK-002 |
| TASK-007 | TASK-005, TASK-006 | CHECK-002, CHECK-004 |
| TASK-008 | TASK-007 | CHECK-001, CHECK-002, CHECK-003, CHECK-004 |

TASK-005 and TASK-006 share the same decision contract and can proceed independently. Use focused cases as each component becomes available. Build the resolution part of the CHECK-002 rehearsal in TASK-003 and extend it with private replay in TASK-006. TASK-007 assembles the complete rehearsal. Final evidence belongs to TASK-008.

## Compatibility qualification

Require CHECK-002 on both macOS and Linux only for initial qualification and subsequent changes that can affect cross-platform compatibility. Examples include changes to supported Python versions or architectures, platform markers, native wheels, resolution rules or OS-specific execution. A routine update with no such impact runs the existing required checks in the project's usual environment. Do not add a two-platform PR matrix, a second installation or a new approval step to routine work.

- Run macOS checks natively on an available Mac.
- Use native Linux where available or a local Linux Docker container when needed, including on macOS and Windows hosts. A container run counts only as Linux evidence. The team can use a shared Mac for the macOS run.
- Do not provision local or cloud VMs. Use existing local environments and Docker installations. Keep the reviewed project visibility and execution rules in force.

## Execution risks and recovery

- **Historical resolution.** If the previous package graph cannot be verified, recover the trusted inputs or an independent record. Never treat a missing graph as empty. Revisit the affected planning gate if integration changes the approved contract.
- **Reference environments.** For qualification, use a clean exact provider, approved wheels and CPython 3.11 on each target. If a target is unavailable, leave qualification incomplete and resume on an existing machine or local Linux container as applicable.
- **Advisory access.** CHECK-003 needs a current reviewed public advisory and metadata for affected and fixed versions. Use the approved source without installing the affected package. Restore authorized access and rerun if unavailable. Synthetic tests alone cannot satisfy this check.

## Planning review

The developer approved Tasks R2 and requested implementation. R2 replaces the unapproved R1 and clarifies the scope and local execution of cross-platform qualification.

## Progress

All eight tasks are complete locally. The initial compatibility rehearsal passed on the Mac and in a disposable Linux ARM64 container using the existing Docker Desktop environment. No VM was provisioned. Cross-platform qualification remains limited to initial adoption and compatibility-sensitive changes.

## Validation evidence

The [execution record](../../../docs/validation/dependency-management-standards/development.json) includes both target environments, the image digest and identical CHECK-002 input digests. CHECK-001 passed 358 tests. CHECK-002 reproduced two installations of each project on each target, repeated the proposed update and restored the original consumer. CHECK-003 verified the reviewed public advisory source and the critical control. CHECK-004 reviewed the three guide variants, recovery and distribution limits.

The [scenario review](../../../docs/validation/dependency-management-standards/review.md) supports 16 acceptance and 17 regression assessments. Refresh evidence on relevant changes or expiry. The optional scheduler remains disabled.

## Delivery

The dossier is prepared for review in the implementation branch. Remote CI, PR review, merge, release and scheduler activation are separate from these local completion conditions.
