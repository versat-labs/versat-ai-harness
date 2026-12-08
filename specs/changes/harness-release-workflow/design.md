---
sdd_version: 3
change: harness-release-workflow
requirements: [REQ-001, REQ-002, REQ-003, REQ-004, REQ-005, REQ-006]
adrs: [ADR-0025]
validation:
  - id: CHECK-001
    description: Exercise release planning, package rendering and the classifier through the public command and actual quality and SDD entry points.
    requirements: [REQ-001, REQ-002, REQ-003, REQ-005]
    required: true
    method:
      kind: automated
      procedure: >-
        Add maintained fixture-based tests under tests/validators and tests/execution. Run both discovery suites.
        Use disposable Git histories for the Harness and a consumer. Compare expected files and original bytes outside changed fields,
        inventory merged work with both Versat and arbitrary squash subjects, and exercise empty, ambiguous, regressive and conflicting inputs.
        Run the exact and mixed patches through local, PR merge and main push validation contexts. Expect an exact release, ordinary SDD,
        or an actionable error under the rules below. Compare concurrent preparation results and verify an untouched checkout on preview.
    inputs:
      include: [scripts, validators, tests, schemas, .github, skills, sdd, project-templates, standards, VERSION, plugin.json, .agents/plugins, .codex-plugin, .claude-plugin, CHANGELOG.md]
      exclude: []
    outputs: [docs/validation/harness-release-workflow]
    execution: local
  - id: CHECK-002
    description: Verify public and private consumer adoption and end-to-end preparation, review and safe publication.
    requirements: [REQ-001, REQ-003, REQ-004, REQ-005]
    required: true
    method:
      kind: automated
      procedure: >-
        Extend the existing private-candidate and CI suites and add end-to-end release tests under tests/execution.
        Exercise the normal CLI against disposable Git remotes and a stateful GitHub API fixture for a public and a private consumer.
        Verify tag type, peeled commit, notes, repository identity, publication readback and visibility. Inject missing review, changed head
        or base, stale evidence, denied writes, concurrent creation, interruption and conflicts. Inspect composed workflows and exercise
        the private command and report verification, including v1 compatibility. Require complete applicable suites, separate independent
        evidence, zero private validation jobs on branch/PR events, and unchanged Harness refs and consumer provider lock.
        Report simulated GitHub events and results as fixture observations.
    inputs:
      include: [scripts, validators, tests, project-templates, schemas, skills, .github, standards, docs/guides, sdd]
      exclude: []
    outputs: [docs/validation/harness-release-workflow]
    execution: local
  - id: CHECK-003
    description: Evaluate the maintainer prompts, translations and announcement handoff for both products.
    requirements: [REQ-001, REQ-002, REQ-005, REQ-006]
    required: true
    method:
      kind: review
      reason: Maintainers must be able to understand version recommendations, rollout language and audience restrictions in context.
      procedure: >-
        Follow EN/PT/ES guides and the repository skill evaluation procedure using disposable Harness and consumer projects.
        Exercise on-demand, post-merge, defer and resume prompts, clean no-op, old provider, missing setup, internal fix,
        two features with distinct audiences, legacy feature and staged rollout. Inspect actual skill responses and CLI previews,
        evidence links and output destinations. Expect appropriate attribution, first-use guidance and one optional offer;
        verify that a local draft stays unsent and restricted material stays out of public notes. Document observed results.
    inputs:
      include: [skills, scripts, standards, tests, docs/user-docs, docs/guides, project-templates, sdd, README.md, README.pt.md, README.es.md]
      exclude: []
    outputs: [docs/validation/harness-release-workflow]
    execution: local
  - id: CHECK-004
    description: Retain full repository validation and verify the documentation and package integration.
    requirements: [REQ-001, REQ-002, REQ-003, REQ-004, REQ-005, REQ-006]
    required: true
    method:
      kind: automated
      procedure: >-
        In a clean worktree with pinned dependencies and bytecode disabled run ./scripts/validate/run.sh --quality-base
        against the actual reviewed base. Require all suites, including marketplace packaging, quality, SDD and translation coverage,
        to pass with the new skill discoverable after package copy. Run the selected delivery and archive checks on this functional change
        before requesting final PR review. The protected PR retains its own required CI.
    inputs:
      include: [.]
      exclude: [docs/validation/harness-release-workflow, .venv, .ruff_cache]
    outputs: [docs/validation/harness-release-workflow]
    execution: local
coverage:
  - scenario: {requirement: REQ-001, scenario: 1}
    applicability: required
    checks: [CHECK-001, CHECK-003]
  - scenario: {requirement: REQ-001, scenario: 2}
    applicability: required
    checks: [CHECK-003]
  - scenario: {requirement: REQ-001, scenario: 3}
    applicability: required
    checks: [CHECK-001, CHECK-002]
  - scenario: {requirement: REQ-002, scenario: 1}
    applicability: required
    checks: [CHECK-001]
  - scenario: {requirement: REQ-002, scenario: 2}
    applicability: required
    checks: [CHECK-001, CHECK-003]
  - scenario: {requirement: REQ-002, scenario: 3}
    applicability: required
    checks: [CHECK-001, CHECK-003]
  - scenario: {requirement: REQ-003, scenario: 1}
    applicability: required
    checks: [CHECK-001, CHECK-002, CHECK-004]
  - scenario: {requirement: REQ-003, scenario: 2}
    applicability: required
    checks: [CHECK-001]
  - scenario: {requirement: REQ-003, scenario: 3}
    applicability: required
    checks: [CHECK-001, CHECK-002]
  - scenario: {requirement: REQ-004, scenario: 1}
    applicability: required
    checks: [CHECK-002]
  - scenario: {requirement: REQ-004, scenario: 2}
    applicability: required
    checks: [CHECK-002]
  - scenario: {requirement: REQ-004, scenario: 3}
    applicability: required
    checks: [CHECK-002]
  - scenario: {requirement: REQ-005, scenario: 1}
    applicability: required
    checks: [CHECK-001, CHECK-003]
  - scenario: {requirement: REQ-005, scenario: 2}
    applicability: required
    checks: [CHECK-002]
  - scenario: {requirement: REQ-005, scenario: 3}
    applicability: required
    checks: [CHECK-002]
  - scenario: {requirement: REQ-005, scenario: 4}
    applicability: required
    checks: [CHECK-001, CHECK-002, CHECK-003]
  - scenario: {requirement: REQ-006, scenario: 1}
    applicability: required
    checks: [CHECK-003]
  - scenario: {requirement: REQ-006, scenario: 2}
    applicability: required
    checks: [CHECK-003]
  - scenario: {requirement: REQ-006, scenario: 3}
    applicability: required
    checks: [CHECK-003]
  - scenario: {requirement: REQ-006, scenario: 4}
    applicability: required
    checks: [CHECK-003, CHECK-004]
regression:
  - obligation: {impact: 1, scenario: 1}
    checks: [CHECK-001]
    rationale: Compare package versions, catalog identity and the base template lock.
  - obligation: {impact: 1, scenario: 2}
    checks: [CHECK-003]
    rationale: Review dated notes and aligned release guidance in all three languages.
  - obligation: {impact: 1, scenario: 3}
    checks: [CHECK-004]
    rationale: Retain full suites and negative catalog validation.
  - obligation: {impact: 2, scenario: 1}
    checks: [CHECK-002]
    rationale: Read back the annotated merge tag and release body.
  - obligation: {impact: 2, scenario: 2}
    checks: [CHECK-002]
    rationale: Exercise retry and collisions and compare existing tag objects.
  - obligation: {impact: 2, scenario: 3}
    checks: [CHECK-002]
    rationale: Distinguish remote release evidence from optional client observations.
  - obligation: {impact: 3, scenario: 0}
    checks: [CHECK-001]
    rationale: Exercise both ordinary and release-only archive selection using a trusted base.
  - obligation: {impact: 4, scenario: 1}
    checks: [CHECK-002]
    rationale: Run the private consumer through its local evidence path.
  - obligation: {impact: 4, scenario: 2}
    checks: [CHECK-002]
    rationale: Check the public overlay for the existing single equivalent validation run.
  - obligation: {impact: 4, scenario: 3}
    checks: [CHECK-002]
    rationale: Exercise reviewed private migration and provider rollback with existing workflows.
  - obligation: {impact: 5, scenario: 1}
    checks: [CHECK-003]
    rationale: Compare audience, value and representative first action with feature guidance.
  - obligation: {impact: 5, scenario: 2}
    checks: [CHECK-003]
    rationale: Review the preview against maintained examples and observed availability.
  - obligation: {impact: 5, scenario: 3}
    checks: [CHECK-003]
    rationale: Complete the maintenance-only case with technical notes.
review:
  revision: 1
  state: approved
  blockers: []
  upstream:
    proposal: 1937556b005e494789373d6e8bd3f2d154e03ff2461b5a402adda83d0c3e0bf9
  approval:
    source: Developer reply in the release mechanism chat after presentation of Design R1 and ADR-0025.
    quote: "Aprovo o desenho R1 e o ADR-0025. Pode preparar as tarefas do mecanismo de release do Harness e dos projetos consumidores."
    revision: 1
    digest: 0d4d849a2f6f3f1e22c9794a7f44f8936b583bbf9dd40889224feac3d445ab4b
---

# Release mechanism for the Harness and consumer products

## Operator flow

The proposed `project-release` skill routes both “publish a minor release” and the optional post-merge offer to one provider CLI under `scripts/release/`. The delivery workflow offers once per confirmed delivery when the release preview finds substantive pending changes. Deferral ends that interaction. Existing release PRs are resumed by target repository and release branch. An ordinary push has no write-capable release trigger.

| Operation | Result |
| --- | --- |
| Preview | Read upstream identity, visibility, base SHA, last release and tag, open release PR, merged changes, proposed version and dated notes. Show the proposed diff and feature communication decisions. |
| Prepare | With release preparation authorized, regenerate against the observed base. Create a single release branch and PR, or return the matching one. An explicit version and intent in the request supply that decision. |
| Publish or resume | The authorized operator follows the PR through independent review and merge, then publishes from its merge SHA. Re-entry observes the PR, tags and releases again. A completed match returns the verified URL. |

The planned CLI is `scripts/release/release.py preview --root <checkout>`, `prepare --root <checkout> --version <version>` and `publish --root <checkout> --pr <number>`. Subcommands share the same target resolver. A maintainer working in a consumer invokes the script from its exact provider. The skill can follow the PR after preparation in an authorized session, then invoke publish when the merge is verified. Preparation alone ends with the PR link.

Use a deterministic branch per product and target branch. On a create race, re-read the winner and compare base, version and generated tree. On base drift regenerate and show the updated scope, invalidating stale checks and approvals as applicable. Preserve user edits and report conflicting open candidates. Run preparation in an isolated checkout so a failed render cannot leave part of the product version updated. Preview never pushes. Source hosting and publication use the maintainer's existing GitHub credentials.

## Product contract

Take policy and validation from the selected provider. Resolve the GitHub repository, target branch, previous release and operations against the product checkout. Compare the remote identity and visibility with the adopted configuration. Selecting the built-in Harness adapter requires its canonical repository identity. The installed provider directory and the consumer product are separate inputs.

| Product | Reviewed version sources | Example |
| --- | --- | --- |
| Harness | Built-in root VERSION, three plugin manifests, both catalogs and base template lock | 0.6.0 → 0.6.1 for a compatible fix |
| Consumer | Opt-in `.versat/release.yaml` with schema version, repository, release branch, tag pattern, changelog path and supported version fields | A product's package.json 2.3.4 → 2.4.0 on its own remote |

Start with stable X.Y.Z versions, a tag pattern containing one version placeholder, a plain version file or a JSON string field and optional explicit mirrors. Support the top-level and root-package version fields for a supported npm lock layout when present. Require all managed fields to agree with the prior product release. Reject ambiguous/missing sources, unsupported release formats, traversals, duplicate keys and conflicting paths before writes. The contract is declarative data with no shell commands or executable templates. Consumer adapters cannot target provider locks, standards snapshots, workflow definitions or Harness metadata as product-version fields. Projects using unsupported layouts receive setup guidance; adoption extends supported formats through review. The initial path starts from an existing identifiable product release. First-time tagging requires a separately chosen baseline.

Bootstrap and maintenance offer reviewed adoption together with the exact compatible provider, preserving custom validation and offering the previous configuration and pin for rollback. Supply a reference public and private consumer and a worked on-demand and post-merge example in each published language. Update README guidance once to link to maintained releases or a version source so routine bumps need no prose rewrite. The previously published 0.6.0 cannot supply the new skill until consumers adopt a release containing it.

## Version and changelog

Compare the last product release commit with the candidate base on the configured release branch. Reconcile reviewed Unreleased entries with merged PRs, including arbitrary squash titles and Shortcut-prefixed subjects. For 0.x recommend patch for compatible corrections and minor for additive changes. Flag incompatible or uncertain impact for the maintainer and require an explicit decision for 1.0. Use SemVer compatibility for stable products. Check exact requested version, agreement, ordering and collisions. An empty range or only the historical v0.6.0 preparation entry yields a no-op. Missing substantive notes for an actual change yield an explanation and a reviewed correction before release.

Move the approved Unreleased entries in order to one dated version section. Preserve all earlier sections and keep an empty Unreleased heading. Handle the known previous preparation entry by matching the existing release metadata and known text, without dropping arbitrary notes. The preview date and version become explicit render inputs, verified from the candidate section for reproducible classification. Keep announcement drafts and PR discussion outside this mechanical transformation.

## How a routine PR qualifies

The validator under `validators/release/` loads the contract and source blobs from the trusted base, computes the expected output of the same pure transformation used for preparation, and compares the complete candidate delta including paths, modes, bytes, deletions and renames. Change only the intended scalar tokens and changelog section to preserve unrelated formatting. Immutable contract or policy changes are ordinary governed changes. An extra key in a version manifest, an altered old release note or a skill change in the same PR disqualifies it. A branch name, label, CLI switch or generated PR body cannot grant the exemption.

Use event-verified PR base and merge tree, push-before and tip, or the local recorded comparison base as appropriate. Candidate identity also binds the release branch and prepared base, including cases where the base advances without touching the version files. Fail explicitly on unavailable history. For an exact delta, quality accepts the rollover and SDD waives only empty archive selection for this operation. Other validation, legacy inventory and full suites still execute. Ordinary explicit dossier delivery and functional changes retain their existing behavior. Compare the private or public integration revision again before publication.

On the first implementation PR the new classifier itself is a functional change and the ordinary archive checks apply. On future release PRs, evaluate eligibility with code from the reviewed base or verified provider pin. Compare the proposed tree with the generated tree using all tracked entries and Git modes. Generated outputs, compare inputs and dirty local state are distinguished explicitly. Branch-push feedback may report a preview, but only the target-bound checks establish release eligibility. Permit one registered release branch per configured product in this first version.

## Validation by visibility

Public integrations reuse their existing required checks. The Harness keeps its local and CI entry points. Its PR merge revision and main push run the shared classifier. Public consumers retaining the hosted overlay retain its existing trigger and duplicate-run protections. The functional PR implementing this mechanism uses the normal SDD archive route.

The private reference integration currently requires `--pre-pr --change` and a schema v1 candidate report bound to Tasks. Add a mutually exclusive release mode to that same entry point. Both modes share Git observations, reference-environment verification, suite execution, quality, source freshness and review-time verification. For the release mode use a versioned release report carrying product/branch, head, target tip, merge base, exact provider, contract and generated release-diff digest, version, suite counts, outcomes and independent evidence references where required. Replace the change/Tasks binding and archive outcome with the release binding and the classifier result for that variant. Existing v1 reports keep their current semantics.

Generate the sanitized report outside tracked source and share it using the existing restricted evidence channel. Recompute its identity from independently observed refs. A stale or inaccessible report, missing independent check or unavailable local reference environment blocks readiness. Private branch and PR events schedule zero Actions validation jobs. Internal visibility retains its existing contract until explicitly supported. Reference examples use public and private GitHub fixtures, clean provider and consumer checkouts, and recorded local execution.

For example, the proposed private wrapper accepts `--pre-pr --target origin/main --release` during preparation and adds `--pr <number> --candidate-report <file>` for verification on the reviewed head. At publication, bind that pre-merge evidence to the recorded head, final base and merged tree, using merged PR evidence rather than calling the open-PR-only verification path on a closed PR.

## Publication and recovery

Use an operator session with scoped authority. On merge, verify the actual PR repository, target branch, reviewed head, merged commit and its tree, eligible independent approval on the final reviewed revision, and applicable checks or private evidence for those inputs. Reconcile the merge SHA with the target branch history; an unrelated later tip must never become the tag target. For a squash merge compare the merged tree against the classified candidate on its final base. Re-read the merged version files and extract the dated section body. Treat unknown review/check status or unexpected merge content as pending. The v0.6.0 publication exception is historical.

Create an annotated tag on that SHA and push the specific ref. Publish with GitHub CLI tag verification enabled, using the merged notes. Check tag object type, peeled SHA, visibility, release state, notes and URL on readback. If another operator wins a race or the connection fails mid-operation, re-read authoritative state. Reuse an exact annotated tag and matching release. Stop on a conflicting target, lightweight tag, conflicting notes, unexpected draft or denied access. Never force a tag. A partial release resumes from its verified state. If a required Harness tag cannot be published promptly, follow the existing reviewed catalog rollback procedure. Product rollout and consumer provider upgrades remain independently observable.

## Feature announcements

At preview, associate each included feature with its existing PR, SDD decision or maintained guide. Use that source to present the audience, benefit, representative first action, availability and intended channel. For older changes the reviewer can select technical notes, existing guidance or a deferred announcement. A behind-flag feature carries its rollout condition in the reviewed notes; if those notes currently overstate availability, correct them through ordinary review. A maintenance-only release needs no announcement record. Keep restricted audience details out of public PR bodies and published notes. An optional local channel draft has its own audience and delivery prerequisite. Publication of the tag never sends it. Issue #24 owns feature planning, onboarding content and feature discovery. No new mandatory dossier field or external messaging integration is introduced by this release design.

## Decision and verification

The proposed ADR records why the exact-diff validator and a dedicated release PR fit both repository types. A prompt-only solution would still fail current archive and changelog checks. Continuous publication would give ordinary merges a release side effect. The local operator approach avoids a permanent publisher credential and works with private local validation. If the operator session ends before publication, a later invocation resumes from GitHub. [ADR-0025](../../../docs/decisions/0025-routine-product-releases.md)

Use the existing full validation entry point and add the fixture and integration coverage specified in the four checks. Record current input digests before and after execution. The twenty acceptance positions and thirteen retained scenarios are individually mapped above. Validation distinguishes simulated service behavior from actual remote observations. No production release, tag or external announcement is required to test this mechanism.
