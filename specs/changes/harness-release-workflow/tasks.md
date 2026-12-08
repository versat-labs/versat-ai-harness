---
sdd_version: 3
change: harness-release-workflow
tasks:
  - id: TASK-001
    description: Resolve the product and render its exact release transformation.
    requirements: [REQ-002, REQ-003, REQ-005]
    status: pending
  - id: TASK-002
    description: Preview releasable changes and prepare or resume a single release PR.
    requirements: [REQ-001, REQ-002, REQ-005]
    status: pending
  - id: TASK-003
    description: Classify routine release PRs through the existing public and local validation paths.
    requirements: [REQ-002, REQ-003, REQ-005]
    status: pending
  - id: TASK-004
    description: Bind private consumer releases to verified local candidate evidence.
    requirements: [REQ-003, REQ-004, REQ-005]
    status: pending
  - id: TASK-005
    description: Publish from the reviewed merge and recover from interrupted or concurrent attempts.
    requirements: [REQ-001, REQ-004, REQ-005]
    status: pending
  - id: TASK-006
    description: Deliver the release skill, consumer adoption guidance and feature announcement handoff.
    requirements: [REQ-001, REQ-002, REQ-005, REQ-006]
    status: pending
  - id: TASK-007
    description: Verify the complete mechanism against the approved scenarios and regression obligations.
    requirements: [REQ-001, REQ-002, REQ-003, REQ-004, REQ-005, REQ-006]
    status: pending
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
  plan_digest: null
  results: []
  assessments: []
  findings: []
closure: active
---

# Routine release implementation tasks

- [ ] TASK-001 — Implement the canonical Harness adapter and the opt-in consumer contract from ADR-0025. Resolve identity, visibility, branch, tag pattern, version sources and changelog from the reviewed base. Render the exact patch while preserving unrelated bytes and published notes. Cover a plain version file, JSON versions and supported npm lock mirrors. **Done when** CHECK-001 fixtures can render both products and reject inconsistent versions, ambiguous paths, unsupported setup and attempts to change provider-owned files.
- [ ] TASK-002 — Using TASK-001, implement the `preview` and `prepare` CLI operations. Reconcile merged PRs and Unreleased entries, explain the SemVer recommendation and show the candidate diff. Cover an explicit version, an uncertain compatibility decision, missing notes and the historical preparation-only entry. Create the release PR from an isolated checkout and reconcile concurrent attempts against the observed base. **Done when** a preview leaves Git and GitHub untouched, compatible repeat requests find the same PR, and a conflicting request or advanced base is reported before publication (CHECK-001 and CHECK-002).
- [ ] TASK-003 — Using TASK-001, apply the same transformation in quality and SDD validation. Document the narrow exemption in the index-resolved Standards and SDD process. Compare the entire candidate tree against the expected tree using the trusted base or verified provider. Exercise the local command, ready-PR merge tree and main-push baseline. **Done when** an exact rollover passes alongside the required suites, while a functional or mixed diff takes the governed path. Include an unrelated scalar in an otherwise allowed manifest, a changed prior changelog entry, a mode change and a stale baseline (CHECK-001 and CHECK-004).
- [ ] TASK-004 — Using TASK-001 and TASK-003, extend the private pre-PR wrapper, report schema and verifier with the approved release mode. Bind the sanitized report to the product, provider, contract, candidate head, target tip, merge base, computed delta and suite results. Preserve independent evidence requirements and v1 verification. **Done when** a private reference project can generate and verify a current report outside the tracked tree, stale evidence fails, and composing or updating the private release PR schedules zero validation jobs under the existing policy (CHECK-002).
- [ ] TASK-005 — With TASK-002 through TASK-004 available, implement `publish` and re-entry. Confirm final independent review, applicable checks or local evidence, and the merged tree on the product release branch. Create an annotated tag on the actual merge SHA, publish the dated notes and verify remote state. **Done when** disposable public and private products complete end to end, an interrupted attempt resumes after tagging, and a repeated completed release returns its URL. Exercise a lightweight or conflicting tag, conflicting notes, an unexpected draft, denied access, missing approval and concurrent creation. Compare earlier refs, consumer provider pins and upstream Harness refs before and after (CHECK-002).
- [ ] TASK-006 — Integrate the CLI from TASK-002 and TASK-005 with the packaged `project-release` skill and the optional post-merge offer. Add bootstrap and maintenance guidance, public and private examples, version-independent README links and English, Portuguese and Spanish usage instructions. Carry feature-specific audience, value, first action and availability from existing PRs or guides into the preview. **Done when** CHECK-003 demonstrates on-demand, defer and resume flows, two features with different audiences, a maintenance release, a legacy feature and a staged rollout. Show that restricted material stays out of public notes and an optional channel draft stays unsent. Verify skill discovery after package copy under CHECK-004.
- [ ] TASK-007 — Once TASK-001 through TASK-006 are complete, run CHECK-001 through CHECK-004 as specified in the approved design. Capture each declared input digest before and after its check. Record the candidate revision, environment, actual results and durable evidence under `docs/validation/harness-release-workflow/`. Distinguish disposable GitHub fixture observations from real service observations. **Done when** all 20 acceptance scenarios and 13 retained obligations have current individual assessments, findings are resolved, and the full repository suite passes on the functional candidate.

## Delivery

After the seven tasks meet their criteria, validate selected delivery, move the unique dossier into `specs/archive/harness-release-workflow/` and run selected delivery with `--require-archive`. Validate the final tree against the actual PR base before submitting the implementation for independent review. A future release of the Harness and adoption by live consumer repositories are separate operations.
