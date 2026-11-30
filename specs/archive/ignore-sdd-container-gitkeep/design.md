---
sdd_version: 3
change: ignore-sdd-container-gitkeep
requirements: [REQ-001, REQ-002]
adrs:
  - docs/decisions/0013-consolidated-sdd-workflow.md
  - docs/decisions/0014-sdd-acceptance-and-regression.md
validation:
  - id: CHECK-001
    description: Exercise marker selection and delivery guard behavior in synthetic Git repositories.
    requirements: [REQ-001, REQ-002]
    required: true
    method:
      kind: automated
      procedure: Run PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests/validators -p test_sdd_v3.py using the validation environment. Expect the new marker cases and retained v3 cases to pass, including exact selected IDs, prepared archive success, real missing archive failure and empty selection failure.
    inputs:
      include: [validators/sdd, tests/validators, sdd/schemas, requirements-validation.txt]
      exclude: []
    outputs: [docs/validation/ignore-sdd-container-gitkeep]
    execution: local
  - id: CHECK-002
    description: Verify package quality and retained local and CI dispatch contracts with the full maintained suites.
    requirements: [REQ-001, REQ-002]
    required: true
    method:
      kind: automated
      procedure: Run PYTHONDONTWRITEBYTECODE=1 ./scripts/validate/run.sh --quality-base c17ae389cb87324af0d8033bd3ac2e3d21376c4c with pinned requirements-validation.txt dependencies active. Expect exit zero, applicable lint/format/changelog checks and all validator, execution and SIFEN suites to pass. Retained tests must verify draft inventory and ready/main archive-guard dispatch. Record actual counts and outcomes.
    inputs:
      include: [.]
      exclude: [docs/validation/ignore-sdd-container-gitkeep]
    outputs: [docs/validation/ignore-sdd-container-gitkeep]
    execution: local
coverage:
  - scenario: {requirement: REQ-001, scenario: 1}
    applicability: required
    checks: [CHECK-001]
  - scenario: {requirement: REQ-001, scenario: 2}
    applicability: required
    checks: [CHECK-001]
  - scenario: {requirement: REQ-001, scenario: 3}
    applicability: required
    checks: [CHECK-001]
  - scenario: {requirement: REQ-001, scenario: 4}
    applicability: required
    checks: [CHECK-001]
  - scenario: {requirement: REQ-001, scenario: 5}
    applicability: required
    checks: [CHECK-001]
  - scenario: {requirement: REQ-002, scenario: 1}
    applicability: required
    checks: [CHECK-001]
  - scenario: {requirement: REQ-002, scenario: 2}
    applicability: required
    checks: [CHECK-001]
  - scenario: {requirement: REQ-002, scenario: 3}
    applicability: required
    checks: [CHECK-001]
regression:
  - obligation: {impact: 1, scenario: 4}
    checks: [CHECK-001, CHECK-002]
    rationale: Retain real-dossier selection and archive checks, historical versus live validation, draft inventory and CI dispatch tests from the maintained suites.
review:
  revision: 1
  state: approved
  blockers: []
  upstream:
    proposal: 39f7b0addc10d55e2e48f08e7749da31dda3717d6e98d2b84e6ce52e54052bf2
  approval:
    source: Developer reply in the Codex chat for GitHub issue 46 after Gate 2 R1 presentation.
    quote: Aprovo o Design da revisão 1. Pode seguir para as Tasks.
    revision: 1
    digest: 7f9a68c90bed9877c4c0ae6c276cf010979c762de51b1dd87bcc3aeb5fc4046f
---

# Design

## Selector correction

`validators/sdd/sdd_inputs.py::changed_dossiers()` collects NUL-delimited paths from a baseline diff and untracked files, then extracts their third component. Decode each path once, skip the exact paths `specs/changes/.gitkeep` and `specs/archive/.gitkeep`, and collect the third component of the remaining eligible paths in the existing sorted unique result.

Use a direct local filter in the shared selector. Its `locations` argument continues to determine which containers Git inspects. `changed_archives()` already delegates with archive-only scope, so it receives the correction through the same function. Existing callers and CLI entry points continue to use this API.

## Tests and expected observations

Extend `tests/validators/test_sdd_v3.py` with the existing synthetic repository, `git()`, `baseline()` and prepared-archive helpers. Use subtests for both containers and marker states where they share setup.

- For tracked marker additions, modifications and deletions, stage paths in a real Git fixture and assert the complete selector result contains only the real dossier ID.
- Leave the marker and dossier file untracked in a separate fixture and assert the same result. Exercise nested markers as the sole changed dossier path.
- Delete and rename actual dossier directories and assert the old ID and both rename IDs respectively. Include changes in both containers when testing archive-only selection.
- Prepare a valid v3 archive alongside a marker and invoke the CLI with explicit change, delivery phase and archive requirement, with and without the baseline. Assert both exit zero. Exercise markers from both containers.
- Combine a marker with a real changed active dossier and assert its ID remains selected with `ARCHIVE_REQUIRED`. A marker-only baseline with no explicit ID must produce `ARCHIVE_SELECTION`.

Reuse existing v3 tests for missing baselines, explicit-change/baseline union, deleted dossiers, unchanged planning inventory, stale evidence and completion checks. The full package suite also retains CI event dispatch tests. CHECK-001 covers all eight local scenarios. CHECK-002 covers the retained historical impact with the complete repository suites. Capture actual results and input snapshots during authorized implementation and validation.

## Boundaries and documentation

This is a correction inside the validator boundary described by the architecture overview and ADR-0013/0014. It requires no new ADR. The applicable rules resolve through `standards/index.yaml` in Harness 0.4.0, including core coding, testing, documentation, language and Git rules and the Python technology standard.

Update the living selector docstring and `validators/sdd/README.md` to state that container markers are ignored while nested marker paths still select their dossier. Add an Unreleased fix entry in `CHANGELOG.md`. The integration test exercises the existing documented delivery command with the issue's baseline condition.

Ruff applies to complete changed Python files. Apply required formatting to touched files and retain test assertions through that formatting. This can make the test-file diff larger than the behavioral addition.

## Risks, alternatives and delivery

The primary risk is excluding nested markers. Exact full-path matching and complete result assertions address it. A blanket filename filter would drop legitimate dossier changes. Filtering only in the archive guard would leave archive-only baseline validation affected. Checking whether a selected directory currently exists would lose deleted dossier IDs. The shared selector can handle the correction without filesystem existence checks or additional Git commands.

The change adds no data store, service, credential use or permission. Git baseline validation, NUL path handling and removal/rename discovery remain handled by the existing code. Input snapshot hashing is outside the selector correction.

Delivery follows the current SDD lifecycle with observed validation evidence and archive preparation in the implementation branch. Installed consumers receive the fix through a reviewed exact release update. Reverting the selector correction and associated documentation restores the earlier behavior. No data migration or operational rollout step is needed for this local validator.

## Planning review

The developer approved Design R1 in the Codex chat for GitHub issue 46 and authorized preparation of Tasks. The structured review records the observed reply and approved digest.
