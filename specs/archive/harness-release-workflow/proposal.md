---
sdd_version: 3
change: harness-release-workflow
status: accepted
owner: Versat
summary: Let maintainers release the Harness or a consumer product from its own repository through one release PR without opening a version-only SDD dossier.
risk: medium
impact:
  state: assessed
  summary: Extend the release operation to consumer products, preserve visibility-specific validation and carry forward applicable first-use and communication decisions.
  items:
    - source:
        change: release-v0-6-0
        requirement: REQ-001
        scenarios: [1, 2, 3]
        requirements_digest: 462c4d9a29bd8d4a27acb39ba4075cdd8879c77b136495f3aa49dcc094d71227
      current_contract:
        path: scripts/release/README.md
        locator: "## Release order"
        digest: 32c7a9a547580c801b29cb68ddb535e0cc21f1cdc19e694c76a6640a3cdb3cf7
      effect: extend
      targets: [REQ-002, REQ-003]
      reason: Generalize candidate preparation, documentation and full validation to subsequent releases.
    - source:
        change: release-v0-6-0
        requirement: REQ-002
        scenarios: [1, 2, 3]
        requirements_digest: 462c4d9a29bd8d4a27acb39ba4075cdd8879c77b136495f3aa49dcc094d71227
      current_contract:
        path: scripts/release/README.md
        locator: "## Release order"
        digest: 32c7a9a547580c801b29cb68ddb535e0cc21f1cdc19e694c76a6640a3cdb3cf7
      effect: preserve
      targets: [REQ-004]
      reason: Verify the annotated tag, reviewed merge, publication and recovery using the remote state.
    - current_contract:
        path: sdd/process.md
        locator: "## Enforcement before PR submission"
        digest: 6940c1e9f7e8d7af109fda716d22c6695b92d499130b24789bd17eab27a68247
      effect: extend
      targets: [REQ-003]
      reason: Recognize an exact repository-specific release transformation alongside the existing archive path. Functional changes retain their existing delivery checks.
    - source:
        change: local-pre-pr-validation
        requirement: REQ-001
        scenarios: [1, 2, 3]
        requirements_digest: f119a1d57a92f9580bb86c7dc0d10a0f06abc2a244e3929e43d368792457d28f
      current_contract:
        path: project-templates/README.md
        locator: "## Optional project validation"
        digest: 1fceba0d492a214d6242a70d74e5bfa93ef30c37aac8766a4c7296431ec38e1a
      effect: preserve
      targets: [REQ-003, REQ-005]
      reason: Apply the adopted public or private verification route to the consumer release candidate.
    - source:
        change: documentation-standards
        requirement: REQ-002
        scenarios: [1, 2, 3]
        requirements_digest: 954f55763c73101dd53362385eb82caa825988639ac7eda624b213a8cdf31437
      current_contract:
        path: standards/core/documentation.md
        locator: "## Feature documentation"
        digest: fb1f5f3947eae4435b452b9c737108c03a998f91ebadab2a9fabe844dec29991
      effect: extend
      targets: [REQ-006]
      reason: Release preparation reuses feature-level guidance and applicable announcement decisions across the included changes.
review:
  revision: 2
  state: approved
  blockers: []
  upstream: {}
  approval:
    source: Developer reply in the release workflow chat after presentation of Proposal and Requirements revision 2.
    quote: "Aprovo a revisão 2 da proposta e dos requisitos. Pode avançar para o desenho do mecanismo de release do Harness e dos projetos consumidores."
    revision: 2
    digest: 1937556b005e494789373d6e8bd3f2d154e03ff2461b5a402adda83d0c3e0bf9
---

# Routine releases for the Harness and its consumers

## Why change the process

Five implementation PRs had already landed before v0.6.0. PR #75 then needed a four-file SDD dossier and three planning approvals to advance package metadata and publish those changes. The Harness workflow passes a trusted baseline and requires an affected archive on ready PRs and main pushes. The quality validator also expects a new Unreleased entry when package metadata changes, even as a release consumes the existing entries. The resulting v0.6.0 changelog contains a release-preparation entry under Unreleased. That entry alone should never trigger another release.

The v0.6.0 PR was merged without an independent approval on record. The owner granted an exception for that publication. The routine workflow must check the review evidence before publishing. Its acceptance tests use a disposable repository or fixtures. [Release PR](https://github.com/versat-labs/versat-ai-harness/pull/75) · [Published release](https://github.com/versat-labs/versat-ai-harness/releases/tag/v0.6.0)

## Proposed maintainer experience

A maintainer can request a release in either repository. Resolve the target product, repository, release branch and last product tag before proposing the next version. After confirming delivery of a releasable feature, the agent may offer the same operation once. Either route can collect several merged changes. An explicit version and publication request supplies the maintainer decision. The approved release PR merge triggers publication. Ordinary pushes run the checks applicable to the repository.

For the Harness, advance its package metadata, both catalogs and the base template lock. For a consumer, advance its own product version in the repository's declared files, apply its tag convention, and publish to that repository with its current visibility. For example, an npm product can move from 2.3.4 to 2.4.0 while its adopted Harness provider stays at 0.6.0. Treat initial configuration and provider adoption as reviewed setup. The routine release cannot change that configuration. Use a maintained reference consumer to demonstrate an end-to-end product release.

A shared release skill routes to the release procedure and deterministic tooling. Public and private projects use their existing validation contracts, including local pre-PR evidence for private consumers. Preserve repository-specific permissions and the existing delivery pipeline. A GitHub release may be visible before a consumer feature is deployed or enabled for an audience.

## Relationship to issue #24

Issue #24 asks the feature developer to consider how users discover the feature, recognize its value and complete a first action during SDD planning. It lists options from empty states and contextual help to changelog entries and email. Existing documentation guidance already covers audience, purpose, first action and verified results. The issue adds a product decision about discovery and communication. [Issue #24](https://github.com/versat-labs/versat-ai-harness/issues/24#issue-6064063374) · [Documentation Standard](../../../standards/core/documentation.md#feature-documentation)

Keep feature-level assessment, onboarding UI, and authoring first-use resources with the feature change tracked by #24. This release mechanism consumes the decisions for included features when available. Reuse a maintained guide or PR reference and carry audience, value, first action, channel and availability into the preview when applicable. A technical fix may need only a changelog entry. A changed user workflow may also warrant a draft for an existing user channel; actual distribution requires audience availability and channel authorization. Older changes with no decision can be triaged together during preview. Delivery of the release mechanism can proceed while #24 is open, and its delivery alone does not close the issue.

## Alternatives and evidence

- Release Please maintains a release PR as changes accumulate and creates the release when that PR merges. Adopt the release PR pattern. Direct installation of its default commit parser needs separate evaluation because Versat uses Shortcut-prefixed subjects and the v0.6.0 history also has Spanish squash titles. Use reviewed changelog entries and merged PRs to surface the scope. [Release Please](https://github.com/googleapis/release-please#whats-a-release-pr) · [Versat Git Standard](../../../standards/core/git.md)
- Continuous publication based on commit conventions works when commits reliably encode release intent. For this repository it would couple ordinary merges to stable catalog updates and make it harder to group related work. A maintainer-triggered release PR allows batching. [semantic-release](https://semantic-release.gitbook.io/semantic-release)
- SemVer describes compatibility and reserves major version zero for initial development. Make the recommended bump explainable and treat promotion to 1.0 as a maintainer decision. GitHub CLI supports publishing from an existing tag with a notes file. These fit the current annotated-tag and changelog contract. [SemVer](https://semver.org/) · [GitHub CLI](https://cli.github.com/manual/gh_release_create)

## Scope and ownership

This change governs the shared mechanism once. Use the existing GitHub release model for the Harness and GitHub-hosted consumers. Document the supported product-version conventions and how a new or existing consumer adopts the capability through bootstrap or maintenance. Keep policy in index-resolved Standards, the exemption in the SDD process, the user entry point in Skills and classification in validators. Publish usage guidance in English, Portuguese and Spanish. Use disposable targets to verify the Harness, a public consumer and a private consumer. Live migration of other repositories, registry uploads, product deployment and sending email are outside this implementation. Issue #24 tracks the related planning work. No Shortcut Story was supplied.

## Planning review

Revision 1 (combined digest `9bb55cc0d05a07d96bf0895eecb209fe942c4e5599c51163928817d388c74550`) was presented for the Harness alone and received no approval. Revision 2 incorporates the developer's request to support consumer releases and assess issue #24.
