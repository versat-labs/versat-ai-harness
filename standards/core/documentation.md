# Documentation Standard

- Every repository MUST explain its purpose, owner, lifecycle and validation entry point.
- Architecture documentation MUST describe current reality, not only intended design.
- Significant structural decisions MUST be recorded as ADRs.
- Product changes MUST keep living specifications synchronized with implementation.
- Examples MUST be clearly distinguishable from normative requirements.
- Sensitive data, credentials and customer information MUST NOT be copied into documentation.

## Consumer documentation layout

Apply these defaults to new material where it is useful. The root README links to the actual entry points. During a reviewed adoption, an equivalent existing location MAY remain in use with working navigation. Do not create empty guides, placeholder directories or links to work that is not usable. Keep living documentation outside SDD dossiers.

| Path | Purpose |
| --- | --- |
| `README.md` | Repository orientation and links to maintained documentation. |
| `docs/user-docs/quickstart.md` | One representative first-use result when usable behavior needs explanation. An equivalent existing guide or README section can serve the same purpose. |
| `docs/user-docs/guides/` | Detailed feature or workflow guidance when the quickstart needs supporting material. Link to guides and reuse common setup. |
| `docs/architecture/overview.md` | Current system boundaries, dependencies and architecture. |
| `docs/architecture/decisions/` | New consumer ADRs. Reference these decisions in SDD by explicit repository-relative path. Existing ADR references and equivalent decision directories remain supported. |
| `docs/runbooks/` | Operation, deployment, incident and support procedures. |
| `docs/integrations/` | Details specific to integrations. |
| `docs/api/` | API conventions, contracts and references. |
| `docs/product/overview.md` | Product context for readers, linking to approved material they can access. Use `specs/product/overview.md` for the shared bootstrap discovery record. |

## Feature documentation

- When a change affects readers, planning MUST identify the audience, goal, purpose of the feature and living material to create or update. Internal changes without documentation impact require no dedicated guide or documentation task. Record why the guidance does not apply.
- A first-use guide MUST explain why and when to use the feature, prerequisites and preparation, one representative action and its observable result. Include relevant limits or recovery. Technical documentation MUST explain the rationale, contracts and operational effects that matter to its readers.
- Changes affecting documented usage MUST update the instructions and examples alongside implementation. Compare affected steps with observed results. Reuse adequate functional checks and report unavailable verification through the existing SDD evidence contract.
- Apply the [Language Standard](language.md). User guides and first-use documents use canonical English and aligned `.pt.md` and `.es.md` siblings. Update the three versions together, make language variants discoverable and preserve the meaning and observable results of examples.
- Apply the [Security](security.md) and [Licensing and Publication](licensing-publication.md) Standards. For publication planning and review, see the [user documentation and feature pages guide](../../docs/user-docs/guides/publish-product-documentation.md).

## Feature discovery and first use

For new or changed user workflows, identify the audience, value, discovery point, prerequisites, first meaningful action and observable result. Show returning users what moved at the familiar entry point and how to recover. Plan help where the user makes a decision, alongside the existing first-use guide. A clear label can suffice. Explain when existing cues suffice or there is no user impact. A CLI can use a command example.

- Prefer a brief benefit and an actionable empty state, example or setup step. Avoid click-through tours, forced overlays and repeated prompts.
- Choose the trigger and lifetime of each cue. Show a first-use introduction once per user and feature and keep instructions reachable. Repeat essential constraints before consequential actions and show outcomes or recovery afterward. Reserve banners for exceptional urgency, such as a critical outage. Specify the audience and removal condition. Routine announcements never warrant one.
- Put occasional field help behind a named trigger. Support keyboard, pointer and touch, dismissal and focus recovery. Hover alone is insufficient. Keep required constraints visible before submission.
- Where Home and useful starting actions exist, show one optional getting-started checklist automatically. Link to real tasks and allow independent navigation. Persist hiding per user across sign-ins and new items. Restore it from Settings without losing progress. Otherwise explain the applicable alternative.

## Release notes and product announcements

Keep chronological [changelog entries](coding.md#changelog) traceable. Derive one reader-facing Markdown document per version from the reviewed section. Cover changes, impact, actual availability, required actions and useful links. Keep sensitive attribution private. Apply the [release contract](git.md#routine-product-releases) and [publication guidance](../../docs/user-docs/guides/publish-product-documentation.md).

Create **one announcement preparation task per change if and only if** it introduces a relevant new feature, significantly improves the user experience or requires user action. Explain which audience benefits or must act. Multiple reasons still produce one task. A minor fix or routine maintenance meeting none of these criteria gets the applicable notes without any announcement task, draft or production follow-up.

Prepare copy during planning or implementation. Verify the benefit, timing, audience, operator, availability condition, a concrete call to action for each item and a link to the complete notes. If the version is undecided, identify how the operator will resolve and verify that link. Keep restricted drafts in approved storage.

Use the project's reviewed blog and mailing procedures independently. For qualifying releases, consolidate approved items by version and eligible audience. Record one separate operational task at rollout. Verify production access, destination permissions, final links and authorization before acting. Send at most one product announcement email per recipient and product version across all groups, rollout waves, manual lists and retries. Check the recipient and version before selecting items. If a pilot recipient already received that version, omit them from later mailings even when a new item becomes available. Use the updated post and contextual guidance for later items. If a required action is pending, plan the timing of the single email with the owner. Hold uncertain delivery for reconciliation. GitHub release subscriptions are independent of product mail. Neither merge nor publication establishes deployment or authorizes a product send.
