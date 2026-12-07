---
sdd_version: 3
change: local-pre-pr-validation
tasks:
- id: TASK-001
  description: Define the visibility rule and version the reference environment and report contracts.
  requirements:
  - REQ-001
  - REQ-002
  - REQ-003
  - REQ-004
  - REQ-005
  status: completed
- id: TASK-002
  description: Compose private and public validation assets and reconcile existing workflow triggers.
  requirements:
  - REQ-001
  - REQ-005
  status: completed
- id: TASK-003
  description: Run the complete pre-PR checks against a pinned candidate and target on the reference machine.
  requirements:
  - REQ-002
  - REQ-003
  status: completed
- id: TASK-004
  description: Export sanitized candidate evidence and verify it by replay on a clean checkout.
  requirements:
  - REQ-002
  - REQ-003
  - REQ-004
  status: completed
- id: TASK-005
  description: Verify the final candidate during private archive submission and reassess changed PR refs.
  requirements:
  - REQ-003
  - REQ-004
  - REQ-005
  status: completed
- id: TASK-006
  description: Rehearse bootstrap and active-change migration against the maintained instructions.
  requirements:
  - REQ-001
  - REQ-002
  - REQ-003
  - REQ-004
  - REQ-005
  status: completed
- id: TASK-007
  description: Verify scheduling in GitHub for the private and public consumer configurations.
  requirements:
  - REQ-001
  - REQ-004
  status: completed
- id: TASK-008
  description: Run the required package checks and assess all planned scenarios and retained regressions.
  requirements:
  - REQ-001
  - REQ-002
  - REQ-003
  - REQ-004
  - REQ-005
  status: completed
review:
  revision: 1
  state: approved
  blockers: []
  upstream:
    proposal: 19c4038b3f1cac23f73966360393c5a981209719423e0458224e5a432bf5b1c2
    design: 81ce3cadedbac125734d9c6e0ec59f23b59b7422089cdea41de08dfbf4dfeae0
  approval:
    source: 'Developer reply to the Gate 3 request in the issue #73 Codex chat'
    quote: 'Aprovo as Tasks R1. Pode iniciar a implementação da issue #73.'
    revision: 1
    digest: 4fbd0d26216aa002f8c83b2145a4b266d397a22fd220df729441891772aa389e
validation:
  plan_digest: 4fbd0d26216aa002f8c83b2145a4b266d397a22fd220df729441891772aa389e
  results:
  - check: CHECK-001
    result: pass
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    revision: Portable inputs at 69bd28baf146ced5b8afe6af7fdc76e06bf06d60
    input_digest_before: d1e9342a0618776a8502cefbf93da6612763e10d7cc2e6570dc771b386e08725
    input_digest_after: d1e9342a0618776a8502cefbf93da6612763e10d7cc2e6570dc771b386e08725
    context:
      execution: local
      observed: true
      environment: Darwin arm64, Python 3.11.4
  - check: CHECK-002
    result: pass
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    revision: Portable inputs at 69bd28baf146ced5b8afe6af7fdc76e06bf06d60
    input_digest_before: fa11320281c03665fcaf798634d36f48fd02f2050751b23027f037f0d67405df
    input_digest_after: fa11320281c03665fcaf798634d36f48fd02f2050751b23027f037f0d67405df
    context:
      execution: local
      observed: true
      environment: Darwin arm64, Python 3.11.4
  - check: CHECK-003
    result: pass
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    revision: Portable inputs at 69bd28baf146ced5b8afe6af7fdc76e06bf06d60
    input_digest_before: fa11320281c03665fcaf798634d36f48fd02f2050751b23027f037f0d67405df
    input_digest_after: fa11320281c03665fcaf798634d36f48fd02f2050751b23027f037f0d67405df
    context:
      execution: local
      observed: true
      environment: Darwin arm64, Python 3.11.4
  - check: CHECK-004
    result: pass
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    revision: Portable inputs at 69bd28baf146ced5b8afe6af7fdc76e06bf06d60
    input_digest_before: fa11320281c03665fcaf798634d36f48fd02f2050751b23027f037f0d67405df
    input_digest_after: fa11320281c03665fcaf798634d36f48fd02f2050751b23027f037f0d67405df
    context:
      execution: local
      observed: true
      environment: Darwin arm64, Python 3.11.4
  - check: CHECK-005
    result: pass
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    revision: Portable inputs at 69bd28baf146ced5b8afe6af7fdc76e06bf06d60
    input_digest_before: d1e9342a0618776a8502cefbf93da6612763e10d7cc2e6570dc771b386e08725
    input_digest_after: d1e9342a0618776a8502cefbf93da6612763e10d7cc2e6570dc771b386e08725
    context:
      execution: local
      observed: true
      environment: Two fresh supervised native sessions and independent local replay on Darwin arm64 with Python
        3.11.4.
  - check: CHECK-006
    result: pass
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    revision: Portable inputs at 69bd28baf146ced5b8afe6af7fdc76e06bf06d60
    input_digest_before: c94affead95aa5874a340629efa31dde624c2bead19e4a1c8823ad027b8b4987
    input_digest_after: c94affead95aa5874a340629efa31dde624c2bead19e4a1c8823ad027b8b4987
    context:
      execution: local
      environment: Local observation through the GitHub REST API and PR checks view, with public jobs on Ubuntu
        24.04.
      observed: true
  - check: CHECK-007
    result: pass
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    revision: Portable inputs at 69bd28baf146ced5b8afe6af7fdc76e06bf06d60
    input_digest_before: b17e3021b10e391b3f0cecded5892a4c223dfaaf3b51ee7db441c52e34200cc6
    input_digest_after: b17e3021b10e391b3f0cecded5892a4c223dfaaf3b51ee7db441c52e34200cc6
    context:
      execution: local
      observed: true
      environment: Darwin arm64, Python 3.11.4
  assessments:
  - obligation:
      local:
        requirement: REQ-001
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    - CHECK-005
    - CHECK-006
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: Private bootstrap selected local validation without a mode prompt. Neither rehearsal head contained
      a workflow. Real push, PR open and synchronize events scheduled zero Actions jobs.
  - obligation:
      local:
        requirement: REQ-001
        scenario: 2
    result: pass
    checks:
    - CHECK-001
    - CHECK-006
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: The public standalone and updating pushes each ran only lint. Each corresponding PR event ran the
      native full suite exactly once. Its successful required result was visible on the PR.
  - obligation:
      local:
        requirement: REQ-001
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    - CHECK-005
    - CHECK-006
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: The supervised migrations preserved custom commands, the pin and rollback, and surfaced external
      checks for review. Removing the private workflow before pushing produced zero Actions jobs. Detailed private
      protection remains unverified, so consumer adoption readiness is pending.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 1
    result: pass
    checks:
    - CHECK-002
    - CHECK-005
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: The archived fixture ran its quality comparison against the common ancestor of diverged branches
      and executed the full configured suite.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 2
    result: pass
    checks:
    - CHECK-002
    - CHECK-005
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: The exact reference prerequisite was withheld and restored. The wrapper tests also rejected a dirty
      checkout or mismatched reference and retained the unsuccessful attempt.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 3
    result: pass
    checks:
    - CHECK-002
    - CHECK-003
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: The runner checks exposed empty, skipped, failing, missing and targeted work as non-passing for
      full delivery.
  - obligation:
      local:
        requirement: REQ-003
        scenario: 1
    result: pass
    checks:
    - CHECK-002
    - CHECK-003
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: The observed candidate export identifies local execution, all three Git revisions, exact provider,
      plan, input hashes, environment, quality, archive result and per-suite test counts.
  - obligation:
      local:
        requirement: REQ-003
        scenario: 2
    result: pass
    checks:
    - CHECK-003
    - CHECK-004
    - CHECK-005
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: A second clean checkout reproduced stable report fields. Mutating origin, suite scope, plan, snapshots
      or quality invalidated verification.
  - obligation:
      local:
        requirement: REQ-003
        scenario: 3
    result: pass
    checks:
    - CHECK-003
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: Independent test assertions scanned the exported passing and failing reports. Synthetic payload
      markers and raw machine paths stayed out of the shareable record.
  - obligation:
      local:
        requirement: REQ-004
        scenario: 1
    result: pass
    checks:
    - CHECK-004
    - CHECK-005
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: The selected prepared archive passed on its clean commit, generated separate report bytes, and
      passed read-only review against independently supplied synthetic PR observations.
  - obligation:
      local:
        requirement: REQ-004
        scenario: 2
    result: pass
    checks:
    - CHECK-003
    - CHECK-004
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: Moving the target while holding the merge base constant invalidated the report. Advancing the head
      also invalidated review. New complete runs passed on the changed candidates.
  - obligation:
      local:
        requirement: REQ-004
        scenario: 3
    result: pass
    checks:
    - CHECK-004
    - CHECK-005
    - CHECK-006
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: Service-evidence and archive-guard tests rejected missing independent results. The public PR still
      required human review after successful validation. Inaccessible private rules and the independent app suite
      remain unverified for that consumer.
  - obligation:
      local:
        requirement: REQ-005
        scenario: 1
    result: pass
    checks:
    - CHECK-004
    - CHECK-005
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: The behavior-only fixture reopened Design, while the explicit CI requirement reopened Proposal
      first. Prior approvals and CI evidence remained associated with their original plan.
  - obligation:
      local:
        requirement: REQ-005
        scenario: 2
    result: pass
    checks:
    - CHECK-004
    - CHECK-005
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: Gate history, rollback and independent wrapper replay were inspected. The archived fixture separately
      verified new full runs after candidate drift.
  - obligation:
      local:
        requirement: REQ-005
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    - CHECK-005
    - CHECK-007
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: The coordinator reviewed the English, Portuguese and Spanish examples against observed setup, successful
      full runs, missing reference prerequisites and replay behavior.
  - obligation:
      regression:
        impact: 1
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    - CHECK-007
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: A retained regression failed the hosted reference command in the event fixture.
  - obligation:
      regression:
        impact: 1
        scenario: 2
    result: pass
    checks:
    - CHECK-001
    - CHECK-004
    - CHECK-007
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: The public Harness archive tests preserved draft and ready event conditions.
  - obligation:
      regression:
        impact: 3
        scenario: 1
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: The failing retained regression produced a failing full run.
  - obligation:
      regression:
        impact: 3
        scenario: 2
    result: pass
    checks:
    - CHECK-002
    - CHECK-003
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: Targeted results were rejected for full readiness.
  - obligation:
      regression:
        impact: 3
        scenario: 3
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: The maintained test suite exercised interrupted, timed-out and empty runs with retained attempts.
  - obligation:
      regression:
        impact: 3
        scenario: 4
    result: pass
    checks:
    - CHECK-002
    - CHECK-004
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: Pure configuration/SDD checks did not execute the configured project commands.
  - obligation:
      regression:
        impact: 4
        scenario: 1
    result: pass
    checks:
    - CHECK-002
    - CHECK-003
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: The current export and runner tests recorded scope, source, environment and snapshots.
  - obligation:
      regression:
        impact: 4
        scenario: 2
    result: pass
    checks:
    - CHECK-003
    - CHECK-004
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: The replay tests rejected changed inputs, plan and revisions.
  - obligation:
      regression:
        impact: 4
        scenario: 3
    result: pass
    checks:
    - CHECK-003
    - CHECK-004
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: Mismatched CI origin and missing independent evidence prevented readiness.
  - obligation:
      regression:
        impact: 4
        scenario: 4
    result: pass
    checks:
    - CHECK-004
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: The committed archive retained verifiable evidence and produced no observed merge claim.
  - obligation:
      regression:
        impact: 5
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    - CHECK-005
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: The private bootstrap composed shared assets and executed the documented first-use path.
  - obligation:
      regression:
        impact: 5
        scenario: 2
    result: pass
    checks:
    - CHECK-001
    - CHECK-005
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: The migration retained custom test commands, restored its earlier exact pin and recovered.
  - obligation:
      regression:
        impact: 5
        scenario: 3
    result: pass
    checks:
    - CHECK-002
    - CHECK-005
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: The rehearsals and wrapper tests covered a passing run, required regression failure and unavailable
      prerequisites.
  - obligation:
      regression:
        impact: 7
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    - CHECK-002
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: Existing quality tests exercised local and CI command paths, including failing diagnostics.
  - obligation:
      regression:
        impact: 7
        scenario: 2
    result: pass
    checks:
    - CHECK-002
    - CHECK-007
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: An independent required suite failure remained visible when quality succeeded.
  - obligation:
      regression:
        impact: 7
        scenario: 3
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: Unavailable base and execution prerequisites produced non-passing results.
  - obligation:
      regression:
        impact: 7
        scenario: 4
    result: pass
    checks:
    - CHECK-001
    - CHECK-004
    - CHECK-007
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: The Harness tests retained draft/ready/main archive behavior and separate supervised evidence.
  - obligation:
      regression:
        impact: 9
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    - CHECK-002
    - CHECK-007
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: The maintained branch/PR translation tests detected a missing locale and recovery.
  - obligation:
      regression:
        impact: 9
        scenario: 2
    result: pass
    checks:
    - CHECK-001
    - CHECK-002
    - CHECK-007
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: The same translation scope produced matching diagnostics locally and under the hosted workflow
      command.
  - obligation:
      regression:
        impact: 10
        scenario: 1
    result: pass
    checks:
    - CHECK-004
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: The archive lifecycle test required current evidence and rejected an active sibling.
  - obligation:
      regression:
        impact: 10
        scenario: 2
    result: pass
    checks:
    - CHECK-004
    - CHECK-005
    evidence: docs/validation/local-pre-pr-validation/archive-verification.json
    explanation: Documentary closure and an actual remote merge remained separate in the observed fixtures.
  findings:
  - id: FIND-001
    source:
      plan: Live consumer scheduling under the current configuration
    category: partial
    state: resolved
    evidence: docs/validation/local-pre-pr-validation/remote-observations.md
    description: Both repositories were observed. Their historical runs and effective settings do not cover all
      required events using the reviewed consumer configuration.
    tasks:
    - TASK-007
    - TASK-008
    checks:
    - CHECK-006
    resolution: Observed authorized standalone pushes, draft PR openings and synchronized updates. The private heads
      had zero Actions runs and the public full suite passed once per PR head. The evidence records the limits of
      the private controls inventory.
closure: prepared
---

# Tasks

- [x] TASK-001 — Define the policy and versioned data contracts.
- [x] TASK-002 — Compose assets and route validation by visibility.
- [x] TASK-003 — Execute the full local pre-PR command.
- [x] TASK-004 — Export and replay candidate evidence.
- [x] TASK-005 — Integrate live archive and PR freshness checks.
- [x] TASK-006 — Rehearse adoption and migration using the published instructions.
- [x] TASK-007 — Observe private and public scheduling in GitHub.
- [x] TASK-008 — Run package validation and assess the approved coverage.

## Dependencies and completion criteria

### TASK-001 — Policy and schemas

Start here. Reconcile the index-resolved Testing Standard, affected technology rules (including C# analyzers) and SDD guidance with ADR-0024. Keep required independent checks identifiable. Extend the existing consumer configuration schema for a reviewed reference environment and define the closed, versioned schema for the shareable candidate report. Document old-pin and v1 compatibility alongside the new configuration.

Complete when schema fixtures accept a supported reference environment and well-formed report, reject missing required fields or undeclared report fields, and retain existing v1 uses. Policy examples must resolve private and public behavior from project visibility and preserve the existing contract for internal repositories. Verify through the schema and visibility cases of CHECK-001 and CHECK-003.

### TASK-002 — Bootstrap, maintenance and public workflow composition

Depends on TASK-001. Separate the shared wrapper/configuration from the public Actions overlay. Update the composition guide and bootstrap/maintenance Skills to apply the resolved policy. For existing private consumers, show the changes to direct, reusable, optional and inherited workflows, required status contexts, custom commands and the exact provider pin. Surface conflicts and mismatched or unavailable visibility before claiming setup readiness.

Complete when CHECK-001 shows that a private bootstrap skips the runner question and composes zero validation jobs, including optional reports and self-hosted jobs. A public topic push paired with a PR update must schedule the full suite once for the reviewed inputs, retain standalone branch quality and translation feedback, and preserve fork and draft/ready behavior. Verify actual scheduling separately in TASK-007.

### TASK-003 — Reference execution

Depends on TASK-001. Extend the Python consumer wrapper with the approved pre-PR entry point. Reuse provider verification, the quality comparator and the suite executor. Resolve the clean head, observed target tip and unique merge base. Check the reference environment and input snapshots before and after execution. Keep credentials used to observe remote refs outside project command execution. Update the technical guide with the command and recovery steps.

Complete when CHECK-002 exercises a diverged Git fixture and verifies quality against the merge base plus every required suite, automated evaluation and applicable translation check. Cover dirty inputs, missing history, provider or environment mismatch, interrupted runs, targeted selection and failed, empty, all-skipped or partial results. A failure in one component remains visible alongside the other component's outcome. An unavailable machine leaves the run pending without triggering Actions.

### TASK-004 — Reviewable evidence and replay

Depends on TASK-001 and TASK-003. Produce the approved report from actual execution. Bind repository, head, target tip, merge base, provider, approved plan, input hashes, environment, expected and executed checks, counts and outcomes. Keep raw logs in private attempt storage. Write each shareable report atomically outside tracked content and expose only the schema's allowed fields. Provide reviewer instructions for verifying transfer integrity and replaying on a fresh checkout.

Complete when CHECK-003 reproduces the stable results on a second checkout, detects altered fields or missing required work, and confirms that synthetic secret and private-payload markers in passing and failing runs never reach shared artifacts. Time and attempt identifiers may differ between genuine runs. Retain the original attempt and its outcome.

### TASK-005 — SDD delivery and archive verification

Depends on TASK-003 and TASK-004. Integrate the pure candidate-report verifier with selected private delivery and the archive guard. Keep ordinary pre-move validation available. At final submission, select every affected dossier from a trusted baseline and verify the report against independently observed repository and refs. Document the sequence from preliminary evidence to committed archive, final local run and pre-merge reassessment. Update the living architecture description and changelog to match the implemented behavior.

Complete when CHECK-004 demonstrates the sequence on a real Git fixture without changing the final head to store the report. A missing report, an active sibling dossier, a moved head, a moved target with unchanged merge base, or a missing independent result prevents readiness. After each ref change, fresh execution and reassessment can recover readiness when all requirements pass. Verify historical inventory, public CI and old-pin behavior independently of the new private live check.

### TASK-006 — Worked migration and supervised first use

Depends on TASK-002 through TASK-005. Add the worked CI-to-local migration to maintained guidance and align affected English, Portuguese and Spanish bootstrap, maintenance, validation and GitHub delivery instructions. Show both gate paths. A CI promise in Requirements reopens Gate 1. A change confined to the approved check context reopens Design, then Tasks. Preserve prior approvals and evidence, rerun checks bound to the revised plan and demonstrate rollback to the previous pin and configuration.

Complete when CHECK-005 observes one fresh bootstrap session and one fresh maintenance session within the approved 15-minute limit per session. Retain each attempt, compare the instructions with the observed results and have an independent reviewer inspect the generated workflows and replay the command. Include an unavailable reference environment and verify that required external evidence remains identifiable. Record gaps if a required observation is unavailable.

### TASK-007 — GitHub scheduling evidence

Depends on TASK-002 and the usable reference command from TASK-003. For CHECK-006, use authorized test repositories or equivalent existing rehearsal records. Compare effective workflow configuration and required checks with the actual standalone push, PR opening and PR update. Identify repository, event, refs, run attempts and job assignments, including optional reports. Keep evidence within its authorized audience.

Complete when the observations establish zero private validation jobs and one public full-suite execution for the same reviewed PR update, with required results visible to the reviewer. Missing access, an incomplete event history or queued jobs leave CHECK-006 unverified. Simulation in CHECK-001 covers event routing in isolation. It cannot close this task.

### TASK-008 — Package validation and acceptance evidence

Depends on TASK-001 through TASK-007. Run CHECK-007 with the trusted quality base. Collect current results for CHECK-001 through CHECK-006 from the preceding tasks and rerun affected checks if implementation, documentation, fixtures, configuration or known external inputs changed. Record the approved Tasks digest, before/after input snapshots, execution contexts, sanitized evidence references and individual assessments under the existing SDD contract.

Complete when current evidence covers all 15 acceptance scenarios and 21 retained regression obligations, all required checks pass and all required findings are resolved. Keep the closure active until these conditions and ordinary delivery validation pass. Archive preparation then uses the same branch and selected delivery guard; the public Harness PR's remote checks and eventual merge are observed at their respective delivery stages.

## Planning review

The developer approved Tasks R1 and authorized implementation in the issue #73 Codex chat.


## Progress

Implemented the visibility rule, local command, candidate evidence verifier, private live archive guard, public workflow overlay and migration guidance. The final supervised fixtures and full package checks passed. Authorized GitHub rehearsals established zero private Actions jobs and one public full suite per PR head. Both test PRs remain drafts.

## Validation evidence

The structured results bind the final checked inputs. The synthetic export and independent replay are recorded under `docs/validation/local-pre-pr-validation/`. The first provider snapshot and its observations are retained as superseded after an identifier-compatibility correction. The final package check used the normal Harness working directory and passed all 314 tests. The historical post-assessment records the gap before the live rehearsal. The supplemental fixture package diagnostics used a different working directory or an excluded temporary path.

The final archive checks used the portable Git tree. The earlier reports document the original working checkout. Fresh automated execution, supervised sessions, scheduling readback and package results are in [archive verification](../../../docs/validation/local-pre-pr-validation/archive-verification.json).
