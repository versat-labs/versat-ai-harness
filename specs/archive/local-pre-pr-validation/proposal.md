---
sdd_version: 3
change: local-pre-pr-validation
status: accepted
owner: Versat
summary: Use repository visibility to apply local-only pre-PR validation to private consumers and support hosted validation for public consumers.
risk: high
impact:
  state: assessed
  summary: Replace the unconditional CI execution requirement with mandatory local execution for private consumers adopting this release. Keep required coverage, hosted-mode regressions, external authority, exact-version adoption and archive controls.
  items:
    - source:
        change: automated-test-execution
        requirement: REQ-005
        scenarios: [1, 2]
        requirements_digest: 63fc678f2c350f828a5ce5e2e3e077f60e3d51d1cbd4d57c04fe5ad4665755a5
      current_contract:
        path: docs/guides/project-validation.md
        locator: '## CI and rollback'
        digest: 823a9f7917be1ae6840903e205c6f4e76ba85a181bdce120a01b272db722ee09
      effect: preserve
      targets: [REQ-001, REQ-004]
      reason: Retain failing-regression reporting in hosted mode and the phase-sensitive Harness archive guard.
    - source:
        change: automated-test-execution
        requirement: REQ-005
        scenarios: [3]
        requirements_digest: 63fc678f2c350f828a5ce5e2e3e077f60e3d51d1cbd4d57c04fe5ad4665755a5
      current_contract:
        path: standards/core/testing.md
        locator: '# Testing Standard'
        digest: 64cb9352084ba2023883f2ef2c91aa42378b73f40547dc78b5aa9ef2fee08a07
      effect: supersede
      targets: [REQ-002, REQ-004]
      reason: Replace the CI-only clause for eligible automated suites while still requiring separate verified supervised results.
    - source:
        change: automated-test-execution
        requirement: REQ-003
        scenarios: [1, 2, 3, 4]
        requirements_digest: 63fc678f2c350f828a5ce5e2e3e077f60e3d51d1cbd4d57c04fe5ad4665755a5
      current_contract:
        path: standards/core/testing.md
        locator: '# Testing Standard'
        digest: 64cb9352084ba2023883f2ef2c91aa42378b73f40547dc78b5aa9ef2fee08a07
      effect: extend
      targets: [REQ-002, REQ-004]
      reason: Enforce full-suite scope under the applicable repository policy and preserve explicit execution, failure retention and limits on targeted runs.
    - source:
        change: automated-test-execution
        requirement: REQ-004
        scenarios: [1, 2, 3, 4]
        requirements_digest: 63fc678f2c350f828a5ce5e2e3e077f60e3d51d1cbd4d57c04fe5ad4665755a5
      current_contract:
        path: sdd/metadata.md
        locator: '## Validation evidence'
        digest: 788c3a0ae8ac265a66546d3dddbf35e2c0c81bfa932940f3e5eae34990a0a064
      effect: extend
      targets: [REQ-003, REQ-004]
      reason: Bind existing execution observations and snapshots to the review candidate and retain their meaning after archive preparation.
    - source:
        change: automated-test-execution
        requirement: REQ-007
        scenarios: [1, 2, 3]
        requirements_digest: 63fc678f2c350f828a5ce5e2e3e077f60e3d51d1cbd4d57c04fe5ad4665755a5
      current_contract:
        path: docs/guides/project-validation.md
        locator: '## Prerequisites and adoption'
        digest: 823a9f7917be1ae6840903e205c6f4e76ba85a181bdce120a01b272db722ee09
      effect: extend
      targets: [REQ-001, REQ-002, REQ-005]
      reason: Extend the existing versioned setup, rollback and first-use examples with execution determined by repository visibility.
    - source:
        change: sdd-acceptance-regression
        requirement: REQ-005
        scenarios: [3]
        requirements_digest: 9da4509621ec9914ecd5f78b6334b6512bf85822fdde33e829ccddc7e3dd9cbe
      current_contract:
        path: standards/core/testing.md
        locator: '# Testing Standard'
        digest: 64cb9352084ba2023883f2ef2c91aa42378b73f40547dc78b5aa9ef2fee08a07
      effect: supersede
      targets: [REQ-002, REQ-004]
      reason: Keep the complete reviewed regression selection and require private projects to execute project suites locally.
    - source:
        change: coding-standards
        requirement: REQ-003
        scenarios: [1, 2, 3, 4]
        requirements_digest: 1c77bcc4510738b9f23f37ee1a33268e3bdc220db3f83b2f88474d5d8b998bbc
      current_contract:
        path: docs/guides/project-validation.md
        locator: '## CI and rollback'
        digest: 823a9f7917be1ae6840903e205c6f4e76ba85a181bdce120a01b272db722ee09
      effect: extend
      targets: [REQ-001, REQ-002, REQ-004]
      reason: Preserve actionable quality failures, required regressions and existing hosted Harness behavior while adding local consumer execution.
    - source:
        change: coding-standards
        requirement: REQ-004
        scenarios: [3]
        requirements_digest: 1c77bcc4510738b9f23f37ee1a33268e3bdc220db3f83b2f88474d5d8b998bbc
      current_contract:
        path: docs/guides/project-validation.md
        locator: '## CI and rollback'
        digest: 823a9f7917be1ae6840903e205c6f4e76ba85a181bdce120a01b272db722ee09
      effect: supersede
      targets: [REQ-001, REQ-002]
      reason: Replace unconditional full CI for an adopting project with full execution under the policy for its visibility.
    - source:
        change: trilingual-user-facing-content
        requirement: REQ-004
        scenarios: [1, 2]
        requirements_digest: b640c12c97b72496eb53b57a6a5639961015fd52d69c120ae2d54a94cdf21a21
      current_contract:
        path: docs/guides/project-validation.md
        locator: '## CI and rollback'
        digest: 823a9f7917be1ae6840903e205c6f4e76ba85a181bdce120a01b272db722ee09
      effect: extend
      targets: [REQ-001, REQ-002]
      reason: Retain hosted translation feedback and matching local results while carrying applicable translation checks into the private pre-PR run.
    - source:
        change: consolidate-sdd-workflow
        requirement: REQ-003
        scenarios: [1, 2]
        requirements_digest: 04a4f00939eeabdabe21e739a419f80f29ca80aa7801c6b6c03d43ace415694a
      current_contract:
        path: sdd/process.md
        locator: '## Documentary archive and delivery'
        digest: 488b63b3ad26e4779db69d4b6ea9bd28b629936f58ccb42493cdaa99c940ccdb
      effect: preserve
      targets: [REQ-004]
      reason: Prepare the archive only with current evidence and reserve merge confirmation for an observed merge.
review:
  revision: 2
  state: approved
  blockers: []
  upstream: {}
  approval:
    source: "Developer reply to the Gate 1 R2 approval request in the issue #73 Codex chat"
    quote: "Aprovo a R2. Pode avançar para o Design."
    revision: 2
    digest: 19c4038b3f1cac23f73966360393c5a981209719423e0458224e5a432bf5b1c2
---

# Proposal

## Problem and outcome

A private consumer can run its entire suite on a reference machine and still be unable to deliver under Harness 0.5.0. The Testing Standard requires CI for automated suites. The supplied Python consumer workflow schedules a hosted job on branch pushes and PR events, so a push to a branch with an open PR can schedule the suite twice. The issue describes macOS as the costly consumer configuration. The shipped example uses Ubuntu.

During bootstrap and maintenance, the agent uses the repository visibility to determine where project validation runs. For a private repository it configures only the local reference command and skips any runner preference question. A public repository can continue using its GitHub Actions workflow. The reviewer can see which commits, inputs and environment were tested, reproduce the checks and reassess readiness if either side of the PR moves.

## Scope and readers

- Owners and maintainers need a reviewed bootstrap or maintenance path, including conflicts with existing jobs, branch protections and optional reporting. Adapt the composable validation assets and the project validation guide.
- Developers and reviewers need one full pre-PR command, a shareable report and an end-to-end example covering archive preparation, stale inputs and recovery. Update the validation and evaluations, GitHub delivery and affected bootstrap/maintenance user guides together with their Portuguese and Spanish versions.
- Harness maintainers need consistent execution semantics in the index-resolved Testing Standard, SDD planning and delivery procedures, metadata guidance, validators and examples. Review the execution, quality and translation decisions (ADRs 0015, 0017 and 0022) in Design for affected guarantees. Preserve the boundary between explicit execution and read-only assessment.

## Current contract and risks

The optional Python wrapper already verifies an exact provider, runs quality checks and executes configured suites. The executor distinguishes targeted from full runs. SDD checks the observed execution context against the approved Design and compares input snapshots. The existing local exception addresses supervised Skill evaluations. It does not cover required automated suites. The current pre-PR archive guard also has a separate role from quality comparison against a Git merge base.

Relevant maintained checks include `tests/execution/test_consumer.py` (provider and adoption), `test_runner.py` (execution and counts), `test_ci.py` (hosted suites and archive guards), `test_sdd_evidence.py` (scope, origin and freshness), and the SDD, quality and localization tests under `tests/validators/`. The proposed requirements extend these contracts to a moving PR base and a shareable private reference run. The current package tests establish neither the new operating mode nor the absence of hosted jobs.

A local report can be edited, contain sensitive output or describe a superseded candidate. A provider pin and input hashes support replay, but cannot attest who ran a check or grant a GitHub status. A repository with an incompatible required service check remains blocked until that requirement is met or its owner reconciles it through the existing governance process. The evidence transport must let reviewers identify the final candidate even when recording evidence or preparing the archive changes the branch head.

## Exclusions and assumptions

This proposal concerns consumers that explicitly adopt the new policy. Hosted validation remains supported for public projects. Changing billing, provisioning a runner fleet, editing live repository protections, publishing a release and migrating individual consumers are outside this change. The owner reviews the reference environment and any migration of existing workflows or protections. If that environment is unavailable, the private validation remains pending until it can run locally. Exact storage, command syntax and revision binding are Design decisions.

## Work tracking and Gate 1

[GitHub issue #73](https://github.com/versat-labs/versat-ai-harness/issues/73) tracks this change. No Shortcut Story was supplied. The source baseline is Harness 0.5.0 at `447aea4`. The repository contains no earlier active or archived dossier for this issue.

Gate 1 accepts the five requirements when the private and hosted outcomes, evidence and trust boundaries, recovery, and active-change migration are suitable for Design.

## Planning review

R1 proposed an owner-selected mode. During Gate 1 review the developer requested local-only validation for private repositories without a preference prompt. The developer approved Proposal and Requirements R2 in the issue #73 Codex chat and authorized Design.
