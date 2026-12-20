---
sdd_version: 3
change: feature-adoption
status: accepted
owner: Versat
summary: Plan contextual feature guidance, publish version-specific release notes and prepare selective product announcements for production rollout.
risk: medium
impact:
  state: assessed
  summary: Extend first-use planning, product discovery and release communication while preserving localized guidance, exact release contents and publication authority.
  items:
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
      targets: [REQ-001, REQ-002, REQ-003, REQ-008]
      reason: Bring the first-use goal into the actual interaction while keeping the quickstart, observed outcomes and proportionate exclusions.
    - source:
        change: bootstrap-product-context
        requirement: REQ-001
        scenarios: [1, 2, 3]
        requirements_digest: 995b643f7cd2bf40832a4afb1f9e984fec31bd1450b392db9fea3c3af42f8cf3
      current_contract:
        path: skills/project-bootstrap/references/product-discovery.md
        locator: "## Conduct the conversation"
        digest: d8dc40799aa0b91455f00e90b3102ee4f83c7772cf5df132416da2c1b466b1d2
      effect: extend
      targets: [REQ-004, REQ-009]
      reason: Reuse existing CMS and mailing list decisions and record gaps independently.
    - source:
        change: harness-release-workflow
        requirement: REQ-006
        scenarios: [1, 2, 3, 4]
        requirements_digest: a4df5a862f644998dd9b6d41a2d98497bb9b375d2c1f961addf6f01f17674aa7
      current_contract:
        path: docs/user-docs/guides/product-release.md
        locator: "# Release a product"
        digest: 73d205a6f2abf5ee6fbbb0abf2e4a6496772a29fb78908df10a1188612186195
      effect: extend
      targets: [REQ-001, REQ-004, REQ-005, REQ-006, REQ-007, REQ-008, REQ-009]
      reason: Supply the upstream decisions already expected at preview and consolidate them without losing feature-specific audiences or rollout limits.
    - source:
        change: harness-release-workflow
        requirement: REQ-003
        scenarios: [1, 2]
        requirements_digest: a4df5a862f644998dd9b6d41a2d98497bb9b375d2c1f961addf6f01f17674aa7
      current_contract:
        path: standards/core/git.md
        locator: "## Routine product releases"
        digest: 3058403163a395cf3c8ea29682c9e00ba018e654d4a0014f9115ccbb9188b013
      effect: preserve
      targets: [REQ-005]
      reason: A routine release still changes only the reviewed version fields and changelog rollover.
    - source:
        change: harness-release-workflow
        requirement: REQ-004
        scenarios: [1, 2, 3]
        requirements_digest: a4df5a862f644998dd9b6d41a2d98497bb9b375d2c1f961addf6f01f17674aa7
      current_contract:
        path: standards/core/git.md
        locator: "## Routine product releases"
        digest: 3058403163a395cf3c8ea29682c9e00ba018e654d4a0014f9115ccbb9188b013
      effect: preserve
      targets: [REQ-005, REQ-006, REQ-009]
      reason: Preserve authorized, resumable publication from merged notes and distinguish its evidence from delivery to a person.
    - source:
        change: coding-standards
        requirement: REQ-002
        scenarios: [1, 2, 3]
        requirements_digest: 1c77bcc4510738b9f23f37ee1a33268e3bdc220db3f83b2f88474d5d8b998bbc
      current_contract:
        path: standards/core/coding.md
        locator: "## Changelog"
        digest: 3ab85c579c1b51221e7af089ed0f59566874e47f10f5f373a21d2a893cf7dfd6
      effect: preserve
      targets: [REQ-005]
      reason: Keep notable changes traceable through Unreleased and retain planning-only exemptions.
    - source:
        change: documentation-standards
        requirement: REQ-004
        scenarios: [1, 2]
        requirements_digest: 954f55763c73101dd53362385eb82caa825988639ac7eda624b213a8cdf31437
      current_contract:
        path: docs/user-docs/guides/publish-product-documentation.md
        locator: "## Prepare and publish"
        digest: 1b031ea11729f33dbb6fbd291ca6753855cae9e85929bf4821a45e53a5207233
      effect: extend
      targets: [REQ-004, REQ-007, REQ-008, REQ-009]
      reason: Apply existing reader access, content approval and publication verification to blog posts and downloadable announcements.
    - source:
        change: trilingual-user-facing-content
        requirement: REQ-001
        scenarios: [2, 3]
        requirements_digest: b640c12c97b72496eb53b57a6a5639961015fd52d69c120ae2d54a94cdf21a21
      current_contract:
        path: standards/core/language.md
        locator: "## Translation requirements"
        digest: 9ac7d50050021daa1c9afb6f3c4fb193a6d597b1fbdaf5f95216cbc70ad630af
      effect: preserve
      targets: [REQ-002, REQ-003, REQ-008]
      reason: Keep product copy and community instructions aligned across languages while retaining English technical planning.
review:
  revision: 2
  state: approved
  blockers: []
  upstream: {}
  approval:
    source: "Developer reply in this Codex conversation after presentation of feature-adoption Gate 1 revision 2 on 2026-12-19"
    quote: "Sim"
    revision: 2
    digest: 4dbbe4577d48cee7f9a00e5cd3564434505e8973af7b84be255118b50bb584eb
---

# Proposal

## Context and problem

A user can miss a useful feature even when its quickstart is accurate. A returning user may know the old workflow and need only a hint about what moved. A release operator faces the same information gap when several features ship together and only some are available to a given audience.

[Issue #24](https://github.com/versat-labs/versat-ai-harness/issues/24#issue-6064063374) asks SDD to address discovery, value and the first successful action. The developer also asked for a distinction between what changed in the repository, what a version means to readers and which benefits justify contacting product users.

## Expected outcome

During planning, the developer can walk a reviewer through the user's actual first action and explain which help is useful on subsequent visits. Maintainers can trace a release back to merged changes. Product owners can tell which users need to act, what they should receive and when the feature will be usable.

## Scope

- Guide new and changed workflows through the existing SDD stages. Cover first-time and returning users, appropriate help at the point of use and the product-level getting-started checklist.
- Record the consumer’s blog CMS and mailing list infrastructure independently during bootstrap or reviewed maintenance. Guide teams through preparing content before merge and publishing it at production rollout.
- Keep policy in index-resolved Standards, procedures in SDD and capabilities in Skills. Affected living material includes the SDD developer guide, bootstrap discovery, maintenance, product documentation publication and release guidance, and the user guides for those workflows under `docs/user-docs/guides/`. Keep applicable English, Portuguese and Spanish versions aligned.

## Out of scope

No tour engine, shared UI component, messaging service, recipient database, automatic consumer migration or additional SDD gate. The consumer owns its UI, delivery mechanism and permissions. The proposed `versat-work` omnichannel inbox remains that project's responsibility. The shared guidance prioritizes the consumer blog and email. This change does not publish releases or contact users.

## Work tracking

GitHub issue [#24](https://github.com/versat-labs/versat-ai-harness/issues/24). No associated Shortcut Story was supplied. Change ID `feature-adoption`, local branch `codex/24-feature-adoption`. Governed changes require a reviewed PR and the applicable checks.

## Current contract baseline

The Harness source at `ceb4934` declares version 0.7.0. [The Standards index](../../../standards/index.yaml) supplies the shared rules. No existing active or archived dossier covers this issue as a whole.

- [SDD planning](../../../sdd/workflows/new-change.md) and the [Documentation Standard](../../../standards/core/documentation.md) already cover purpose, audience, a representative result and living guides. They leave placement and recurrence of in-product help unspecified.
- [Bootstrap discovery](../../../skills/project-bootstrap/references/product-discovery.md) reuses existing answers and records gaps in the shared product overview. The [release contract](../../../scripts/release/README.md) describes version sources and a changelog. The optional local feature preview accepts a channel per feature. The project has no shared decision for blog and mailing infrastructure. The [publication guide](../../../docs/user-docs/guides/publish-product-documentation.md) already covers approved sources and reader access.
- [Release publication](../../../scripts/release/release.py) uses the merged changelog section as GitHub Release notes. The [classifier](../../../validators/release/product.py) limits routine changes to version fields and the changelog. [ADR-0025](../../../docs/decisions/0025-routine-product-releases.md) leaves rollout and delivery with their owners.
- Existing documentation, localization, SDD and release tests under `tests/validators/` and the public/private release exercises in `tests/execution/test_product_release.py` cover structure, translations, release contents and publication. They cannot establish that a hint is useful, that the right announcements are selected or that users received email.

## Decisions proposed for review

| Material | Intended reader and purpose | Timing and destination |
| --- | --- | --- |
| Changelog | Maintainers trace relevant changes to their sources in chronological version history. | Update `CHANGELOG.md` as work lands and roll the reviewed entries into a version. |
| Release notes | Readers learn what changed, the impact, availability, necessary actions and where to find help. | Derive one Markdown document per version from the changelog. Publish it on GitHub Releases where available at no charge. |
| Announcement | Affected users learn what they gain and how to act on each selected item. | Prepare copy before merge. Consolidate by version and audience for the blog and email at production rollout. |

**Release compatibility.** The current publisher checks the GitHub body against the merged version section. Prepare reader-ready entries before rollover so that section supplies the full notes. A generated copy such as `docs/releases/<version>.md` can live in the documentation output. Keep one editorial source. Any tracked documentation additions, including announcements, follow ordinary governed work outside the routine release diff.

**GitHub scope.** [GitHub Free](https://docs.github.com/en/get-started/learning-about-github/githubs-plans) includes the full public repository feature set for individuals and organizations. Guide readers to [release-only subscriptions](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases) where free. [Email delivery depends on subscriber preferences](https://docs.github.com/en/subscriptions-and-notifications/get-started/configuring-notifications). Check other repository contexts before recommending this route. Native notifications do not establish product availability or satisfy the product mailing task.

**Selection and rollout.** Create a preparation task only for a relevant new feature, a significant experience improvement or a change requiring user action. For qualifying releases, record a separate operational task for the owner at production rollout. Without a CMS, provide dedicated announcement Markdown. Without mailing infrastructure, provide ready-to-publish copy for manual distribution. Both alternatives can apply together.

**Interface restraint.** Use brief help where a question arises and a reversible Home checklist for meaningful starting actions. Exclude guided click-through tours. Reserve banners for exceptionally important information such as emergencies. Routine releases belong in the release and announcement materials.

## Impact and risks

A public release may precede deployment. A premature call to action can send readers to a disabled feature. Verify audience access and rollout before posting or mailing. Keep restricted drafts and recipient data private. Check publication and mailing outcomes separately on retry to avoid duplicating successful actions.

## Proposal acceptance criterion

A reviewer can follow a first visit, a changed workflow, a maintenance-only version and a staged release from SDD planning to the appropriate reader material. They can identify the qualifying task, what is ready before merge and what remains for production with each combination of CMS and mailing infrastructure.

## Planning review

Revision 1 was presented without approval. Developer feedback requested a revised communication model and limits on banners. The developer approved Proposal and Requirements revision 2 together in this conversation on 2026-12-19 with “Sim”. This opens Design review preparation.
