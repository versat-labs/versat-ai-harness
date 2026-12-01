---
sdd_version: 3
change: documentation-standards
tasks:
  - id: TASK-001
    description: Define consumer documentation layout and preserve compatible bootstrap and ADR references
    requirements: [REQ-001]
    status: completed
  - id: TASK-002
    description: Guide documentation work through existing SDD stages
    requirements: [REQ-002, REQ-003]
    status: completed
  - id: TASK-003
    description: Write trilingual guidance and examples for publishing product documentation and feature pages
    requirements: [REQ-003, REQ-004]
    status: completed
  - id: TASK-004
    description: Build and test the deterministic advisory documentation report
    requirements: [REQ-005]
    status: completed
  - id: TASK-005
    description: Connect the optional report to Harness PR checks and document consumer adoption
    requirements: [REQ-005]
    status: completed
  - id: TASK-006
    description: Record current acceptance evidence and verify the integrated Harness change
    requirements: [REQ-001, REQ-002, REQ-003, REQ-004, REQ-005]
    status: completed
review:
  revision: 2
  state: approved
  blockers: []
  upstream:
    proposal: "2fef179090a22f6c31db50ccf4fd99d7638fc559d5c176ecbb455b4f2493e2a4"
    design: "1bc369d115d9ba74abf43458a1b863b5ee87b9322f190cba527e3a5861f8358d"
  approval:
    source: "Developer approval and execution request in the Issue #23 Codex conversation"
    quote: "Aprovo o plano de tarefas da revisão 2. Pode revalidar, arquivar o dossiê, atualizar o PR #44 e verificar se os checks passam no GitHub."
    revision: 2
    digest: "3095e26cd473474b219aa7e2e7553d97ece0390582b84a227e2f0fdbd8677f75"
validation:
  plan_digest: 3095e26cd473474b219aa7e2e7553d97ece0390582b84a227e2f0fdbd8677f75
  results:
  - check: CHECK-001
    result: pass
    evidence: docs/validation/documentation-standards/revision-2/check-001.txt
    revision: Revision 2 local implementation tree ff342cb65490e511e5d31f0fb60ff0b7928d4a1d before evidence
      bookkeeping
    input_digest_before: 9051a67a62d4092c827ad743632b6f3644bf230cc7c817911b271a3d58ddf9f0
    input_digest_after: 9051a67a62d4092c827ad743632b6f3644bf230cc7c817911b271a3d58ddf9f0
    context:
      execution: local
      environment: Darwin arm64, CPython 3.14, Git 2.54, integrated Harness 0.5.0, synthetic review fixtures
        where applicable
      observed: true
  - check: CHECK-002
    result: pass
    evidence: docs/validation/documentation-standards/revision-2/check-002.txt
    revision: Revision 2 local implementation tree ff342cb65490e511e5d31f0fb60ff0b7928d4a1d before evidence
      bookkeeping
    input_digest_before: c6aff673fb1d02032a4caca19c6bd02619c7ae91a43222ab330ffeac9cb63e12
    input_digest_after: c6aff673fb1d02032a4caca19c6bd02619c7ae91a43222ab330ffeac9cb63e12
    context:
      execution: local
      environment: Darwin arm64, CPython 3.14, Git 2.54, integrated Harness 0.5.0, synthetic review fixtures
        where applicable
      observed: true
  - check: CHECK-003
    result: pass
    evidence: docs/validation/documentation-standards/revision-2/check-003.txt
    revision: Revision 2 local implementation tree ff342cb65490e511e5d31f0fb60ff0b7928d4a1d before evidence
      bookkeeping
    input_digest_before: caddc3a7cfc6e5b4249f0c55b939dd5ef45b043ffe9799d94c50d9291171d5e0
    input_digest_after: caddc3a7cfc6e5b4249f0c55b939dd5ef45b043ffe9799d94c50d9291171d5e0
    context:
      execution: local
      environment: Darwin arm64, CPython 3.14, Git 2.54, integrated Harness 0.5.0, synthetic review fixtures
        where applicable
      observed: true
  - check: CHECK-004
    result: pass
    evidence: docs/validation/documentation-standards/revision-2/check-004.txt
    revision: Revision 2 local implementation tree ff342cb65490e511e5d31f0fb60ff0b7928d4a1d before evidence
      bookkeeping
    input_digest_before: b1250f5d46be663f08de79eb43c5b1ccb6a106649c691e1eaa6d4f4d6881236f
    input_digest_after: b1250f5d46be663f08de79eb43c5b1ccb6a106649c691e1eaa6d4f4d6881236f
    context:
      execution: local
      environment: Darwin arm64, CPython 3.14, Git 2.54, integrated Harness 0.5.0, synthetic review fixtures
        where applicable
      observed: true
  - check: CHECK-005
    result: pass
    evidence: docs/validation/documentation-standards/revision-2/check-005.txt
    revision: Revision 2 local implementation tree ff342cb65490e511e5d31f0fb60ff0b7928d4a1d before evidence
      bookkeeping
    input_digest_before: 623c996513324ca70fa9fd81102bc88613c829c272f0bc4d28634283012c2806
    input_digest_after: 623c996513324ca70fa9fd81102bc88613c829c272f0bc4d28634283012c2806
    context:
      execution: local
      environment: Darwin arm64, CPython 3.14, Git 2.54, integrated Harness 0.5.0, synthetic review fixtures
        where applicable
      observed: true
  - check: CHECK-006
    result: pass
    evidence: docs/validation/documentation-standards/revision-2/check-006.txt
    revision: Revision 2 local implementation tree ff342cb65490e511e5d31f0fb60ff0b7928d4a1d before evidence
      bookkeeping
    input_digest_before: 14d666aa142e70103ea8a5c5b9230044f403a0f0c06bcdc4c45f7a4772fd8f25
    input_digest_after: 14d666aa142e70103ea8a5c5b9230044f403a0f0c06bcdc4c45f7a4772fd8f25
    context:
      execution: local
      environment: Darwin arm64, CPython 3.14, Git 2.54, integrated Harness 0.5.0, synthetic review fixtures
        where applicable
      observed: true
  assessments:
  - obligation:
      local:
        requirement: REQ-001
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/documentation-standards/revision-2/check-001.txt
    explanation: The usable fixture README resolved to the new quickstart. The standard assigns detailed
      guides to the user-docs guides directory.
  - obligation:
      local:
        requirement: REQ-001
        scenario: 2
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/documentation-standards/revision-2/check-001.txt
    explanation: The standard lists each applicable technical and reader path. The reader overview linked
      to the guide while shared bootstrap discovery remained in specs/product/overview.md. The explicit
      ADR reference resolved. ADR-0018 and ADR-0023 each resolved uniquely in the provider.
  - obligation:
      local:
        requirement: REQ-001
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/documentation-standards/revision-2/check-001.txt
    explanation: The empty fixture kept only inherited discovery, and the legacy fixture retained its
      working first-use link and identical lockfile bytes.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 1
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/documentation-standards/revision-2/check-002.txt
    explanation: The scheduling fixture identified the operator, purpose, goal and existing guide. The
      revised guidance separates reader usage information from relevant technical rationale and contracts.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 2
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/documentation-standards/revision-2/check-002.txt
    explanation: The CLI output matched the expected next run and supplied both product and guide evidence.
      The unavailable restricted UI was explicitly unverified.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 3
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/documentation-standards/revision-2/check-002.txt
    explanation: The internal queue refactor had no user, contract or operations impact. The guidance
      required no guide or separate task.
  - obligation:
      local:
        requirement: REQ-003
        scenario: 1
    result: pass
    checks:
    - CHECK-003
    evidence: docs/validation/documentation-standards/revision-2/check-003.txt
    explanation: English, Portuguese and Spanish siblings linked to each other and documented the same
      schedule outcome, access approval and recovery steps.
  - obligation:
      local:
        requirement: REQ-003
        scenario: 2
    result: pass
    checks:
    - CHECK-003
    evidence: docs/validation/documentation-standards/revision-2/check-003.txt
    explanation: The localized guides labeled the English project-validation reference, and its reporting
      anchor resolved. The Documentation Standard refers to the current Language Standard. Each quickstart
      preserved its translation coverage link and publication guide link.
  - obligation:
      local:
        requirement: REQ-004
        scenario: 1
    result: pass
    checks:
    - CHECK-004
    evidence: docs/validation/documentation-standards/revision-2/check-004.txt
    explanation: The public preview tracked Reporting ownership, a chosen destination and approved revision,
      all locale links, a verified scheduled result and the prior revision for restoration.
  - obligation:
      local:
        requirement: REQ-004
        scenario: 2
    result: pass
    checks:
    - CHECK-004
    evidence: docs/validation/documentation-standards/revision-2/check-004.txt
    explanation: The Support draft stayed outside the public preview. The pending record named its owner
      and the destination and access approval needed before exposure.
  - obligation:
      local:
        requirement: REQ-005
        scenario: 1
    result: pass
    checks:
    - CHECK-005
    - CHECK-006
    evidence: docs/validation/documentation-standards/revision-2/check-005.txt
    explanation: Synthetic Git snapshots produced actionable pass, fail and not-applicable rows, explicit
      unavailable results and human review items in the Markdown summary.
  - obligation:
      local:
        requirement: REQ-005
        scenario: 2
    result: pass
    checks:
    - CHECK-005
    - CHECK-006
    evidence: docs/validation/documentation-standards/revision-2/check-006.txt
    explanation: The workflow review and tests confirmed read access, GitHub summary output and unchanged
      structural and quality jobs. The mixed report showed satisfied and failed rules without presenting
      semantic compliance as automated. The quality definition again matches main, including the required
      published translation step.
  - obligation:
      regression:
        impact: 2
        scenario: 2
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/documentation-standards/revision-2/check-001.txt
    explanation: The legacy fixture used its existing first-use guide without a duplicate or broken README
      link.
  - obligation:
      regression:
        impact: 2
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/documentation-standards/revision-2/check-001.txt
    explanation: The empty fixture produced no quickstart or claim of usable behavior.
  - obligation:
      regression:
        impact: 4
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/documentation-standards/revision-2/check-001.txt
    explanation: The usable fixture README pointed to the actual first-use guide.
  - obligation:
      regression:
        impact: 4
        scenario: 2
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/documentation-standards/revision-2/check-001.txt
    explanation: The revised standard calls for more detailed guides only when warranted. The empty base
      does not scaffold empty guides.
  - obligation:
      regression:
        impact: 4
        scenario: 4
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/documentation-standards/revision-2/check-002.txt
    explanation: The latest SDD walkthrough moved the dossier and resolved the same README link before
      and after the move.
  - obligation:
      regression:
        impact: 5
        scenario: 1
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/documentation-standards/revision-2/check-002.txt
    explanation: The export fixture treated its guide update as part of the feature and validated the
      documented outcome.
  - obligation:
      regression:
        impact: 5
        scenario: 2
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/documentation-standards/revision-2/check-002.txt
    explanation: The internal refactor did not add a separate documentation task.
  - obligation:
      regression:
        impact: 5
        scenario: 3
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/documentation-standards/revision-2/check-002.txt
    explanation: The scheduling guidance was updated in its existing quickstart path.
  - obligation:
      regression:
        impact: 6
        scenario: 1
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/documentation-standards/revision-2/check-002.txt
    explanation: The documented CLI action produced the stated next-run outcome.
  - obligation:
      regression:
        impact: 6
        scenario: 2
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/documentation-standards/revision-2/check-002.txt
    explanation: The workflow still calls for verifying affected commands or UI steps against observable
      results. The restricted UI scenario exercised the explicit unavailable branch.
  - obligation:
      regression:
        impact: 6
        scenario: 3
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/documentation-standards/revision-2/check-002.txt
    explanation: Unavailable UI access was recorded as unverified without credit from the CLI check.
  - obligation:
      regression:
        impact: 6
        scenario: 4
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/documentation-standards/revision-2/check-002.txt
    explanation: The fixture reused the observed functional action to verify the guide.
  - obligation:
      regression:
        impact: 7
        scenario: 1
    result: pass
    checks:
    - CHECK-006
    evidence: docs/validation/documentation-standards/revision-2/check-006.txt
    explanation: Repository review confirmed the existing SDD process and three gates. Planning and validation
      still use the four dossier files and existing identifiers and evidence.
  - obligation:
      regression:
        impact: 7
        scenario: 2
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/documentation-standards/revision-2/check-001.txt
    explanation: The base still owns discovery and leaves reader guidance out of an empty scaffold.
  - obligation:
      regression:
        impact: 7
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/documentation-standards/revision-2/check-001.txt
    explanation: The legacy fixture preserved the first-use location and exact lockfile bytes. Adoption
      guidance requires a reviewed exact version.
  - obligation:
      regression:
        impact: 7
        scenario: 4
    result: pass
    checks:
    - CHECK-006
    evidence: docs/validation/documentation-standards/revision-2/check-006.txt
    explanation: The revised Standard refers to Language and Security, and publication guidance sends
      disclosure review to the existing policy.
  - obligation:
      regression:
        impact: 8
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/documentation-standards/revision-2/check-001.txt
    explanation: The base still contains the canonical discovery overview and composition guidance preserves
      inheritance.
  - obligation:
      regression:
        impact: 8
        scenario: 4
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/documentation-standards/revision-2/check-001.txt
    explanation: The readable product overview links to maintained material while discovery remains in
      its shared source.
  - obligation:
      regression:
        impact: 9
        scenario: 1
    result: pass
    checks:
    - CHECK-003
    evidence: docs/validation/documentation-standards/revision-2/check-003.txt
    explanation: The three publication guides use the English canonical filename and .pt.md and .es.md
      siblings.
  - obligation:
      regression:
        impact: 9
        scenario: 2
    result: pass
    checks:
    - CHECK-003
    evidence: docs/validation/documentation-standards/revision-2/check-003.txt
    explanation: Language switches and the localized quickstart links resolved. The English-only reference
      is labeled and its anchor exists.
  - obligation:
      regression:
        impact: 9
        scenario: 3
    result: pass
    checks:
    - CHECK-003
    evidence: docs/validation/documentation-standards/revision-2/check-003.txt
    explanation: Operational review found equivalent prerequisites, access decisions, expected execution
      and rollback across the three languages.
  - obligation:
      regression:
        impact: 10
        scenario: 0
    result: pass
    checks:
    - CHECK-006
    evidence: docs/validation/documentation-standards/revision-2/check-006.txt
    explanation: The implemented standard and guide use the existing policy ownership, and the advisory
      workflow adds read-only reporting independently of required validation and human decisions.
  findings: []
closure: prepared
---

# Tasks

- [x] TASK-001 — Verify the Documentation Standard, bootstrap and composition guidance against the integrated main branch. Retain applicable default paths, working navigation, equivalent existing paths, exact version pins and the shared bootstrap discovery record. Confirm the documentation decision at ADR-0023 and resolve short references to both ADR-0018 and ADR-0023 uniquely. Preserve the existing decision index, architecture guidance and release history, and verify the updated composition anchor.

- [x] TASK-002 — Update the existing SDD templates and workflow guidance to identify readers, feature purpose, affected living material and applicable locales during planning. Carry that work through existing Design checks and Tasks. Update documentation with implementation and verify observed usage through the existing evidence contract. Cover a no-impact change and an unavailable usage check without adding a gate or dossier field.

- [x] TASK-003 — Recheck the trilingual publication guide and both worked examples in the integrated branch. Preserve navigation to both the publication and translation coverage guides in each language. Verify that readers can identify ownership, destination, audience, approved source revision, locales, and verification, maintenance and recovery steps or pending decisions.

- [x] TASK-004 — Implement the report CLI under `validators/documentation/` and its local wrapper under `scripts/validate/`. Test a mixed comparison with satisfied and failed rows, including missing or empty counterparts and localized orphans. Also test complete removals, unrelated paths, moves, missing baseline or target inputs, safe rendering and bounded output. Completion requires actionable paths or reasons and clear human review items.

- [x] TASK-005 — Reconcile the advisory PR job and opt-in consumer workflow example with the integrated baseline. Preserve the required published translation check for pushes and PRs and keep the advisory read-only summary as a separate job. Verify the consumer example and guidance alongside the required localization adoption assets, then review the combined architecture and Unreleased entries.

- [x] TASK-006 — Execute CHECK-001 through CHECK-006 on the corrected branch against the current main baseline. Capture matching input snapshots before and after every run. Record fresh results and assess all 12 acceptance scenarios and 22 retained regression obligations on revision 2. Preserve revision 1 evidence as history. Run the full local Harness validation and, after documentary closure, the archive preflight before updating PR #44. Observe the resulting GitHub Actions checks after push as a separate delivery observation.

## Dependencies and completion checks

| Task | Depends on | Completion check |
| --- | --- | --- |
| TASK-001 | None | CHECK-001 walks through new, empty and legacy consumers, checks the composition link and verifies that ADR-0018 and ADR-0023 each resolve uniquely. |
| TASK-002 | TASK-001 | CHECK-002 traces the changed guide from planning to evidence and preserves navigation after dossier archival. |
| TASK-003 | TASK-001, TASK-002 | CHECK-003 compares language variants and technical links. CHECK-004 rehearses publication with public and restricted examples. |
| TASK-004 | TASK-001 | CHECK-005 exercises report decisions using representative repository snapshots and verifies the rendered output. |
| TASK-005 | TASK-004 | CHECK-005 verifies the adapter contract. CHECK-006 verifies the previously failing localization CI test, the restored required step, and advisory report permissions and presentation. |
| TASK-006 | TASK-001, TASK-002, TASK-003, TASK-004, TASK-005 | The six checks, scenario assessments and local package validation cover the final implementation. |

A rendered report and workflow contract review are the local evidence for PR presentation. Record the report in a real PR only if observed after separately authorized publication of that PR. The pre-merge task plan does not depend on that external observation. Prepare documentary closure through the existing workflow after validation.

## Planning review

The developer approved revision 2 and authorized revalidation, documentary closure, and an update to PR #44 in the Codex conversation.

Revision 1 is superseded by the reopening of the Design review. The prior approval is retained below.

```yaml
  approval:
    source: "Developer approval and explicit execution request in this Codex conversation after the Portuguese reading translation of Issue #23 Tasks revision 1"
    quote: "Aprovo o plano de tarefas da revisão 1 da issue #23. Pode iniciar a implementação."
    revision: 1
    digest: "ff9b6805e77f8d7c211a09851ad9b313df4926bf9db1888aa9cd7a08873081f9"
```

## Progress

All six approved tasks were reconciled and verified on the integrated Harness 0.5.0 branch. The published translations step was restored, and the documentation decision moved to ADR-0023.

## Validation evidence

All six checks passed with matching before and after input digests. All 12 acceptance scenarios and 22 retained regression obligations were reassessed. The revision 2 records in `docs/validation/documentation-standards/revision-2/` include the walkthroughs, fixture results and full local Harness validation. The passing regression test reproduced the required localization step contract that failed in the previous PR run.

The [revision 1 dossier](https://github.com/versat-labs/versat-ai-harness/blob/de05f82fa38e5a689302dd26464a81ef3add61d6/specs/archive/documentation-standards/tasks.md) and its evidence remain available as history. The restricted UI scenario verified the unavailable disposition; no production publishing was performed. Verification of the updated remote checks is a separate observation.

## Delivery

Revision 2 documentary closure is prepared in the implementation branch. Local archive and baseline checks passed. PR review and remote CI are separate delivery observations.
