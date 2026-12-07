---
sdd_version: 3
change: release-v0-6-0
tasks:
  - id: TASK-001
    description: Prepare the 0.6.0 package and both exact-reference catalogs.
    requirements: [REQ-001]
    status: completed
  - id: TASK-002
    description: Reconcile release notes and user documentation with the merged changes.
    requirements: [REQ-001]
    status: completed
  - id: TASK-003
    description: Verify publication prerequisites and exercise collision handling.
    requirements: [REQ-002]
    status: completed
  - id: TASK-004
    description: Validate the release candidate and record the pre-merge assessments.
    requirements: [REQ-001, REQ-002]
    status: completed
review:
  revision: 1
  state: approved
  blockers: []
  upstream:
    proposal: db6077973bc1400e999150560f5423e5c7c537e6874383c9d31366d0b092dc6d
    design: 4c85d86a790b7f58d5d987b1a88f9931615c7749c2f0cd500e242f9208f5714b
  approval:
    source: Developer reply in the release chat after presentation of Tasks revision 1.
    quote: "Aprovo a revisão 1 das tarefas da v0.6.0. Pode iniciar a implementação da release conforme o plano."
    revision: 1
    digest: 9f1c1ec0fae515428495b0b82168316d79751c4e49d0368804c928694618a968
validation:
  plan_digest: 9f1c1ec0fae515428495b0b82168316d79751c4e49d0368804c928694618a968
  results:
  - check: CHECK-001
    result: pass
    evidence: docs/validation/release-v0-6-0/suite.md
    revision: 34bc2ff335ce5a720c636e0556211cd4d6b1a40a
    input_digest_before: e9d3eb277695d226e8b46fc4574e78039e2963d077cdd0da908fbfad1bc1b990
    input_digest_after: e9d3eb277695d226e8b46fc4574e78039e2963d077cdd0da908fbfad1bc1b990
    context:
      execution: local
      environment: Darwin arm64, Python 3.11.4, pinned validation dependencies
      observed: true
  - check: CHECK-002
    result: pass
    evidence: docs/validation/release-v0-6-0/documentation.md
    revision: 34bc2ff335ce5a720c636e0556211cd4d6b1a40a
    input_digest_before: 4b1cf82f9e3edaf8c4a6bd08c20fd35df098a10ea81065838def1682969839e0
    input_digest_after: 4b1cf82f9e3edaf8c4a6bd08c20fd35df098a10ea81065838def1682969839e0
    context:
      execution: local
      environment: Darwin arm64, Python 3.11.4, pinned validation dependencies
      observed: true
  - check: CHECK-003
    result: pass
    evidence: docs/validation/release-v0-6-0/preflight.md
    revision: 34bc2ff335ce5a720c636e0556211cd4d6b1a40a
    input_digest_before: 9601d7e6938bc99d95888aa382cb9f95bad9df7555fb72acd5e1884916608ae0
    input_digest_after: 9601d7e6938bc99d95888aa382cb9f95bad9df7555fb72acd5e1884916608ae0
    context:
      execution: local
      environment: Darwin arm64, Python 3.11.4, pinned validation dependencies
      observed: true
  assessments:
  - obligation:
      local:
        requirement: REQ-001
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/release-v0-6-0/suite.md
    explanation: Compared all five version values and both catalog selections to the exact expected release.
  - obligation:
      local:
        requirement: REQ-001
        scenario: 2
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/release-v0-6-0/documentation.md
    explanation: Reconciled six notes with five PRs and checked the version, features and release link in
      EN, PT and ES.
  - obligation:
      local:
        requirement: REQ-001
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/release-v0-6-0/suite.md
    explanation: All four suites passed, including negative catalog-reference tests.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 1
    result: not-applicable
    checks: []
    evidence: docs/validation/release-v0-6-0/preflight.md
    explanation: The approved design defers the real tag, merge SHA and public release comparison until after
      the protected merge.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 2
    result: pass
    checks:
    - CHECK-003
    evidence: docs/validation/release-v0-6-0/preflight.md
    explanation: Recorded upstream tags and releases and verified the collision rehearsal preserved the original
      tag object and target.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 3
    result: pass
    checks:
    - CHECK-003
    evidence: docs/validation/release-v0-6-0/preflight.md
    explanation: The preflight records the remote readback, identifies rehearsal outcomes and lists native
      client updates as unverified.
  - obligation:
      regression:
        impact: 1
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/release-v0-6-0/suite.md
    explanation: The Claude catalog passed owner, identity, source, cardinality and exact tag checks.
  - obligation:
      regression:
        impact: 1
        scenario: 2
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/release-v0-6-0/suite.md
    explanation: The maintained Claude tests rejected wrong names, missing or duplicate entries, wrong repositories
      and non-release refs.
  - obligation:
      regression:
        impact: 1
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/release-v0-6-0/suite.md
    explanation: The Codex baseline comparison preserved the other catalog fields and both clients selected
      v0.6.0.
  findings: []
closure: prepared
---

# Release v0.6.0 tasks

For each planned check, capture the declared input digest before and after execution. Record the tested revision, environment, observations and evidence under `docs/validation/release-v0-6-0/`. Re-run an affected check when its inputs change.

- [x] TASK-001 — Compare upstream main with the approved base `6247a7c0219f342cdb97cb7815798e053c0a2596` and reconcile any additional changes before preparing the candidate. Set `VERSION`, all three plugin manifests and the base template lock to `0.6.0`. Set the two catalog references to `v0.6.0`. Verify that the other catalog fields match the approved base and run the package validator.
- [x] TASK-002 — After TASK-001, prepare the dated changelog section covering PRs #64, #66, #44, #71 and #74. Keep an accurate release-preparation entry under Unreleased. Update the English, Portuguese and Spanish READMEs. Complete CHECK-002 by comparing the documents with the merge history and verifying that the extracted release notes reproduce the dated section body.
- [x] TASK-003 — After TASK-002, perform CHECK-003. Capture the upstream tag inventory and check for an existing release, including drafts. Exercise a conflicting tag in a disposable remote and record the expected response to conflicting release notes and an inaccessible endpoint. Completion requires evidence of how an occupied tag is preserved and a clear account of the checks that still depend on publication.
- [x] TASK-004 — After TASK-001 through TASK-003, run CHECK-001 on the final candidate with pinned dependencies and the reviewed comparison base. Record suite results, all three check outcomes, and assessments for all six acceptance scenarios and three retained catalog regressions. Apply the approved pre-merge exclusion to REQ-002 scenario 1. Resolve open findings and verify that all required evidence matches the candidate before documentary closure.

## Archive and PR review

Once the four tasks meet their completion criteria, run the selected delivery validator, prepare the dossier under `specs/archive/release-v0-6-0/` and verify it with `--change release-v0-6-0 --phase delivery --require-archive`. Run the full repository validation against the actual PR base with `--baseline` and `--require-archive`. Submit the validated candidate for independent review and required CI. Review any subsequent base or candidate changes before merge.

## Publication after merge

Use the SHA reported by the merged PR and confirm it is on upstream main. Repeat the tag and release checks, then publish the annotated tag and GitHub release following the approved [design](design.md#publication). If a partial attempt already created a matching tag, verify its type and target before resuming. Report a conflict before taking any further publication action. Verify the remote tag, target, public release status and notes against the merged changelog, and confirm earlier tags retain their recorded targets. Report the release URL, SHA and separately observed client update status. These observations establish release completion after the pre-merge tasks have closed.
