---
sdd_version: 3
change: ignore-python-generated-files
tasks:
- id: TASK-001
  description: Review the existing ignore rules and changelog entry against the approved
    design; correct any deviations.
  requirements:
  - REQ-001
  - REQ-002
  status: completed
- id: TASK-002
  description: Execute the approved Git behavior and documentation checks and record
    their evidence and input snapshots.
  requirements:
  - REQ-001
  - REQ-002
  status: completed
- id: TASK-003
  description: Execute the complete repository validation suite and record actual
    results and input snapshots.
  requirements:
  - REQ-002
  status: completed
- id: TASK-004
  description: Assess all acceptance scenarios and retained regression obligations
    against current evidence and resolve any findings.
  requirements:
  - REQ-001
  - REQ-002
  status: completed
review:
  revision: 2
  state: approved
  blockers: []
  upstream:
    proposal: 9da9cb456c7610cd3fc88a6a77e1b515fe357db1166c845635418cecf06b9206
    design: 54b4398e281f935b8389b4ae259d38db4e174b521360caa08ea0faa029066534
  approval:
    source: Developer reply in the Codex chat for PR 71 after Gate 3 R2 presentation.
    quote: Aprovo as Tasks da revisão 2 e autorizo sua execução e validação.
    revision: 2
    digest: ca4f8fd1b6108cd1aee964c4a3661e0bc90fa402193547ffea838c2c5259e31f
validation:
  plan_digest: ca4f8fd1b6108cd1aee964c4a3661e0bc90fa402193547ffea838c2c5259e31f
  results:
  - check: CHECK-001
    result: pass
    evidence: docs/validation/ignore-python-generated-files/CHECK-001-r2.txt
    revision: Working tree based on c507b0d8d51b23e97e3c1e115c23ebbbec6daaf6 with
      approved SDD R2 artifacts
    input_digest_before: 4e5a63dd557a79981638e77084ef2bae2a5771deec4c795d99450b1d099860ae
    input_digest_after: 4e5a63dd557a79981638e77084ef2bae2a5771deec4c795d99450b1d099860ae
    context: &id001
      execution: local
      environment: Clean local clone on macOS 26.5.2, Python 3.11.4 and Git 2.50.1
        with copied validation environment
      observed: true
  - check: CHECK-002
    result: pass
    evidence: docs/validation/ignore-python-generated-files/CHECK-002-r2-clean.txt
    revision: Clean local clone of commit 35e0fe736cf6b6f5eb99e5f77dfe159d3f7af9fa
      with the current dossier active for validation; generated local files excluded
    input_digest_before: 52e94e05d473550fb375026c4933c9ee40788218a48a4ae73757118179a7a055
    input_digest_after: 52e94e05d473550fb375026c4933c9ee40788218a48a4ae73757118179a7a055
    context: *id001
  assessments:
  - obligation:
      local:
        requirement: REQ-001
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/ignore-python-generated-files/CHECK-001-r2.txt
    explanation: Git matched the root virtual environment to the new directory rule.
  - obligation:
      local:
        requirement: REQ-001
        scenario: 2
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/ignore-python-generated-files/CHECK-001-r2.txt
    explanation: Git matched the nested bytecode cache to the new directory rule.
  - obligation:
      local:
        requirement: REQ-001
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/ignore-python-generated-files/CHECK-001-r2.txt
    explanation: An ordinary file returned exit 1 and did not match an ignore rule.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/ignore-python-generated-files/CHECK-001-r2.txt
    explanation: All baseline lines remain in order; representative existing ignores
      and the .env.example exception behaved as expected.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 2
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/ignore-python-generated-files/CHECK-001-r2.txt
    explanation: The README retains the virtual environment setup and Unreleased describes
      the change.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 3
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/ignore-python-generated-files/CHECK-002-r2-clean.txt
    explanation: The complete maintained suite exited successfully; its four test
      groups ran 231, 50, 15 and 13 tests.
  - obligation:
      regression:
        impact: 1
        scenario: 0
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/ignore-python-generated-files/CHECK-001-r2.txt
    explanation: Comparison retained every base ignore rule in order; Git confirmed
      representative exclusions and the exception.
  findings: []
closure: prepared
---

# Tasks

- [x] TASK-001 — Review the existing ignore rules and changelog entry against the approved design; correct any deviations.
- [x] TASK-002 — Execute the approved Git behavior and documentation checks and record their evidence and input snapshots.
- [x] TASK-003 — Execute the complete repository validation suite and record actual results and input snapshots.
- [x] TASK-004 — Assess all acceptance scenarios and retained regression obligations against current evidence and resolve any findings.

## Dependencies and completion

TASK-001 precedes both checks. TASK-002 and TASK-003 use the approved Design methods, matching before/after input digests and actual observed results. TASK-004 follows both checks and requires an explicit assessment for every applicable scenario and regression obligation. Any finding must be resolved or remain visible; a failure or unavailable evidence cannot establish delivery readiness. The full local suite is assessed here; the subsequent delivery guard is a separate checkpoint, avoiding the circular prerequisite removed in Requirements R2.

After the tasks and local delivery validation pass, prepare the dossier in the archive and run the selected `--require-archive` guard. Commit and push the dossier to PR #71, mark it ready only after that preflight, and observe final remote checks and human PR approval before the separately authorized merge. These delivery checkpoints are not claimed by task completion.

## Planning review

Tasks R1 were approved and authorized in the Codex chat: "Aprovo as Tasks da revisão 1 e autorizo sua execução e validação." The approved digest was `c421cd97ebd444f2ca3a370edda6cb185fa8921ba79312d7624c632c7fbb2a8a`. They are superseded pending the upstream R2 review.

## Progress

CHECK-001 and CHECK-002 were executed after R1 approval, with passing output retained in `docs/validation/ignore-python-generated-files/`. The changed requirement reopens planning; these attempts are historical observations and do not establish readiness under the revised plan.

## Validation evidence

CHECK-001 and CHECK-002 passed on the approved R2 plan; matching before/after input digests and scenario assessments are recorded above. The full suite ran 231, 50, 15 and 13 tests. The first R2 full-suite snapshot included local ignored files and failed CI freshness. CHECK-002 was rerun in a clean clone with matching pre/post input digests; the original R2 output is retained. Remote CI and PR review are separate checkpoints.

## Delivery

The dossier is prepared for delivery review; archive storage does not establish remote CI success, approval or merge.
