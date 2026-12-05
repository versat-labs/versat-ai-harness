---
sdd_version: 3
change: ignore-python-generated-files
requirements: [REQ-001, REQ-002]
adrs: []
validation:
  - id: CHECK-001
    description: Verify generated paths and preserved ignore behavior using Git and the base revision.
    requirements: [REQ-001, REQ-002]
    required: true
    method:
      kind: manual
      reason: A small set of direct Git observations and a baseline comparison covers these patterns without a dedicated permanent test.
      procedure: Run the Git checks and baseline comparison described in the validation plan; record each command and observed exit status or comparison. Expect the generated paths and existing exclusions to be ignored, the ordinary path and .env.example not ignored, and every baseline rule retained. Review README and Unreleased against the actual change.
    inputs:
      include: [.gitignore, README.md, CHANGELOG.md]
      exclude: []
    outputs: [docs/validation/ignore-python-generated-files]
    execution: local
  - id: CHECK-002
    description: Run the complete maintained repository validation suite.
    requirements: [REQ-002]
    required: true
    method:
      kind: automated
      procedure: Run PYTHONDONTWRITEBYTECODE=1 PYTHON="$PWD/.venv/bin/python" ./scripts/validate/run.sh --quality-base 3dbab1280d2b4ce7647826a5359dbc687a00f94f; expect exit zero and all applicable suites to pass. Record suite counts and the output.
    inputs:
      include: [.]
      exclude: [.venv, validators/sdd/__pycache__, docs/validation/ignore-python-generated-files]
    outputs: [docs/validation/ignore-python-generated-files]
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
  - scenario: {requirement: REQ-002, scenario: 1}
    applicability: required
    checks: [CHECK-001]
  - scenario: {requirement: REQ-002, scenario: 2}
    applicability: required
    checks: [CHECK-001]
  - scenario: {requirement: REQ-002, scenario: 3}
    applicability: required
    checks: [CHECK-002]
regression:
  - obligation: {impact: 1, scenario: 0}
    checks: [CHECK-001]
    rationale: Compare the current root ignore file against the captured base rules and verify the existing exception and representative exclusions with Git.
review:
  revision: 2
  state: approved
  blockers: []
  upstream:
    proposal: 9da9cb456c7610cd3fc88a6a77e1b515fe357db1166c845635418cecf06b9206
  approval:
    source: Developer reply in the Codex chat for PR 71 after Gate 2 R2 presentation.
    quote: "Aprovo o Design da revisão 2. Pode atualizar as Tasks."
    revision: 2
    digest: 54b4398e281f935b8389b4ae259d38db4e174b521360caa08ea0faa029066534
---

# Design

## Approach and boundaries

Add `.venv/` and `__pycache__/` as directory patterns to the root `.gitignore`, retaining all existing lines. Git applies these patterns at any depth. They exclude untracked directory contents from normal status discovery; tracked files remain tracked. Do not alter consumer templates or SDD enforcement. The implementation and changelog entry already exist in PR #71 and must be assessed against the approved plan rather than represented as newly executed work.

The README already describes how to create and activate `.venv`; its instructions remain unchanged. The Unreleased changelog entry communicates the effect. No new architecture boundary, service, credentials, data migration, localization or ADR is involved. The applicable core Standards are resolved through `standards/index.yaml` for Harness 0.5.0.

## Alternatives, risk and operation

Deleting the generated files would remove the current local environment and caches and would not prevent recurrence. A personal Git exclude would avoid a repository change but would not help other maintainers following the README. Shared ignore rules address the documented setup. The names can hide other untracked directories matching the same patterns; reviewers should check unexpected uses before adding files. Reverting the two lines restores the earlier visibility without deleting files.

## Validation plan

CHECK-001 uses `git check-ignore --no-index -v` for `.venv/pyvenv.cfg`, `validators/sdd/__pycache__/example.pyc`, `.env`, `.DS_Store` and `example.log`, expecting each to match; use `git check-ignore --no-index -q` for `ordinary-file.txt` and `.env.example`, expecting exit 1. Compare `git show 3dbab1280d2b4ce7647826a5359dbc687a00f94f:.gitignore` with the current file to confirm every original rule is retained and only the two intended lines are added. Review the README local validation section and the Unreleased entry for consistency. This direct manual check is proportional to two ignore patterns and exercises Git's actual behavior without modifying or deleting local files.

CHECK-002 runs the maintained package validation using the existing Python environment, including the quality comparison and applicable test suites. This supplies the evidence for the revised acceptance scenario about the maintained suite. Record actual input snapshots and results after Tasks approval. The generated environment and bytecode cache are excluded from the declared input scope; the evidence directory is an output. Bytecode writing is disabled during the suite to avoid changing inputs. The resulting evidence must not be presented as remote CI or approval.

After all required local evidence and scenario assessments are recorded, run delivery validation, prepare the dossier under `specs/archive/`, and run the selected delivery guard with `--require-archive` before marking the PR ready. The guard is a subsequent process checkpoint, not an acceptance assessment that requires its own success in advance. The non-draft PR CI then runs the baseline guard independently. Final remote checks and human PR approval remain separate prerequisites for merge.

## Planning review

Design R1 was approved in the Codex chat with the reply "Aprovo o Design da revisão 1. Pode seguir para as Tasks." Its approved digest was `a0dd2aa869d1e42515688158b9abf1c21c152c3104375e09b7579892935f32f6`. R2 reflects the revised acceptance scenario and separates the later delivery guard from the local evidence assessment.
