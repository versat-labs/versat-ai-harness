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
