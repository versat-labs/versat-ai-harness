---
sdd_version: 3
change: trilingual-user-facing-content
tasks:
  - id: TASK-001
    description: Validate Markdown families in the project's declared publication scope.
    requirements: [REQ-001, REQ-003, REQ-004]
    status: completed
  - id: TASK-002
    description: Validate UI catalogs and exercise a rendered interface in each locale.
    requirements: [REQ-001, REQ-002, REQ-004]
    status: completed
  - id: TASK-003
    description: Run the Harness translation check locally and in the push and PR workflow.
    requirements: [REQ-003, REQ-004]
    status: completed
  - id: TASK-004
    description: Demonstrate adoption through the exact-provider consumer validation entry point.
    requirements: [REQ-002, REQ-003, REQ-004]
    status: completed
  - id: TASK-005
    description: Publish and verify equivalent authoring and review instructions in all three languages.
    requirements: [REQ-001, REQ-002, REQ-003, REQ-004]
    status: completed
  - id: TASK-006
    description: Verify local and GitHub Actions outcomes against the approved acceptance and regression scenarios.
    requirements: [REQ-001, REQ-002, REQ-003, REQ-004]
    status: completed
review:
  revision: 1
  state: approved
  blockers: []
  upstream:
    proposal: 5cbe3b48bacda3783cd1630f024e0be91e643ef1ddf7db64cc6f42f68df00923
    design: 458f6d1e58fd44dc7a7dafb89dd6093a0f5220540ad43ed9f65095e69f260922
  approval:
    source: Developer reply after reviewing Tasks R1 in the issue 26 Codex conversation.
    quote: "Aprovo o Plano de Tarefas R1 e autorizo o início da implementação da issue #26."
    revision: 1
    digest: f01d0fa3c43c2bd63df3a4c540b4f931ad40a08d8b2ccc9a99ecb34bdcf59de8
validation:
  plan_digest: f01d0fa3c43c2bd63df3a4c540b4f931ad40a08d8b2ccc9a99ecb34bdcf59de8
  results:
  - check: CHECK-001
    result: pass
    evidence: docs/validation/trilingual-user-facing-content/CHECK-001.txt
    revision: worktree input cccde7aac25f7fb48c87adaab8a91cc9d4552e9306acecf33f36942e2d3e816f
    input_digest_before: cccde7aac25f7fb48c87adaab8a91cc9d4552e9306acecf33f36942e2d3e816f
    input_digest_after: cccde7aac25f7fb48c87adaab8a91cc9d4552e9306acecf33f36942e2d3e816f
    context:
      execution: local
      environment: Darwin / Python 3.11.4
      observed: true
  - check: CHECK-002
    result: pass
    evidence: docs/validation/trilingual-user-facing-content/CHECK-002.txt
    revision: worktree input bbc68595bc9673c81564ec35a6aae226b6f6d0c8831b64c16df71d84c3cb57d7
    input_digest_before: bbc68595bc9673c81564ec35a6aae226b6f6d0c8831b64c16df71d84c3cb57d7
    input_digest_after: bbc68595bc9673c81564ec35a6aae226b6f6d0c8831b64c16df71d84c3cb57d7
    context:
      execution: local
      environment: Darwin / Python 3.11.4
      observed: true
  - check: CHECK-003
    result: pass
    evidence: docs/validation/trilingual-user-facing-content/CHECK-003.txt
    revision: worktree input 68cb97596bb4e00a4ee3f5451e1b549ceb88e7876d68f8313f3734eb7292436d
    input_digest_before: 68cb97596bb4e00a4ee3f5451e1b549ceb88e7876d68f8313f3734eb7292436d
    input_digest_after: 68cb97596bb4e00a4ee3f5451e1b549ceb88e7876d68f8313f3734eb7292436d
    context:
      execution: local
      environment: Darwin / Python 3.11.4
      observed: true
  - check: CHECK-004
    result: pass
    evidence: docs/validation/trilingual-user-facing-content/CHECK-004.md
    revision: GitHub Actions push 46493684573 and 46493821479, PR 46493863239 at c8f0e08d52e8a1e0c041eee5a3e1f154358ed242
    input_digest_before: 68cb97596bb4e00a4ee3f5451e1b549ceb88e7876d68f8313f3734eb7292436d
    input_digest_after: 68cb97596bb4e00a4ee3f5451e1b549ceb88e7876d68f8313f3734eb7292436d
    context:
      execution: ci
      environment: GitHub Actions ubuntu-latest / Validate Harness / push and pull_request
      observed: true
  assessments:
  - obligation:
      local:
        requirement: REQ-001
        scenario: 1
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/trilingual-user-facing-content/CHECK-002.txt
    explanation: All three quickstarts lead to a working example. The documented commands displayed localized
      greetings and diagnosed both introduced omissions before passing after repair.
  - obligation:
      local:
        requirement: REQ-001
        scenario: 2
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/trilingual-user-facing-content/CHECK-002.txt
    explanation: The English title was changed to Home page. The equivalent existing Spanish and Portuguese labels
      were each reviewed against the rendered screen.
  - obligation:
      local:
        requirement: REQ-001
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    - CHECK-002
    evidence: docs/validation/trilingual-user-facing-content/CHECK-002.txt
    explanation: The guide and scope tests distinguish published guides from Spanish internal PR guidance and
      English SDD records.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    - CHECK-002
    evidence: docs/validation/trilingual-user-facing-content/CHECK-002.txt
    explanation: The example rendered Home, Inicio and Início and interpolated Ada in the intended greeting in
      every locale.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 2
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/trilingual-user-facing-content/CHECK-001.txt
    explanation: Removing title from either locale produced a locale/key failure even though English fallback
      rendered Home. Blank values and changed fields failed the reference check.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 3
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/trilingual-user-facing-content/CHECK-002.txt
    explanation: A synthetic literal Save remained visible in English in both translations while the catalog check
      passed. The documented screen review exposed the literal.
  - obligation:
      local:
        requirement: REQ-003
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/trilingual-user-facing-content/CHECK-001.txt
    explanation: A newly discovered dotted guide name produced locale-specific failures for missing and blank
      siblings and passed after repair.
  - obligation:
      local:
        requirement: REQ-003
        scenario: 2
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/trilingual-user-facing-content/CHECK-001.txt
    explanation: Moving the English file alone exposed orphaned siblings. Moving the complete family restored
      coverage.
  - obligation:
      local:
        requirement: REQ-003
        scenario: 3
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/trilingual-user-facing-content/CHECK-002.txt
    explanation: Each quickstart reached its localized guide. Language switches and labeled English references
      resolved, and the worked commands produced equivalent outcomes.
  - obligation:
      local:
        requirement: REQ-004
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    - CHECK-003
    evidence: docs/validation/trilingual-user-facing-content/CHECK-003.txt
    explanation: In the pinned consumer fixture, docs-only mode reported UI inapplicable. Removing the declared
      publication directory still failed the check.
  - obligation:
      local:
        requirement: REQ-004
        scenario: 4
    result: pass
    checks:
    - CHECK-003
    evidence: docs/validation/trilingual-user-facing-content/CHECK-003.txt
    explanation: The Harness publication scope passed. A clean exact-provider consumer exercised the reference
      UI, document checks and its independent unit suite through full validation.
  - obligation:
      regression:
        impact: 1
        scenario: 0
    result: pass
    checks:
    - CHECK-001
    - CHECK-002
    evidence: docs/validation/trilingual-user-facing-content/CHECK-002.txt
    explanation: Raw coverage and localized rendering were exercised in three languages. Review detected a literal
      outside the catalog.
  - obligation:
      regression:
        impact: 2
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    - CHECK-003
    evidence: docs/validation/trilingual-user-facing-content/CHECK-003.txt
    explanation: The Harness family declaration and unit tests covered both siblings, including newly introduced
      guides.
  - obligation:
      regression:
        impact: 2
        scenario: 2
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/trilingual-user-facing-content/CHECK-002.txt
    explanation: The guide review followed all language switches and labeled canonical English destinations.
  - obligation:
      regression:
        impact: 2
        scenario: 3
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/trilingual-user-facing-content/CHECK-002.txt
    explanation: Translated commands, input mutations, diagnostics and repair outcomes agreed across the three
      guides.
  - obligation:
      regression:
        impact: 3
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    - CHECK-002
    evidence: docs/validation/trilingual-user-facing-content/CHECK-002.txt
    explanation: The Spanish PR template remained outside the declared publication area and the scope review matched
      the language contract.
  - obligation:
      local:
        requirement: REQ-004
        scenario: 1
    result: pass
    checks:
    - CHECK-003
    - CHECK-004
    evidence: docs/validation/trilingual-user-facing-content/CHECK-004.md
    explanation: The feature branch push without a PR failed on the missing Portuguese quickstart, the repaired
      push passed, and the draft PR ran the translation step successfully.
  - obligation:
      local:
        requirement: REQ-004
        scenario: 2
    result: pass
    checks:
    - CHECK-003
    - CHECK-004
    evidence: docs/validation/trilingual-user-facing-content/CHECK-004.md
    explanation: Both local and hosted executions reported the same locale and missing path on the negative revision
      and passed on the restored tree. The full PR jobs and the required consumer suites covered by CHECK-003
      also passed.
  findings: []
closure: prepared
---

# Tasks

## Implementation and completion criteria

- [x] TASK-001 — Add the read-only `docs` command to `validators/localization/validate.py` and its cases in `tests/validators/test_localization.py`. Start here to establish shared root handling and diagnostics. CHECK-001 must discover new guides, recognize dotted names and orphaned siblings, fail on missing, blank or unreadable declared sources, and pass after repair or a coordinated rename. Exercise both recursive directories and individual documents, including a family with every member missing. Prove that paths stay inside the project and that an internal Spanish PR template and an English SDD artifact outside the selected scope generate no translation findings.

- [x] TASK-002 — Extend the CLI from TASK-001 with the `ui` command. Add the maintained synthetic catalogs, rendered interface and documentation example under `tests/fixtures/localization/`. CHECK-001 must observe the correct label and interpolated message in all three locales. Demonstrate that an English fallback can render a label while the raw-catalog check still fails for a missing translation. Exercise blank values, missing or malformed catalogs, duplicate keys, mismatched fields, escaped braces and unsupported syntax. Diagnostics must identify the affected locale and file or key, and fixing the resource must clear the finding.

- [x] TASK-003 — After TASK-001, declare the Harness publication paths once under `scripts/validate/` and call that entry point from local package validation and a named step in the GitHub Actions quality job. Include the root README, CONTRIBUTING and SECURITY families, the published product and user-documentation directories, and the release note linked by the README. Report the absence of product UI independently of the documentation result. Extend `tests/execution/test_ci.py` for CHECK-003. With the same missing sibling, the local command and workflow step must report the same locale and path, fail, and pass after repair. Verify feature-branch push and PR routing and preserve the existing quality and SDD checks.

- [x] TASK-004 — After TASK-001 and TASK-002, provide the worked integration with the optional consumer validation assets. Bind its project command to a verified exact provider, declare the relevant inputs, and register translation checks alongside the project's required suites. CHECK-003 must exercise a project with UI and docs and a docs-only project through full validation. Verify that missing docs still fail in the latter and an independent failing suite is still executed and reported. Demonstrate the framework-native test route for catalogs outside the reference grammar in the adoption instructions.

- [x] TASK-005 — After TASK-002 through TASK-004, write the English authoring guide and its Spanish and Portuguese siblings, link them from the three quickstarts, and update the architecture overview and Unreleased entry to describe delivered behavior. Use the same maintained example as the tests. Complete CHECK-002 from each quickstart, following the localized links, switching UI languages, introducing one omission in each surface and repairing it using the diagnostics. Compare instructions and results across languages, verify links to English-only material, and demonstrate review of a hard-coded UI label and an English edit for which an existing translation remains accurate.

- [x] TASK-006 — After TASK-001 through TASK-005, run CHECK-001 through CHECK-003 against the completed candidate, including `./scripts/validate/run.sh --quality-base origin/main`. For CHECK-004 use an authorized test branch or disposable integration repository. Observe a push before a PR exists with a missing sibling, the corrected passing push, and a PR run exposing the check. Record run links, events, tested revisions and the diagnostic alongside the corresponding local result. Use the Design's declared input snapshots and record findings and assessments for all 13 acceptance scenarios and five retained regression obligations. Completion requires current passing evidence for all four checks. If the remote run is unavailable, record CHECK-004 as unverified and keep this task open.

The approved [Design](design.md) defines the four checks and their evidence scopes. The real Actions observation is a pre-delivery integration check. It can use an authorized test context before the implementation PR is ready for review.

## Progress

TASK-001 through TASK-005 met their local completion criteria. The authorized branch push and draft PR completed CHECK-004 and TASK-006. CHECK-003 was rerun after integrating the main branch update from PR #64.

## Validation evidence

The three local checks passed with matching before/after input snapshots. See the [unit results](../../../docs/validation/trilingual-user-facing-content/CHECK-001.txt), [three-language walkthrough](../../../docs/validation/trilingual-user-facing-content/CHECK-002.txt) and [full package validation](../../../docs/validation/trilingual-user-facing-content/CHECK-003.txt). An early consumer test exposed an untracked synthetic changelog that invalidated its comparison base. The fixture now tracks its baseline changelog before modifying it, and the complete suite passed.

CHECK-004 passed. The [hosted workflow evidence](../../../docs/validation/trilingual-user-facing-content/CHECK-004.md) records the expected negative push, corrected push and successful draft PR workflow. All 13 acceptance scenarios and five retained regression obligations have current assessments.

## Delivery

The archived dossier accompanies the implementation in [PR #66](https://github.com/versat-labs/versat-ai-harness/pull/66). The four checks and their evidence are recorded above.
