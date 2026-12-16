---
sdd_version: 3
change: harness-release-workflow
tasks:
  - id: TASK-001
    description: Resolve the product and render its exact release transformation.
    requirements: [REQ-002, REQ-003, REQ-005]
    status: completed
  - id: TASK-002
    description: Preview releasable changes and prepare or resume a single release PR.
    requirements: [REQ-001, REQ-002, REQ-005]
    status: completed
  - id: TASK-003
    description: Classify routine release PRs through the existing public and local validation paths.
    requirements: [REQ-002, REQ-003, REQ-005]
    status: completed
  - id: TASK-004
    description: Bind private consumer releases to verified local candidate evidence.
    requirements: [REQ-003, REQ-004, REQ-005]
    status: completed
  - id: TASK-005
    description: Publish from the reviewed merge and recover from interrupted or concurrent attempts.
    requirements: [REQ-001, REQ-004, REQ-005]
    status: completed
  - id: TASK-006
    description: Deliver the release skill, consumer adoption guidance and feature announcement handoff.
    requirements: [REQ-001, REQ-002, REQ-005, REQ-006]
    status: completed
  - id: TASK-007
    description: Verify the complete mechanism against the approved scenarios and regression obligations.
    requirements: [REQ-001, REQ-002, REQ-003, REQ-004, REQ-005, REQ-006]
    status: completed
review:
  revision: 1
  state: approved
  blockers: []
  upstream:
    proposal: 1937556b005e494789373d6e8bd3f2d154e03ff2461b5a402adda83d0c3e0bf9
    design: 0d4d849a2f6f3f1e22c9794a7f44f8936b583bbf9dd40889224feac3d445ab4b
  approval:
    source: Developer reply after presentation of Tasks R1 in the release mechanism chat.
    quote: "Aprovo a revisão 1 das tarefas. Pode iniciar a implementação do mecanismo de release do Harness e dos projetos consumidores conforme o plano."
    revision: 1
    digest: f482d80f2f94e94c7fce065f0930fac8479a82a30258d7fe7ce8b0e4db6be6c8
validation:
  plan_digest: f482d80f2f94e94c7fce065f0930fac8479a82a30258d7fe7ce8b0e4db6be6c8
  results:
  - check: CHECK-001
    result: pass
    evidence: docs/validation/harness-release-workflow/suite.md
    revision: a2dc9da8816a37588c5792c0661ec4217d970d2b
    input_digest_before: aa485a3170a1ab9daa25f6a01f304daf11a3998a4267c0396e52c5bd97f00b4d
    input_digest_after: aa485a3170a1ab9daa25f6a01f304daf11a3998a4267c0396e52c5bd97f00b4d
    context:
      execution: local
      environment: Darwin arm64, Python 3.11.4, pinned validation dependencies and disposable Git fixtures
      observed: true
  - check: CHECK-002
    result: pass
    evidence: docs/validation/harness-release-workflow/suite.md
    revision: a2dc9da8816a37588c5792c0661ec4217d970d2b
    input_digest_before: 945217400c18faf57620d754c2a355d26667b084e7ce936bcf1fda93810c0e67
    input_digest_after: 945217400c18faf57620d754c2a355d26667b084e7ce936bcf1fda93810c0e67
    context:
      execution: local
      environment: Darwin arm64, Python 3.11.4, pinned validation dependencies and disposable Git fixtures
      observed: true
  - check: CHECK-003
    result: pass
    evidence: docs/validation/harness-release-workflow/skills.md
    revision: a2dc9da8816a37588c5792c0661ec4217d970d2b
    input_digest_before: ea91963f3b385b5f21c8965def718296e3d03ff5a8cc09cd4a8a5ba62388fa9c
    input_digest_after: ea91963f3b385b5f21c8965def718296e3d03ff5a8cc09cd4a8a5ba62388fa9c
    context:
      execution: local
      environment: Darwin arm64, Python 3.11.4, pinned validation dependencies and disposable Git fixtures
      observed: true
  - check: CHECK-004
    result: pass
    evidence: docs/validation/harness-release-workflow/suite.md
    revision: a2dc9da8816a37588c5792c0661ec4217d970d2b
    input_digest_before: 4ce7f8cc9ce58b0dd4fa134b06ce485b78434b7e10e242dd74e058d4e96dfa94
    input_digest_after: 4ce7f8cc9ce58b0dd4fa134b06ce485b78434b7e10e242dd74e058d4e96dfa94
    context:
      execution: local
      environment: Darwin arm64, Python 3.11.4, pinned validation dependencies and disposable Git fixtures
      observed: true
  assessments:
  - obligation:
      local:
        requirement: REQ-001
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    - CHECK-003
    evidence: docs/validation/harness-release-workflow/skills.md
    explanation: The on-demand previews include baseline tag, target commit, merged work, open PR and explained
      version.
  - obligation:
      local:
        requirement: REQ-001
        scenario: 2
    result: pass
    checks:
    - CHECK-003
    evidence: docs/validation/harness-release-workflow/skills.md
    explanation: The Portuguese dialogue records one post-merge offer, a deferral and a later separate request.
  - obligation:
      local:
        requirement: REQ-001
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    - CHECK-002
    evidence: docs/validation/harness-release-workflow/suite.md
    explanation: The prior-tag fixture produced an empty range. Repeated preparation and the simulated create
      race reused one head.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/harness-release-workflow/suite.md
    explanation: The CLI showed a dated diff before preparation and rejected invalid, conflicting and regressive
      versions.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 2
    result: pass
    checks:
    - CHECK-001
    - CHECK-003
    evidence: docs/validation/harness-release-workflow/skills.md
    explanation: The Harness adapter updated all eight paths, retained history and removed only the recognized
      earlier preparation entry. The three localized guides link to releases.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    - CHECK-003
    evidence: docs/validation/harness-release-workflow/skills.md
    explanation: The tests inventoried Shortcut and arbitrary subjects. The read-only probes surfaced uncertain
      compatibility and missing notes. Maintenance and feature previews selected patch and minor.
  - obligation:
      local:
        requirement: REQ-003
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    - CHECK-002
    - CHECK-004
    evidence: docs/validation/harness-release-workflow/suite.md
    explanation: Quality and SDD checked the exact tree through merge and push contexts. The private wrapper and
      full package suites executed.
  - obligation:
      local:
        requirement: REQ-003
        scenario: 2
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/harness-release-workflow/suite.md
    explanation: Classifier mutations changed a scalar, history, mode and unrelated file. The mixed candidate
      failed both quality and archive selection.
  - obligation:
      local:
        requirement: REQ-003
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    - CHECK-002
    evidence: docs/validation/harness-release-workflow/suite.md
    explanation: The stale-base probe stopped a repeated prepare and preserved the existing remote head. Private
      v1 and v2 report freshness tests ran.
  - obligation:
      local:
        requirement: REQ-004
        scenario: 1
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/harness-release-workflow/suite.md
    explanation: The fixture withheld approval and failed a required status before allowing publication from the
      verified merge.
  - obligation:
      local:
        requirement: REQ-004
        scenario: 2
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/harness-release-workflow/suite.md
    explanation: Write denial after tagging preserved the exact annotated tag. Replay, lightweight tag, draft
      and differing release notes were exercised.
  - obligation:
      local:
        requirement: REQ-004
        scenario: 3
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/harness-release-workflow/suite.md
    explanation: Both product tests verified the returned merge, tag state, visibility, notes and URL after a
      subsequent main commit. Client installation remains separately observed.
  - obligation:
      local:
        requirement: REQ-005
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    - CHECK-003
    evidence: docs/validation/harness-release-workflow/skills.md
    explanation: The opted-in example preview resolved billing, its release branch and tag convention and proposed
      only its declared product changes.
  - obligation:
      local:
        requirement: REQ-005
        scenario: 2
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/harness-release-workflow/suite.md
    explanation: The public CLI test published the distinct billing version to its disposable remote and retained
      source and lock identity.
  - obligation:
      local:
        requirement: REQ-005
        scenario: 3
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/harness-release-workflow/suite.md
    explanation: Private preparation required local validation before opening its PR. The reviewer verified the
      sanitized report and referenced its digest. Visibility composition retained local-only execution.
  - obligation:
      local:
        requirement: REQ-005
        scenario: 4
    result: pass
    checks:
    - CHECK-001
    - CHECK-002
    - CHECK-003
    evidence: docs/validation/harness-release-workflow/skills.md
    explanation: The contract tests rejected reserved paths and incompatible declarations. Bootstrap and maintenance
      route adoption and rollback through review.
  - obligation:
      local:
        requirement: REQ-006
        scenario: 1
    result: pass
    checks:
    - CHECK-003
    evidence: docs/validation/harness-release-workflow/skills.md
    explanation: The billing guide and native preview distinguished customer and finance-operator actions, availability
      and channels for both included features.
  - obligation:
      local:
        requirement: REQ-006
        scenario: 2
    result: pass
    checks:
    - CHECK-003
    evidence: docs/validation/harness-release-workflow/skills.md
    explanation: The independent maintenance preview proposed only the compatible fix. The operator deferred legacy
      search while preserving its technical note.
  - obligation:
      local:
        requirement: REQ-006
        scenario: 3
    result: pass
    checks:
    - CHECK-003
    evidence: docs/validation/harness-release-workflow/skills.md
    explanation: The approved notes carried the pilot flag condition. The local draft recorded availability and
      its channel. Service and product refs were unchanged after preview.
  - obligation:
      local:
        requirement: REQ-006
        scenario: 4
    result: pass
    checks:
    - CHECK-003
    - CHECK-004
    evidence: docs/validation/harness-release-workflow/skills.md
    explanation: Maintained EN/PT/ES guides give both product examples and assign planning and onboarding to issue
      24. No external sending operation was introduced.
  - obligation:
      regression:
        impact: 1
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/harness-release-workflow/suite.md
    explanation: Checked the three manifests, both catalogs, VERSION and the template lock using the built-in
      adapter.
  - obligation:
      regression:
        impact: 1
        scenario: 2
    result: pass
    checks:
    - CHECK-003
    evidence: docs/validation/harness-release-workflow/skills.md
    explanation: Inspected the dated Harness notes and maintained instructions in English, Portuguese and Spanish.
  - obligation:
      regression:
        impact: 1
        scenario: 3
    result: pass
    checks:
    - CHECK-004
    evidence: docs/validation/harness-release-workflow/suite.md
    explanation: Full package discovery included the retained catalog and plugin validator tests.
  - obligation:
      regression:
        impact: 2
        scenario: 1
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/harness-release-workflow/suite.md
    explanation: The disposable service read back the annotated tag, merge commit and merged release notes.
  - obligation:
      regression:
        impact: 2
        scenario: 2
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/harness-release-workflow/suite.md
    explanation: Collision and interrupted-publication tests preserved earlier refs and recovered the intended
      tag.
  - obligation:
      regression:
        impact: 2
        scenario: 3
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/harness-release-workflow/suite.md
    explanation: Publication returned observed remote coordinates in the fixture. Installation, deployment and
      live service status were recorded separately.
  - obligation:
      regression:
        impact: 3
        scenario: 0
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/harness-release-workflow/suite.md
    explanation: The actual SDD entry point accepted the exact release and required an affected dossier for a
      mixed candidate.
  - obligation:
      regression:
        impact: 4
        scenario: 1
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/harness-release-workflow/suite.md
    explanation: The private product produced and verified its local report with the original reference environment
      and required suite counts.
  - obligation:
      regression:
        impact: 4
        scenario: 2
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/harness-release-workflow/suite.md
    explanation: Existing public visibility and CI trigger tests ran together with the new PR and push context
      tests.
  - obligation:
      regression:
        impact: 4
        scenario: 3
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/harness-release-workflow/suite.md
    explanation: The existing consumer adoption and rollback suite preserved custom validation alongside the opt-in
      release configuration.
  - obligation:
      regression:
        impact: 5
        scenario: 1
    result: pass
    checks:
    - CHECK-003
    evidence: docs/validation/harness-release-workflow/skills.md
    explanation: The feature-level guide and observed preview identified audience, value and first action separately.
  - obligation:
      regression:
        impact: 5
        scenario: 2
    result: pass
    checks:
    - CHECK-003
    evidence: docs/validation/harness-release-workflow/skills.md
    explanation: Reviewed the guide, channel draft and release notes against the staged availability in the fixtures.
  - obligation:
      regression:
        impact: 5
        scenario: 3
    result: pass
    checks:
    - CHECK-003
    evidence: docs/validation/harness-release-workflow/skills.md
    explanation: The maintenance-only case completed preview with its diagnostic correction and no announcement
      record.
  findings: []
closure: prepared
---

# Routine release implementation tasks

- [x] TASK-001 — Implement the canonical Harness adapter and the opt-in consumer contract from ADR-0025. Resolve identity, visibility, branch, tag pattern, version sources and changelog from the reviewed base. Render the exact patch while preserving unrelated bytes and published notes. Cover a plain version file, JSON versions and supported npm lock mirrors. **Done when** CHECK-001 fixtures can render both products and reject inconsistent versions, ambiguous paths, unsupported setup and attempts to change provider-owned files.
- [x] TASK-002 — Using TASK-001, implement the `preview` and `prepare` CLI operations. Reconcile merged PRs and Unreleased entries, explain the SemVer recommendation and show the candidate diff. Cover an explicit version, an uncertain compatibility decision, missing notes and the historical preparation-only entry. Create the release PR from an isolated checkout and reconcile concurrent attempts against the observed base. **Done when** a preview leaves Git and GitHub untouched, compatible repeat requests find the same PR, and a conflicting request or advanced base is reported before publication (CHECK-001 and CHECK-002).
- [x] TASK-003 — Using TASK-001, apply the same transformation in quality and SDD validation. Document the narrow exemption in the index-resolved Standards and SDD process. Compare the entire candidate tree against the expected tree using the trusted base or verified provider. Exercise the local command, ready-PR merge tree and main-push baseline. **Done when** an exact rollover passes alongside the required suites, while a functional or mixed diff takes the governed path. Include an unrelated scalar in an otherwise allowed manifest, a changed prior changelog entry, a mode change and a stale baseline (CHECK-001 and CHECK-004).
- [x] TASK-004 — Using TASK-001 and TASK-003, extend the private pre-PR wrapper, report schema and verifier with the approved release mode. Bind the sanitized report to the product, provider, contract, candidate head, target tip, merge base, computed delta and suite results. Preserve independent evidence requirements and v1 verification. **Done when** a private reference project can generate and verify a current report outside the tracked tree, stale evidence fails, and composing or updating the private release PR schedules zero validation jobs under the existing policy (CHECK-002).
- [x] TASK-005 — With TASK-002 through TASK-004 available, implement `publish` and re-entry. Confirm final independent review, applicable checks or local evidence, and the merged tree on the product release branch. Create an annotated tag on the actual merge SHA, publish the dated notes and verify remote state. **Done when** disposable public and private products complete end to end, an interrupted attempt resumes after tagging, and a repeated completed release returns its URL. Exercise a lightweight or conflicting tag, conflicting notes, an unexpected draft, denied access, missing approval and concurrent creation. Compare earlier refs, consumer provider pins and upstream Harness refs before and after (CHECK-002).
- [x] TASK-006 — Integrate the CLI from TASK-002 and TASK-005 with the packaged `project-release` skill and the optional post-merge offer. Add bootstrap and maintenance guidance, public and private examples, version-independent README links and English, Portuguese and Spanish usage instructions. Carry feature-specific audience, value, first action and availability from existing PRs or guides into the preview. **Done when** CHECK-003 demonstrates on-demand, defer and resume flows, two features with different audiences, a maintenance release, a legacy feature and a staged rollout. Show that restricted material stays out of public notes and an optional channel draft stays unsent. Verify skill discovery after package copy under CHECK-004.
- [x] TASK-007 — Once TASK-001 through TASK-006 are complete, run CHECK-001 through CHECK-004 as specified in the approved design. Capture each declared input digest before and after its check. Record the candidate revision, environment, actual results and durable evidence under `docs/validation/harness-release-workflow/`. Distinguish disposable GitHub fixture observations from real service observations. **Done when** all 20 acceptance scenarios and 13 retained obligations have current individual assessments, findings are resolved, and the full repository suite passes on the functional candidate.

## Delivery

After the seven tasks meet their criteria, validate selected delivery, move the unique dossier into `specs/archive/harness-release-workflow/` and run selected delivery with `--require-archive`. Validate the final tree against the actual PR base before submitting the implementation for independent review. A future release of the Harness and adoption by live consumer repositories are separate operations.
