---
sdd_version: 3
change: ignore-sdd-container-gitkeep
tasks:
- id: TASK-001
  description: Exclude exact SDD container marker paths in the shared baseline selector.
  requirements:
  - REQ-001
  status: completed
- id: TASK-002
  description: Add maintained selector and archive-guard regressions for the approved
    scenarios.
  requirements:
  - REQ-001
  - REQ-002
  status: completed
- id: TASK-003
  description: Document marker selection behavior and its user-facing fix.
  requirements:
  - REQ-001
  - REQ-002
  status: completed
- id: TASK-004
  description: Execute both approved checks and record current acceptance and retained
    regression evidence.
  requirements:
  - REQ-001
  - REQ-002
  status: completed
review:
  revision: 1
  state: approved
  blockers: []
  upstream:
    proposal: 39f7b0addc10d55e2e48f08e7749da31dda3717d6e98d2b84e6ce52e54052bf2
    design: 7f9a68c90bed9877c4c0ae6c276cf010979c762de51b1dd87bcc3aeb5fc4046f
  approval:
    source: Developer reply in the Codex chat for GitHub issue 46 after Gate 3 R1
      presentation.
    quote: Aprovo as Tasks da revisão 1 e autorizo implementar e validar a correção.
    revision: 1
    digest: 03330cb45e11e0844f9851f774fa7f2cec093b90f44cac44c345a9943111c348
validation:
  plan_digest: 03330cb45e11e0844f9851f774fa7f2cec093b90f44cac44c345a9943111c348
  results:
  - check: CHECK-001
    result: pass
    evidence: docs/validation/ignore-sdd-container-gitkeep/CHECK-001.txt
    revision: Working tree on codex/46-ignore-sdd-container-gitkeep based on c17ae389cb87324af0d8033bd3ac2e3d21376c4c;
      run started 2026-11-30T17:52:07.414849+00:00
    input_digest_before: 5da381424ffe67f311ab0407dd90a6e415624a84115cd4c6f83f3439def24b98
    input_digest_after: 5da381424ffe67f311ab0407dd90a6e415624a84115cd4c6f83f3439def24b98
    context:
      execution: local
      environment: Python 3.11.4, macOS-26.5.2-arm64-arm-64bit, Git git version 2.50.1
        (Apple Git-155); PyYAML==6.0.2, jsonschema==4.23.0, ruff==0.14.14
      observed: true
  - check: CHECK-002
    result: pass
    evidence: docs/validation/ignore-sdd-container-gitkeep/CHECK-002.txt
    revision: Working tree on codex/46-ignore-sdd-container-gitkeep based on c17ae389cb87324af0d8033bd3ac2e3d21376c4c;
      run started 2026-11-30T17:52:29.109445+00:00
    input_digest_before: 7a0cb4056f3b88774bf043da2220f7f7e8084b5ddb0108808fa7769ca851e4b5
    input_digest_after: 7a0cb4056f3b88774bf043da2220f7f7e8084b5ddb0108808fa7769ca851e4b5
    context:
      execution: local
      environment: Python 3.11.4, macOS-26.5.2-arm64-arm-64bit, Git git version 2.50.1
        (Apple Git-155); PyYAML==6.0.2, jsonschema==4.23.0, ruff==0.14.14
      observed: true
  assessments:
  - obligation:
      local:
        requirement: REQ-001
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/ignore-sdd-container-gitkeep/CHECK-001.txt
    explanation: Tracked additions, modifications and deletions of markers in both
      containers return only example.
  - obligation:
      local:
        requirement: REQ-001
        scenario: 2
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/ignore-sdd-container-gitkeep/CHECK-001.txt
    explanation: Untracked markers and actual dossier files return exactly the two
      real IDs.
  - obligation:
      local:
        requirement: REQ-001
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/ignore-sdd-container-gitkeep/CHECK-001.txt
    explanation: Nested markers alone select both real dossiers before and after staging.
  - obligation:
      local:
        requirement: REQ-001
        scenario: 4
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/ignore-sdd-container-gitkeep/CHECK-001.txt
    explanation: Deletion and rename assertions retain removed, old and new IDs in
      both containers.
  - obligation:
      local:
        requirement: REQ-001
        scenario: 5
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/ignore-sdd-container-gitkeep/CHECK-001.txt
    explanation: Archive-only selection returns only example-archive with changed
      paths and markers in both containers.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/ignore-sdd-container-gitkeep/CHECK-001.txt
    explanation: Prepared-archive CLI delivery exits zero with explicit selection
      both with and without the baseline.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 2
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/ignore-sdd-container-gitkeep/CHECK-001.txt
    explanation: The guard fails with ARCHIVE_REQUIRED and its selected ID is the
      real changed active dossier.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/ignore-sdd-container-gitkeep/CHECK-001.txt
    explanation: Marker-only selection is empty and the guard reports ARCHIVE_SELECTION
      without ARCHIVE_REQUIRED.
  - obligation:
      regression:
        impact: 1
        scenario: 4
    result: pass
    checks:
    - CHECK-001
    - CHECK-002
    evidence: docs/validation/ignore-sdd-container-gitkeep/CHECK-002.txt
    explanation: Full maintained suites passed, including draft inventory, archive
      guard dispatch for ready/main events, real affected dossier selection, baseline
      failures and live evidence checks.
  findings: []
closure: prepared
---

# Tasks

- [x] TASK-001 — Correct the selector in `validators/sdd/sdd_inputs.py`. Decode each path once, filter the two exact container marker paths and return the sorted unique dossier IDs. Completion requires review of the shared selector and assertions in TASK-002 establishing the expected IDs for changed and untracked paths, nested markers, removals, renames and archive-only scope.
- [x] TASK-002 — Extend `tests/validators/test_sdd_v3.py` using its synthetic Git and archive helpers. Cover tracked marker additions, modifications and deletions in both containers; untracked markers; nested markers as the only dossier change; dossier deletion and rename; archive-only selection with both containers changed; explicit delivery CLI with and without a baseline for a prepared archive; a real changed dossier missing its archive; and marker-only empty selection. Completion requires CHECK-001 to pass with complete selected-ID assertions and the expected CLI exits or guard findings, while retaining the existing assertions.
- [x] TASK-003 — Update the selector docstring, `validators/sdd/README.md` and the Unreleased section of `CHANGELOG.md`. Explain the exact container marker exclusion and nested marker behavior. Completion requires the documented delivery command to match the CLI exercised by TASK-002 and the release note to describe the corrected baseline failure.
- [x] TASK-004 — Run CHECK-001 and CHECK-002 from the approved Design after the code, tests and documentation are ready. Capture actual commands, runtime, exit statuses, test counts and before/after input snapshots under `docs/validation/ignore-sdd-container-gitkeep/`. Assess all eight local acceptance scenarios and the retained regression obligation against current behavior. Completion requires both checks passing with matching input snapshots, current Tasks plan digest, scenario assessments supported by the recorded checks, and no unresolved findings or unverified required outcomes.

## Dependencies

Prepare an implementation branch under the repository's Git convention before executing the work. The current base is `c17ae389cb87324af0d8033bd3ac2e3d21376c4c`; retain it as the approved quality comparison base. The issue has no associated Shortcut Story.

TASK-001 precedes TASK-002 and TASK-003. TASK-002 and TASK-003 may progress independently after the selector correction. TASK-004 follows all three and supplies the observed checks needed to complete them. Record execution progress before marking a task completed. Apply the approved Ruff formatting to whole touched Python files and review the resulting diff.

Use Python 3.11+ with the pinned dependencies in `requirements-validation.txt`. Both required check methods and their input/output scopes are defined in Design. Run with bytecode generation disabled and keep check outputs in the approved excluded output path. Preserve failed attempts and rerun affected checks after relevant edits.

## Planning review

The developer approved Tasks R1 and explicitly authorized implementation and validation in the Codex chat for GitHub issue 46. The structured review records the observed reply and approved digest.

## Progress

All four tasks are completed. Ruff formatted the two touched Python files. An existing unused add_origin return assignment was removed while preserving the call. AST comparison confirmed the remaining existing helper/test methods and input functions retain their behavior.

## Validation evidence

CHECK-001 passed 84 v3 tests. CHECK-002 passed 205 validator tests, 48 execution tests and 15 SIFEN tests, plus the applicable quality and package checks. Both runs have identical before/after input digests. All eight local scenarios and the retained regression obligation passed, with no open findings. Runtime and attempts are retained under docs/validation/ignore-sdd-container-gitkeep/. The pre-fix selector produced ten expected assertion/subtest failures, demonstrating detection of the original bug. These are local observed results.

## Delivery

The unique dossier is under specs/archive/ignore-sdd-container-gitkeep/ with closure prepared. Selected delivery passed before the move. After the move, selected delivery with --require-archive and baseline c17ae389cb87324af0d8033bd3ac2e3d21376c4c passed with both requirements passing, nine assessments, two current results, zero open findings and zero stale results. Logs are stored at docs/validation/ignore-sdd-container-gitkeep/delivery-before-archive.txt and delivery-after-archive.txt.

Local documentary preparation is complete. PR publication, remote CI, review and merge remain pending.
