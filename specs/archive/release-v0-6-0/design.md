---
sdd_version: 3
change: release-v0-6-0
requirements: [REQ-001, REQ-002]
adrs: [ADR-0011, ADR-0021]
validation:
  - id: CHECK-001
    description: Verify the release metadata, catalog regressions and complete repository suite.
    requirements: [REQ-001]
    required: true
    method:
      kind: automated
      procedure: >-
        With the pinned validation dependencies and bytecode writes disabled, compare VERSION, the version fields of all three
        manifests and the base lock against 0.6.0. Assert that both catalog entries select v0.6.0 from the canonical repository.
        Run ./scripts/validate/run.sh --quality-base <reviewed-base-sha>. Require exit zero and capture suite counts,
        including the Codex and Claude catalog tests for wrong identity, wrong repository, duplicate entries and reference drift.
        After documentary closure also run the required archive check against the PR base before requesting final review.
    inputs:
      include: [.]
      exclude: [docs/validation/release-v0-6-0, .venv, .ruff_cache]
    outputs: [docs/validation/release-v0-6-0]
    execution: local
  - id: CHECK-002
    description: Reconcile the dated notes and all three README files with the release contents.
    requirements: [REQ-001]
    required: true
    method:
      kind: review
      reason: Language coverage alone cannot establish whether the three descriptions match the five merged changes.
      procedure: >-
        Compare the dated 0.6.0 section and each README against the first-parent log from v0.5.0 through the approved base.
        Account for PRs 64, 66, 44, 71 and 74. Confirm the READMEs identify v0.6.0, describe the same capabilities
        and direct readers to published releases. Extract the dated section as release notes and compare with the source.
    inputs:
      include: [CHANGELOG.md, README.md, README.pt.md, README.es.md, scripts/release/README.md]
      exclude: []
    outputs: [docs/validation/release-v0-6-0]
    execution: local
  - id: CHECK-003
    description: Verify collision handling and publication evidence boundaries before merge.
    requirements: [REQ-002]
    required: true
    method:
      kind: manual
      reason: Remote tag and release state are time-dependent and require independent checks.
      procedure: >-
        List upstream tags with their peeled targets and check the release by exact tag. Record the preflight result.
        Use a disposable local Git remote to exercise an occupied tag pointing to another commit. Confirm the procedure
        stops on the collision and the tag object IDs stay intact. Walk through an existing release with conflicting notes
        and an inaccessible release endpoint. Both must stop publication. Record actual upstream observations separately
        from rehearsal outcomes. In the evidence, tag and release publication remain pending before merge and native
        installs or refreshes are marked unverified unless separately observed.
    inputs:
      include: [scripts/release/README.md, .github/workflows/validate.yml, standards/core/git.md, CHANGELOG.md, VERSION]
      exclude: []
    outputs: [docs/validation/release-v0-6-0]
    execution: local
coverage:
  - scenario: {requirement: REQ-001, scenario: 1}
    applicability: required
    checks: [CHECK-001]
  - scenario: {requirement: REQ-001, scenario: 2}
    applicability: required
    checks: [CHECK-002]
  - scenario: {requirement: REQ-001, scenario: 3}
    applicability: required
    checks: [CHECK-001]
  - scenario: {requirement: REQ-002, scenario: 1}
    applicability: not-applicable
    checks: []
    reason: The protected merge creates the commit required for this observation. It is outside pre-merge SDD acceptance and mandatory for release completion under Publication below.
  - scenario: {requirement: REQ-002, scenario: 2}
    applicability: required
    checks: [CHECK-003]
  - scenario: {requirement: REQ-002, scenario: 3}
    applicability: required
    checks: [CHECK-003]
regression:
  - obligation: {impact: 1, scenario: 1}
    checks: [CHECK-001]
    rationale: Validate the Claude marketplace owner, identity, single entry, GitHub repository and exact version selection.
  - obligation: {impact: 1, scenario: 2}
    checks: [CHECK-001]
    rationale: The maintained Claude marketplace tests exercise invalid names, missing and duplicate entries, incorrect sources and drifting refs.
  - obligation: {impact: 1, scenario: 3}
    checks: [CHECK-001]
    rationale: Compare the Codex identity, source, label and installation policy with the baseline and verify both catalog references agree.
review:
  revision: 1
  state: approved
  blockers: []
  upstream:
    proposal: db6077973bc1400e999150560f5423e5c7c537e6874383c9d31366d0b092dc6d
  approval:
    source: Developer reply in the release chat after presentation of Design revision 1.
    quote: "Aprovo a revisão 1 do desenho da v0.6.0. Pode preparar as tarefas da release."
    revision: 1
    digest: 4c85d86a790b7f58d5d987b1a88f9931615c7749c2f0cd500e242f9208f5714b
---

# Release v0.6.0 design

## Candidate and review

Use the repository root as the release artifact under ADR-0011 and the two exact-reference catalogs under ADR-0021. Apply the Git, testing, language and documentation standards resolved by `standards/index.yaml` at the approved base `6247a7c0219f342cdb97cb7815798e053c0a2596`. This uses the existing architecture and release procedure.

The release PR advances `VERSION`, `plugin.json`, the Codex and Claude plugin manifests and `project-templates/base/.versat/standards.lock` to 0.6.0. The Codex and Claude marketplace entries select `v0.6.0`. Compare all other catalog fields with the base. Move the five merged changes into a dated changelog section and update the English, Portuguese and Spanish README files. Retain the Unreleased heading and meet the existing changelog check with an accurate release-preparation entry. The base lock applies to newly composed projects.

Tagging the original base would distribute files declaring 0.5.0. Publishing from a floating branch would break the exact-reference contract. The release PR puts the metadata and notes in the tree that users actually receive. Use a clean worktree for evidence snapshots and an external validation environment to keep generated files outside the package.

## Publication

1. Before merge, record the remote tag inventory, verify the proposed name and check for an existing release. Use an account with visibility into drafts. Distinguish confirmed absence from an access or network failure. Refresh the base comparison if main advances and reconcile any additional content before release.
2. After required CI, independent review and merge, obtain the merge SHA from the merged PR and verify it belongs to upstream main. Read the version, catalogs and dated changelog section from that commit. Use the section body as the release notes, preserving its Markdown.
3. Repeat the collision checks. With tag administration rights, create the annotated tag on the explicit merge SHA, push only that tag, then publish the GitHub release using the existing tag with tag verification enabled. A matching tag left by an interrupted attempt can be reused after verifying its object type and target. An existing public release with matching tag and notes can be reported after readback. A different target, lightweight tag or conflicting release stops the operation for reconciliation.
4. Verify the remote tag object is annotated and peels to the recorded merge SHA. Read back the GitHub release and compare its tag, public release status and notes with the merged changelog. Compare previously recorded tag IDs with the upstream inventory. Report the release URL and SHA. Record Claude installation and existing Codex and Claude update behavior only to the extent actually observed.

If publishing fails after the tag push, retain the tag and retry from the verified remote state. If the tag cannot be created promptly after merge, follow the reviewed catalog-reversion procedure in `scripts/release/README.md`. A correction to an already published package uses a later patch version. Credentials stay in the existing Git and GitHub clients. Evidence records public refs, check outcomes and release metadata.
