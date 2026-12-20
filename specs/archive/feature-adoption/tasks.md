---
sdd_version: 3
change: feature-adoption
tasks:
  - id: TASK-001
    description: Define proportional feature guidance and announcement eligibility in the existing Documentation Standard.
    requirements: [REQ-001, REQ-002, REQ-003, REQ-007, REQ-008]
    status: completed
  - id: TASK-002
    description: Carry feature discovery, first use and conditional communication work through the existing SDD stages.
    requirements: [REQ-001, REQ-002, REQ-003, REQ-007, REQ-008, REQ-009]
    status: completed
  - id: TASK-003
    description: Capture independent CMS and mailing list decisions during bootstrap and reviewed maintenance.
    requirements: [REQ-004, REQ-008, REQ-009]
    status: completed
  - id: TASK-004
    description: Document and exercise reproducible version notes and the free GitHub release subscription route.
    requirements: [REQ-005, REQ-006, REQ-008]
    status: completed
  - id: TASK-005
    description: Prepare audience-specific announcement examples and the production handoff in release guidance.
    requirements: [REQ-001, REQ-004, REQ-005, REQ-006, REQ-007, REQ-008, REQ-009]
    status: completed
  - id: TASK-006
    description: Extend maintained release tests for Markdown extraction, exact release contents and private drafts.
    requirements: [REQ-005, REQ-006]
    status: completed
  - id: TASK-007
    description: Prepare seven reproducible synthetic Skill scenarios and independent verification inputs.
    requirements: [REQ-001, REQ-002, REQ-003, REQ-004, REQ-005, REQ-006, REQ-007, REQ-008, REQ-009]
    status: completed
  - id: TASK-008
    description: Execute the six approved checks and assess every acceptance and retained regression obligation.
    requirements: [REQ-001, REQ-002, REQ-003, REQ-004, REQ-005, REQ-006, REQ-007, REQ-008, REQ-009]
    status: completed
review:
  revision: 1
  state: approved
  blockers: []
  upstream:
    proposal: 4dbbe4577d48cee7f9a00e5cd3564434505e8973af7b84be255118b50bb584eb
    design: bc7de10cd31adeed7c115e0a9d17c91a2e71545c12a92c729a659ece4b3f7980
  approval:
    source: "Developer reply to the combined Tasks R1 approval and implementation request for feature-adoption in this Codex conversation on 2026-12-19"
    quote: "Sim"
    revision: 1
    digest: de985425040695bb3df9e6937ed868732fcdd02e69b4501dd13de604771dd566
validation:
  plan_digest: de985425040695bb3df9e6937ed868732fcdd02e69b4501dd13de604771dd566
  results:
    - check: CHECK-001
      result: pass
      evidence: docs/validation/feature-adoption/full.txt
      revision: "Working tree input snapshot b458db53ddee99c626f3f7243446a54e85822dc476e888ea0a76a48a9dda9379"
      input_digest_before: b458db53ddee99c626f3f7243446a54e85822dc476e888ea0a76a48a9dda9379
      input_digest_after: b458db53ddee99c626f3f7243446a54e85822dc476e888ea0a76a48a9dda9379
      context:
        execution: local
        environment: "Darwin arm64, Python 3.11.4, isolated Git comparison against ceb4934, GitHub advisory cache"
        observed: true
    - check: CHECK-002
      result: pass
      evidence: docs/validation/feature-adoption/focused.log.txt
      revision: "Working tree input snapshot b458db53ddee99c626f3f7243446a54e85822dc476e888ea0a76a48a9dda9379"
      input_digest_before: b458db53ddee99c626f3f7243446a54e85822dc476e888ea0a76a48a9dda9379
      input_digest_after: b458db53ddee99c626f3f7243446a54e85822dc476e888ea0a76a48a9dda9379
      context:
        execution: local
        environment: "Darwin arm64, Python 3.11.4, offline GitHub fixture and disposable repositories"
        observed: true
    - check: CHECK-003
      result: pass
      evidence: docs/validation/feature-adoption/review.md
      revision: "Working tree input snapshot b458db53ddee99c626f3f7243446a54e85822dc476e888ea0a76a48a9dda9379"
      input_digest_before: b458db53ddee99c626f3f7243446a54e85822dc476e888ea0a76a48a9dda9379
      input_digest_after: b458db53ddee99c626f3f7243446a54e85822dc476e888ea0a76a48a9dda9379
      context:
        execution: local
        environment: "Darwin arm64, Python 3.11.4, supervised consumer planning A-C"
        observed: true
    - check: CHECK-004
      result: pass
      evidence: docs/validation/feature-adoption/review.md
      revision: "Working tree input snapshot b458db53ddee99c626f3f7243446a54e85822dc476e888ea0a76a48a9dda9379"
      input_digest_before: b458db53ddee99c626f3f7243446a54e85822dc476e888ea0a76a48a9dda9379
      input_digest_after: b458db53ddee99c626f3f7243446a54e85822dc476e888ea0a76a48a9dda9379
      context:
        execution: local
        environment: "Darwin arm64, Python 3.11.4, supervised project discovery and maintenance D-E"
        observed: true
    - check: CHECK-005
      result: pass
      evidence: docs/validation/feature-adoption/review.md
      revision: "Working tree input snapshot b458db53ddee99c626f3f7243446a54e85822dc476e888ea0a76a48a9dda9379"
      input_digest_before: b458db53ddee99c626f3f7243446a54e85822dc476e888ea0a76a48a9dda9379
      input_digest_after: b458db53ddee99c626f3f7243446a54e85822dc476e888ea0a76a48a9dda9379
      context:
        execution: local
        environment: "Darwin arm64, Python 3.11.4, supervised release preview F-G with simulated GitHub"
        observed: true
    - check: CHECK-006
      result: pass
      evidence: docs/validation/feature-adoption/reader-review.md
      revision: "Working tree input snapshot b458db53ddee99c626f3f7243446a54e85822dc476e888ea0a76a48a9dda9379"
      input_digest_before: b458db53ddee99c626f3f7243446a54e85822dc476e888ea0a76a48a9dda9379
      input_digest_after: b458db53ddee99c626f3f7243446a54e85822dc476e888ea0a76a48a9dda9379
      context:
        execution: local
        environment: "Darwin arm64, Python 3.11.4, EN/PT/ES guide walkthrough, synthetic reader trees and GitHub documentation"
        observed: true
  assessments:
    - obligation: {"local": {"requirement": "REQ-001", "scenario": 1}}
      result: pass
      checks: [CHECK-003, CHECK-005, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "A linked monthly reporting, the empty state, setup recovery, saved search and observable reuse to the operator guide and Operations handoff."
    - obligation: {"local": {"requirement": "REQ-001", "scenario": 2}}
      result: pass
      checks: [CHECK-003, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "A placed a discoverable export link at the former location, retained Help and specified failure recovery and renewed scope confirmation."
    - obligation: {"local": {"requirement": "REQ-001", "scenario": 3}}
      result: pass
      checks: [CHECK-003, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "Proportionate guidance is explicit for clear CLI and internal-only work. C preserves the quickstart and omits unnecessary guidance."
    - obligation: {"local": {"requirement": "REQ-002", "scenario": 1}}
      result: pass
      checks: [CHECK-003, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "A used actionable setup and save states with independent navigation and no tour."
    - obligation: {"local": {"requirement": "REQ-002", "scenario": 2}}
      result: pass
      checks: [CHECK-003, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "A specified a per-operator introduction and repeat access through help without repeated prompting."
    - obligation: {"local": {"requirement": "REQ-002", "scenario": 3}}
      result: pass
      checks: [CHECK-003, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "A repeated scope before each export, identified success only after completion and allowed retry."
    - obligation: {"local": {"requirement": "REQ-002", "scenario": 4}}
      result: pass
      checks: [CHECK-003, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "A kept the required date format visible and included keyboard, pointer, touch, Escape, focus return and reopening."
    - obligation: {"local": {"requirement": "REQ-002", "scenario": 5}}
      result: pass
      checks: [CHECK-003, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "A restricted the outage banner to affected operators and removed it on recovery. Routine changes get no banner."
    - obligation: {"local": {"requirement": "REQ-003", "scenario": 1}}
      result: pass
      checks: [CHECK-003, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "A planned one automatic checklist with skip and direct action links."
    - obligation: {"local": {"requirement": "REQ-003", "scenario": 2}}
      result: pass
      checks: [CHECK-003, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "A isolated progress and visibility by user and restored progress after hiding and sign-in."
    - obligation: {"local": {"requirement": "REQ-003", "scenario": 3}}
      result: pass
      checks: [CHECK-003, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "A preserved hiding for new items. C and the trilingual example cover a CLI without a Home checklist."
    - obligation: {"local": {"requirement": "REQ-004", "scenario": 1}}
      result: pass
      checks: [CHECK-004, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "The discovery draft separates both rows, audience and owners and reuses the supplied CMS procedure."
    - obligation: {"local": {"requirement": "REQ-004", "scenario": 2}}
      result: pass
      checks: [CHECK-004, CHECK-005]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "Support must confirm unresolved mailing. The confirmed no-CMS alternative alone calls for Markdown."
    - obligation: {"local": {"requirement": "REQ-004", "scenario": 3}}
      result: pass
      checks: [CHECK-004, CHECK-005]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "Maintenance proposes a reviewable update against the existing record. The lock and actual project stay unchanged."
    - obligation: {"local": {"requirement": "REQ-005", "scenario": 1}}
      result: pass
      checks: [CHECK-001, CHECK-002, CHECK-005]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "Source bullets and atypical subjects were checked through preview and the quality suite. The release guide routes omissions through review."
    - obligation: {"local": {"requirement": "REQ-005", "scenario": 2}}
      result: pass
      checks: [CHECK-005, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "The preview and publication examples preserve impact, actionable links and rollout conditions with private attribution outside the public notes."
    - obligation: {"local": {"requirement": "REQ-005", "scenario": 3}}
      result: pass
      checks: [CHECK-002, CHECK-005, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "The documented extraction reproduced the same version twice from the merge. Nested headings and links survived. Extra tracked documents failed classification."
    - obligation: {"local": {"requirement": "REQ-005", "scenario": 4}}
      result: pass
      checks: [CHECK-005, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "Technical-only preview retained a fix. The legacy search item stayed out of the announcement."
    - obligation: {"local": {"requirement": "REQ-006", "scenario": 1}}
      result: pass
      checks: [CHECK-002, CHECK-005, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "The public exercise verified annotated tag, merge SHA, body, URL and resume. The reader review confirmed the public Free route for both account types."
    - obligation: {"local": {"requirement": "REQ-006", "scenario": 2}}
      result: pass
      checks: [CHECK-005, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "All three release guides distinguish release subscriptions and optional email from starring and following. No subscriber data was used."
    - obligation: {"local": {"requirement": "REQ-006", "scenario": 3}}
      result: pass
      checks: [CHECK-005, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "Unknown cost leaves the Markdown route available and a publication contract conflict pending owner review."
    - obligation: {"local": {"requirement": "REQ-006", "scenario": 4}}
      result: pass
      checks: [CHECK-005]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "The technical range has release notes but no planned campaign. The simulations separate publication from deployment."
    - obligation: {"local": {"requirement": "REQ-007", "scenario": 1}}
      result: pass
      checks: [CHECK-003, CHECK-005]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "B identifies saved monthly searches as a pilot capability with an independent benefit."
    - obligation: {"local": {"requirement": "REQ-007", "scenario": 2}}
      result: pass
      checks: [CHECK-003, CHECK-005]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "B identifies bulk editing as a substantial improvement because it replaces 100 separate edits."
    - obligation: {"local": {"requirement": "REQ-007", "scenario": 3}}
      result: pass
      checks: [CHECK-003, CHECK-005]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "B gives a reconnection call to action, the May deadline and the sync consequence."
    - obligation: {"local": {"requirement": "REQ-007", "scenario": 4}}
      result: pass
      checks: [CHECK-003, CHECK-005]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "B excludes the spacing edit and C retains technical notes without a preparation task, campaign or banner."
    - obligation: {"local": {"requirement": "REQ-007", "scenario": 5}}
      result: pass
      checks: [CHECK-003, CHECK-005, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "B generated a single pending preparation task for three qualifying decisions and named Operations, benefits, availability, actions and link resolution."
    - obligation: {"local": {"requirement": "REQ-007", "scenario": 6}}
      result: pass
      checks: [CHECK-005]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "The rehearsal combined eligible items once per person, kept pilot content restricted and excluded previously mailed users across rollout waves."
    - obligation: {"local": {"requirement": "REQ-008", "scenario": 1}}
      result: pass
      checks: [CHECK-001, CHECK-003, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "Gate 1 and Tasks exercises preserved stage stops and linked requirements to actions and verification. Unavailable consumer runtime evidence stayed explicit."
    - obligation: {"local": {"requirement": "REQ-008", "scenario": 2}}
      result: pass
      checks: [CHECK-001, CHECK-005, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "Reader review followed the five guide families in EN, PT and ES through a workflow change, technical notes, pilot content and access recovery."
    - obligation: {"local": {"requirement": "REQ-008", "scenario": 3}}
      result: pass
      checks: [CHECK-001, CHECK-004, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "C retained its quickstart. Project discovery reused the shared base. The maintenance exercise preserved pins and the package checks retained the SDD contract."
    - obligation: {"local": {"requirement": "REQ-009", "scenario": 1}}
      result: pass
      checks: [CHECK-003, CHECK-005]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "B separates a pre-merge package from Operations follow-up with a rollout condition. A merge alone triggers no send."
    - obligation: {"local": {"requirement": "REQ-009", "scenario": 2}}
      result: pass
      checks: [CHECK-005, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "With both services the rehearsal selected a CMS post and consolidated mailing with item actions and the notes link."
    - obligation: {"local": {"requirement": "REQ-009", "scenario": 3}}
      result: pass
      checks: [CHECK-005, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "With CMS alone the rehearsal selected blog publication and a manual package without an automatic send."
    - obligation: {"local": {"requirement": "REQ-009", "scenario": 4}}
      result: pass
      checks: [CHECK-005, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "With mailing alone the rehearsal paired dedicated announcement Markdown with one consolidated email."
    - obligation: {"local": {"requirement": "REQ-009", "scenario": 5}}
      result: pass
      checks: [CHECK-005, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "With neither service the rehearsal selected dedicated Markdown and a manual package with subject, timing, audience, copy, links and distribution choices."
    - obligation: {"local": {"requirement": "REQ-009", "scenario": 6}}
      result: pass
      checks: [CHECK-005, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "Pilot-only access, missing approval and broken notes links held ineligible operations. The excluded documentation preview lacked the restricted target."
    - obligation: {"local": {"requirement": "REQ-009", "scenario": 7}}
      result: pass
      checks: [CHECK-005]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "The rehearsal reconciled the successful post independently of lost mail acknowledgement. Prior completion stopped repetition and a handoff counted only as a handoff."
    - obligation: {"regression": {"impact": 1, "scenario": 1}}
      result: pass
      checks: [CHECK-003, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "A and the SDD walkthrough identify the user goal, why filters matter, setup, action, result and recovery."
    - obligation: {"regression": {"impact": 1, "scenario": 2}}
      result: pass
      checks: [CHECK-003, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "The saved-filter path and reader review match setup, help and repeat outcomes. A and C explicitly withhold unobserved product results."
    - obligation: {"regression": {"impact": 1, "scenario": 3}}
      result: pass
      checks: [CHECK-003, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "C records no first-use impact or separate guide task for internal maintenance."
    - obligation: {"regression": {"impact": 2, "scenario": 1}}
      result: pass
      checks: [CHECK-004]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "Discovery reused the Marketing procedure and audience from the brief."
    - obligation: {"regression": {"impact": 2, "scenario": 2}}
      result: pass
      checks: [CHECK-004]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "Mailing was explicitly deferred to Support with a confirmation step."
    - obligation: {"regression": {"impact": 2, "scenario": 3}}
      result: pass
      checks: [CHECK-004]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "The generated overview remained a reviewable draft."
    - obligation: {"regression": {"impact": 3, "scenario": 1}}
      result: pass
      checks: [CHECK-005]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "The billing rehearsal relates pilot filters and bulk editing to their review source, eligible users, first actions and rollout."
    - obligation: {"regression": {"impact": 3, "scenario": 2}}
      result: pass
      checks: [CHECK-005]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "Maintenance had technical notes alone. The legacy decision was deferred without a retrospective dossier."
    - obligation: {"regression": {"impact": 3, "scenario": 3}}
      result: pass
      checks: [CHECK-005]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "Pilot instructions were scoped to enabled operators. The fixture PR and publication excluded private preview data."
    - obligation: {"regression": {"impact": 3, "scenario": 4}}
      result: pass
      checks: [CHECK-005, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "All three release guides link issue 24 and demonstrate the Harness and consumer paths. C and the maintenance example require no campaign."
    - obligation: {"regression": {"impact": 4, "scenario": 1}}
      result: pass
      checks: [CHECK-001, CHECK-002]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "The complete suite and public and private release exercises accepted exact version fields and changelog rollover through the validation paths."
    - obligation: {"regression": {"impact": 4, "scenario": 2}}
      result: pass
      checks: [CHECK-002]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "Mixed candidates with extra notes, announcement files or unrelated manifest changes were rejected."
    - obligation: {"regression": {"impact": 5, "scenario": 1}}
      result: pass
      checks: [CHECK-002]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "Publication exercises held missing review and failed checks, then used the approved merge for the annotated tag and body."
    - obligation: {"regression": {"impact": 5, "scenario": 2}}
      result: pass
      checks: [CHECK-002]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "Tag conflicts, denied writes, draft status and conflicting notes were checked. A matching publication could resume safely."
    - obligation: {"regression": {"impact": 5, "scenario": 3}}
      result: pass
      checks: [CHECK-002, CHECK-005]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "Fixture readback verified the merge, visibility and URL, retained the provider and lock, and left deployment separate."
    - obligation: {"regression": {"impact": 6, "scenario": 1}}
      result: pass
      checks: [CHECK-001, CHECK-002]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "Quality tests rejected absent, repeated, moved and historical-only changes as evidence for notable work."
    - obligation: {"regression": {"impact": 6, "scenario": 2}}
      result: pass
      checks: [CHECK-001, CHECK-002, CHECK-005]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "The base comparison found the new Unreleased impact and the preview retained the feature and rollout information."
    - obligation: {"regression": {"impact": 6, "scenario": 3}}
      result: pass
      checks: [CHECK-001, CHECK-002]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "Quality tests retained the exemption for planning-only paths and required notes for mixed work."
    - obligation: {"regression": {"impact": 7, "scenario": 1}}
      result: pass
      checks: [CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "The multilingual publication walkthrough links owner, revision, feature page and user guide with verification and recovery."
    - obligation: {"regression": {"impact": 7, "scenario": 2}}
      result: pass
      checks: [CHECK-005, CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "Restricted publication remains pending for invalid permissions or destinations. The excluded reader copy lacked the target."
    - obligation: {"regression": {"impact": 8, "scenario": 2}}
      result: pass
      checks: [CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "The disposable English mutation changed checklist visibility for both accounts. Both translations retained the intended per-user rule and exposed the mismatch."
    - obligation: {"regression": {"impact": 8, "scenario": 3}}
      result: pass
      checks: [CHECK-006]
      evidence: docs/validation/feature-adoption/review.md
      explanation: "The reader review distinguished trilingual guide families, Spanish internal PRs and English technical dossier records."
  findings:
    - id: FIND-001
      source: {local: {requirement: REQ-007, scenario: 6}}
      category: partial
      state: resolved
      evidence: docs/validation/feature-adoption/review.md
      description: The first rehearsal proposed a second email for an overlapping recipient when a later rollout enabled an additional item.
      tasks: [TASK-005, TASK-007, TASK-008]
      checks: [CHECK-005]
      resolution: Made prior recipient and version history decisive across rollout waves, updated the three guides and exercised sequential access in the new G fixture.
closure: prepared
---

# Tasks

Implement the [approved Design](design.md) for [issue #24](https://github.com/versat-labs/versat-ai-harness/issues/24) in the Harness. The deliverable guides consumer teams. Use disposable projects for demonstrations and keep production actions with the product operator.

- [x] TASK-001 — Define when help and announcements are useful.
- [x] TASK-002 — Apply those decisions in SDD.
- [x] TASK-003 — Record and reuse product communication infrastructure.
- [x] TASK-004 — Derive and verify release notes.
- [x] TASK-005 — Prepare announcement copy and production instructions.
- [x] TASK-006 — Protect the release contract with regression tests.
- [x] TASK-007 — Build the supervised evaluation cases.
- [x] TASK-008 — Run checks and reconcile the evidence.

## Dependencies

| Task | Requires | Verification |
| --- | --- | --- |
| TASK-001 | None | CHECK-003, CHECK-006 |
| TASK-002 | TASK-001 | CHECK-003, CHECK-006 |
| TASK-003 | TASK-001 | CHECK-004, CHECK-006 |
| TASK-004 | TASK-001 | CHECK-002, CHECK-005, CHECK-006 |
| TASK-005 | TASK-002, TASK-003, TASK-004 | CHECK-005, CHECK-006 |
| TASK-006 | TASK-004 | CHECK-002 |
| TASK-007 | TASK-002, TASK-003, TASK-005 | CHECK-003, CHECK-004, CHECK-005 |
| TASK-008 | TASK-001 through TASK-007 | CHECK-001 through CHECK-006 |

Each task has a reviewable output below. Inspect it when produced. Run final cross-project checks against the complete implementation in TASK-008. Keep the examples and affected English, Portuguese and Spanish guide families aligned in the task that changes their behavior.

## Completion criteria

### TASK-001 · Canonical guidance

Extend `standards/core/documentation.md` through its existing index entry. A reviewer can distinguish first-use guidance, changes affecting returning users and justified exclusions. Cover accessible hints, first-visit and persistent cues, feedback before and after actions, optional Home checklist behavior, no click-through tours and emergency-only banner examples. Define the three independent announcement triggers and the routine-change exclusion. Retain the existing quickstart, changelog and authorization rules by reference. Skills contain no duplicate policy.

### TASK-002 · Consumer SDD planning

Update `sdd/README.md`, the planning, implementation and validation procedures, and the `sdd-with-codex` guide. Keep any template prompts inside existing sections. Walk the billing example from discovery through a successful action and recovery. Include keyboard, touch and pointer access, two users, hide across sign-ins, restore from Settings without losing progress, and a CLI alternative.

Show one explicit preparation task for a qualifying change even when multiple criteria apply. Demonstrate a routine change with no announcement work. Put the operator, rollout condition and future actions in substantive plan prose outside the pre-merge checklist. Confirm that the four artifacts, three human approvals, current metadata and exact provider contract still apply.

### TASK-003 · Project context

Update `project-templates/base/specs/product/overview.md`, bootstrap discovery, maintenance guidance and the corresponding `project-bootstrap` and `project-maintenance` guides. Record CMS and mailing list separately with owner, audience and procedure or a link to an existing record. Verify reuse of prior answers and resolution steps for unknown or conflicting choices. Only confirmed absence selects a fallback. Check that profiles inherit the shared record, adoption is explicit, and no service, credential, user address or provider update is introduced.

### TASK-004 · Version notes

Update `scripts/release/README.md`, the `project-release` procedure and the `product-release` guide. Include a reproducible export from the verified merge into an external staging directory under `docs/releases/<version>.md`. Compare the single dated section to preview and publication, preserving nested headings, reader actions, availability and useful links. Reject missing, empty or ambiguous sections. Demonstrate source reconciliation, technical-only notes, legacy deferral and correction through ordinary review.

Explain free availability for personal and organization public repositories, checks for other contexts, the approved Markdown alternative, Watch → Custom → Releases and recipient preferences. Verify tag, merge, URL and body separately from rollout. Keep the CLI contract and routine Git diff unchanged. Add a substantive Unreleased entry for the Harness change during implementation.

### TASK-005 · Announcement preparation and rollout

Connect release preview to approved SDD decisions and project context in the release procedure and the `product-release` and `publish-product-documentation` guides. Prepare a worked Harness example and consumer copy for overlapping pilot and general audiences. Include the benefit, availability, one call to action per item, timing, operator and complete notes link or its resolution rule. Keep restricted drafts out of public notes and use the existing local feature preview fields.

Demonstrate the four combinations of CMS or dedicated `docs/announcements/` Markdown with mailing list or manual package. Include ready-to-use copy and suitable manual options. Show how to reconcile recipients across groups, verify production access and permissions, and resume after a published post and an uncertain mailing. The examples distinguish a handoff, an accepted send and evidence of delivery. No live service is invoked.

### TASK-006 · Automated regression coverage

Reuse `tests/validators/test_quality.py`, `tests/validators/test_release.py`, `tests/execution/test_product_release.py` and the simulated GitHub service. Add the missing CHECK-002 cases from Design. Compare the actual document with the expected version only, reject extra tracked notes or announcement files in a routine release, and prove a private preview marker cannot reach the PR or release body. Exercise the documented export against the same fixture independently. Retain positive and negative cases for review, interruption, conflicts, publication retries and unchanged consumer pins. Run the targeted suites and inspect their results.

### TASK-007 · Supervised fixtures

Add versioned prompts and synthetic inputs under `tests/skills/cases/` for Design cases A–G. Reuse fixture helpers and release examples. Check that fresh copies reproduce the intended starting states, that synthetic upstream approvals for B and C match their fixture digests, and that verification criteria remain outside the prompts. Prepare independent checks for stage stops, file changes, service combinations, access restrictions, recipient overlap and retries. Include no real customer data or external delivery capability.

### TASK-008 · Acceptance and regression evidence

Follow the [Design validation plan](design.md#validation-plan) against the reviewed input tree. Run the full repository command against the independent target and repeat the focused release checks. Supervise A–G sequentially within the approved limits of 600 seconds per case and 4,200 seconds total, including independent review. Preserve every attempt and avoid automatic retries. Follow the five guide families in all three languages and verify intended and restricted reader access using disposable examples.

Record observed context, matching before and after input digests, actual counts and sanitized evidence under `docs/validation/feature-adoption/`. Bind results to the approved Tasks digest. Assess all 38 acceptance scenarios and 22 regression obligations individually. Record failures, gaps and unavailable observations honestly. Require current passing evidence and resolved findings before completion. Preserve independent CI, service and human review obligations.

## Production follow-up for consumer releases

For qualifying releases only, the consumer release owner consolidates preparation outputs into one operational task in the existing tracker or runbook. At confirmed production rollout, the authorized operator verifies audience eligibility, content approval, destinations and final links, publishes the blog post or accessible Markdown, and sends the consolidated email or supplies the manual package. Reconcile each outcome before retrying. This describes the procedure that TASK-005 must teach. Actual publication, sending and deployment are outside the Harness checklist and require separate authority.

## Planning review

On 2026-12-19 the developer answered “Sim” to the combined request for Tasks revision 1 approval and implementation against Proposal and Requirements revision 2 and Design revision 1.

## Progress

Implemented guidance, maintained examples, release tests and synthetic scenarios. All six local checks completed. Publication and external delivery remain separate.

## Validation evidence

See the [local verification report](../../../docs/validation/feature-adoption/review.md) for all attempts, scenarios, independent observations and limitations. The external publication workflow was simulated.

## Delivery

Prepared for review under `specs/archive/feature-adoption/` on 2026-12-20. Merge, rollout and publication remain separate.
