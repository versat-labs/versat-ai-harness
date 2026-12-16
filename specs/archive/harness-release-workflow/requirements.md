---
sdd_version: 3
change: harness-release-workflow
requirements:
  - id: REQ-001
    statement: Maintainers can start or resume the same release operation on demand or after delivery of a change in the selected product repository.
    acceptance:
      - An on-demand request shows the last published version, releasable changes already on the selected release branch, a proposed bump with its reason, and any open release PR. An explicit valid version can be supplied.
      - After confirmed merge of a releasable implementation in the Harness or a configured consumer the agent offers the release once. Deferral ends the interaction. An ordinary push or unfinished implementation does not initiate publication.
      - When there is no new releasable content, including when only the previous release preparation entry remains, the operation reports that fact without opening a PR or creating a tag. Repeated or concurrent requests converge on one compatible release PR or report a conflict.
  - id: REQ-002
    statement: A release PR packages an explicit semantic version and accurate notes from the already merged changes.
    acceptance:
      - Preview shows the previous tag, candidate base SHA, next version and proposed notes before remote writes. An already authorized request proceeds without repeating the same decision. Invalid, reused or regressive versions stop preparation.
      - For the Harness, VERSION, the three manifests, both catalog references and the base template lock agree on the new version. The dated changelog section covers the releasable entries exactly once, retains prior release history and leaves Unreleased ready for future work. Published guidance in all three languages identifies how to find the current release.
      - Unclear compatibility or missing substantive notes are surfaced for a maintainer decision. An ordinary correction and an additive feature have explainable patch and minor proposals under the documented 0.x convention. Shortcut-prefixed or nonconventional subjects do not silently omit a merged change.
  - id: REQ-003
    statement: The applicable repository checks accept a mechanically verified routine release of the Harness or a consumer product without a new SDD dossier.
    acceptance:
      - All configured checks use the same release classification against a trusted Git base, including the Harness local, ready-PR and main-push paths and the adopted consumer validation route. Package, quality, documentation and full required suites still run. Rollover does not require a synthetic new Unreleased entry.
      - An extra policy, code, skill, workflow, template or application edit, or an unrelated edit within a permitted manifest, lock or changelog, fails the routine classification. A branch name, PR label or agent assertion cannot establish eligibility. The ordinary SDD path remains available for governed changes.
      - Missing or stale comparison inputs and unexpected changes since preparation prevent publication from a stale candidate. Existing consumer validation and ordinary archive-selection regression tests retain their current guarantees.
  - id: REQ-004
    statement: Publication uses the reviewed merge commit and can be resumed safely.
    acceptance:
      - After independently approved release PR review and all required validation evidence passes, resolve its merge SHA on the target repository’s release branch and verify the candidate before creating an annotated tag on that exact commit. Use the merged changelog section for the GitHub release under the target repository’s visibility. Missing review, failed checks or insufficient authority stop publication.
      - After interruption between tagging and publishing, a retry reuses an exact matching annotated tag. A completed matching release returns its URL. A conflicting tag target, lightweight tag, conflicting notes or inaccessible remote state stops the operation without overwriting published history.
      - Report the tag, verified merge SHA and release URL after readback. Keep client installation status independent of publication. Consumer project pins change only through their own adoption process.
  - id: REQ-005
    statement: Consumers can release their own products using an explicitly adopted, repository-specific version contract.
    acceptance:
      - From a representative consumer checkout, an on-demand request or post-merge offer resolves the consumer remote, release branch, current product version, supported version fields, changelog and tag convention. A dry run shows only the intended consumer changes.
      - Run a disposable public consumer release end to end with a product version different from the provider version. Verify the changes, scoped diff classification, annotated tag, merged notes and target release; the provider pin, standards snapshot, Harness catalogs and upstream Harness repository remain intact.
      - A disposable private consumer exercises the same flow with attributable local pre-PR evidence, required independent checks and private release visibility. Opening or updating its PR schedules zero GitHub Actions validation jobs under the existing private policy.
      - Bootstrap and maintenance document adoption for new and existing projects. A missing, conflicting or unsupported version source produces an actionable setup result before writes. Editing the adopted release contract alongside a version bump requires ordinary governed review.
  - id: REQ-006
    statement: Release preparation carries forward relevant feature discovery and announcement decisions from included changes.
    acceptance:
      - For a user-facing feature with an existing plan, the preview relates it to its originating change or PR and presents the intended audience, benefit, first action and relevant guidance link or communication channel. Two features in one release retain their respective audiences and availability.
      - A maintenance-only release can complete with technical notes. For a legacy feature without a planning record, the reviewer can choose notes only, reference existing guidance or defer a proposed announcement during preview without opening a version-only dossier.
      - When a feature is behind a flag or awaits deployment, notes reflect its actual availability. An optional announcement draft identifies the intended channel and release or rollout prerequisite. An unauthorized external send or exposure of restricted content never occurs as a side effect of publication.
      - Maintainer guidance cross-references issue 24 and explains which actions belong to feature planning and which use the resulting decisions at release time. Both the Harness and a consumer example demonstrate that handoff without requiring a guided tour, email, or an issue-24 artifact for every release.
---

# Acceptance context

The maintainer chooses when to distribute a group of merged changes in the target repository. The Harness baseline is v0.6.0. Consumer examples must exercise a distinct product identity and version scheme compatible with the adopted contract. Project-specific deployment, store or registry distribution and external announcement delivery remain separate actions. Tests use disposable repositories without modifying existing releases, real consumers or communication channels.
