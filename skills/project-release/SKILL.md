---
name: project-release
description: Preview, prepare or resume a reviewed version release of the Harness or an opted-in consumer product. Use on demand or after a confirmed implementation merge when the maintainer wants to distribute merged work.
---

# Product release

Resolve the selected product checkout and its provider through `standards/index.yaml`, the applicable Git and testing standards, and the [operator procedure](../../scripts/release/README.md). Run the CLI shipped with that provider against the product root. Verify the consumer's exact provider even when the workspace also has a newer plugin installed. For an old provider or missing contract, explain the reviewed adoption step and stop before writes.

1. Run `preview`. Show the product, target SHA, prior tag, included commits and PR links, open candidate, recommended version and reason, dated notes and proposed files. Check all included work against the notes. Carry the maintainer's explicit version through the preview. For uncertain impact, ask for the compatibility decision. For missing or misleading notes, route a correction through ordinary review.
2. Inspect the linked PRs, SDD decisions or user guides for each user-facing feature. Use the language-matched [release guide](../../docs/user-docs/guides/product-release.md). Present audience, benefit, first action, availability and source or channel separately for each feature. Use a local feature-plan file for the CLI preview when helpful. Confirm staged rollout wording against the tracked notes. Legacy work can use notes, existing guidance or deferral. A maintenance-only release needs only the technical notes. Keep restricted draft content local. Sending any announcement is a separate action.
   Resolve the [Documentation Standard](../../standards/core/documentation.md#release-notes-and-product-announcements) and the project's latest reviewed communication decisions. Reconcile them with each audience. Follow the [operator procedure](../../scripts/release/README.md#reader-notes-and-announcement-handoff) for notes, free availability, consolidation and the production handoff. Report unresolved decisions and stop at the requested phase.
3. On an explicit release request, prepare the selected version once the version and scope are clear. A request for preview ends with the preview. After a confirmed delivery merge with substantive pending notes, offer release preparation once. A deferral or empty range ends that interaction. Resume an existing compatible PR. Present conflicts or an advanced base for review.
4. For a private candidate prepare on the reference machine. Share the report and digest returned by preparation through the restricted evidence channel, then verify them against the open PR. Retain independent service evidence. For a public candidate follow the product's required checks. With explicit authority to monitor and merge, follow the PR through independent approval and checks, re-read its head before the repository's normal merge, and fetch the final history. Preparation alone ends with the PR URL.
5. On authorized publication use `publish` on the merged PR, with the verified report for private products. Report the observed repository, visibility, annotated tag, peeled merge SHA and release URL. Re-enter this operation after an interruption. State installation or deployment status only when separately observed.

## Operating context

Resolve the selected index and compare stage, actual use, target and commitments with current evidence. Assess publication and promotion separately, flag changed inputs and preserve deployment authority. Verify the applicable release or functional evidence contract.
