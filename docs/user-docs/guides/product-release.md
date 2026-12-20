# Release a product

[English](product-release.md) | [Português](product-release.pt.md) | [Español](product-release.es.md)

Use the exact provider selected by your product. A public billing service can declare its package.json and npm lock mirrors. A private ledger can declare VERSION. Adopt the product contract and preserve existing checks through a reviewed bootstrap or maintenance PR.

Ask “Preview the billing release”. Review its last tag, included PRs, target commit, compatibility and notes. For a compatible fix to 2.3.4 expect 2.3.5. For a new feature expect 2.4.0. Ask “Prepare 2.4.0” to create or resume the PR. After a confirmed merge of a Harness feature, the agent can offer preparation once. Answer “Later” to defer. Resume by asking for the release when ready.

For a Harness export feature, link the originating PR, identify maintainers as its audience and show the first export command from its guide. For billing alerts, link the feature decision, identify finance operators and show how to enable alerts. If alerts require a rollout flag, say when operators gain access. Keep the internal finance-channel draft local until rollout and separate sending authorization. Maintenance can use technical notes alone. For older features choose notes only, existing guidance or deferral.

Public projects retain required hosted checks. Private projects run the local release report on the reference machine and verify it against the open PR. After independent approval, checks and merge, ask to publish the merged PR number. Verify the reported annotated tag, merge SHA and URL. A repeated request resumes partial publication. Installation and feature rollout are observed separately.

Feature planning, onboarding and discovery belong to issue 24. Release preparation reuses those decisions. [#24](https://github.com/versat-labs/versat-ai-harness/issues/24)

[CLI](../../../scripts/release/README.md)

## Operating stage

Publication alone leaves the stage unchanged. Before the first production target or real use, confirm the transition and require production evidence, even without a new tag. A staging test does not relax live obligations. Deployment requires separate authorization.

## Read and share the version notes

Reconcile the changes since the prior tag with `CHANGELOG.md`, including unusual commit titles. Explain impact, availability, required actions and useful links. Correct gaps or duplicates through ordinary review before preparation. [Export the merged section](../../../scripts/release/README.md#export-the-verified-version) to a staging copy of `docs/releases/<version>.md`. Check it against the preview and the published body. Keep derived files outside the routine release PR.

For personal and organization public repositories on [GitHub Free](https://docs.github.com/en/get-started/learning-about-github/githubs-plans), publish the reviewed notes through GitHub Releases with authorization. For [release-only notifications](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases), choose **Watch → Custom → Releases**. Enable email for watched activity in [notification settings](https://docs.github.com/en/subscriptions-and-notifications/get-started/configuring-notifications). Stars and account follows do not subscribe you to releases. Receipt depends on access and preferences. Elsewhere confirm that each feature is free. If uncertain, keep Markdown available to authorized readers, record the limitation and resolve any publication conflict with the owner.

For example, once the new Harness is adopted, tell maintainers “Plan the first successful action before development. Ask Codex to plan saved filters using [SDD](sdd-with-codex.md).” The operator links the verified notes for that version. Consolidate eligible items in one [production task](publish-product-documentation.md) for the product owner. A routine maintenance release ends with notes. GitHub notifications can occur independently of deployment or product mail.
