---
sdd_version: 3
change: release-v0-6-0
tasks:
  - id: TASK-001
    description: Prepare the 0.6.0 package and both exact-reference catalogs.
    requirements: [REQ-001]
    status: pending
  - id: TASK-002
    description: Reconcile release notes and user documentation with the merged changes.
    requirements: [REQ-001]
    status: pending
  - id: TASK-003
    description: Verify publication prerequisites and exercise collision handling.
    requirements: [REQ-002]
    status: pending
  - id: TASK-004
    description: Validate the release candidate and record the pre-merge assessments.
    requirements: [REQ-001, REQ-002]
    status: pending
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
  plan_digest: null
  results: []
  assessments: []
  findings: []
closure: active
---

# Release v0.6.0 tasks

For each planned check, capture the declared input digest before and after execution. Record the tested revision, environment, observations and evidence under `docs/validation/release-v0-6-0/`. Re-run an affected check when its inputs change.

- [ ] TASK-001 — Compare upstream main with the approved base `6247a7c0219f342cdb97cb7815798e053c0a2596` and reconcile any additional changes before preparing the candidate. Set `VERSION`, all three plugin manifests and the base template lock to `0.6.0`. Set the two catalog references to `v0.6.0`. Verify that the other catalog fields match the approved base and run the package validator.
- [ ] TASK-002 — After TASK-001, prepare the dated changelog section covering PRs #64, #66, #44, #71 and #74. Keep an accurate release-preparation entry under Unreleased. Update the English, Portuguese and Spanish READMEs. Complete CHECK-002 by comparing the documents with the merge history and verifying that the extracted release notes reproduce the dated section body.
- [ ] TASK-003 — After TASK-002, perform CHECK-003. Capture the upstream tag inventory and check for an existing release, including drafts. Exercise a conflicting tag in a disposable remote and record the expected response to conflicting release notes and an inaccessible endpoint. Completion requires evidence of how an occupied tag is preserved and a clear account of the checks that still depend on publication.
- [ ] TASK-004 — After TASK-001 through TASK-003, run CHECK-001 on the final candidate with pinned dependencies and the reviewed comparison base. Record suite results, all three check outcomes, and assessments for all six acceptance scenarios and three retained catalog regressions. Apply the approved pre-merge exclusion to REQ-002 scenario 1. Resolve open findings and verify that all required evidence matches the candidate before documentary closure.

## Archive and PR review

Once the four tasks meet their completion criteria, run the selected delivery validator, prepare the dossier under `specs/archive/release-v0-6-0/` and verify it with `--change release-v0-6-0 --phase delivery --require-archive`. Run the full repository validation against the actual PR base with `--baseline` and `--require-archive`. Submit the validated candidate for independent review and required CI. Review any subsequent base or candidate changes before merge.

## Publication after merge

Use the SHA reported by the merged PR and confirm it is on upstream main. Repeat the tag and release checks, then publish the annotated tag and GitHub release following the approved [design](design.md#publication). If a partial attempt already created a matching tag, verify its type and target before resuming. Report a conflict before taking any further publication action. Verify the remote tag, target, public release status and notes against the merged changelog, and confirm earlier tags retain their recorded targets. Report the release URL, SHA and separately observed client update status. These observations establish release completion after the pre-merge tasks have closed.
