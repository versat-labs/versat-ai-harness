---
sdd_version: 3
change: feature-adoption
requirements:
  - id: REQ-001
    statement: SDD planning must establish how the affected user discovers a feature, understands its value and completes a first meaningful action.
    acceptance:
      - For a new feature, the plan identifies the audience, need, benefit, entry point, prerequisites, first action and observable success. It names the affected quickstart or other living guidance and records what a release operator can reuse, including the source, audience, availability and announcement decision.
      - For an existing workflow that moves or changes, the plan describes how returning users recognize the change at the familiar entry point, find the new action and recover from a relevant mistake or missing prerequisite.
      - For an already clear interaction, the plan may justify existing cues. For a purely internal change it records why user guidance or communication does not apply. Neither case requires a new guide, UI element or campaign by default.
  - id: REQ-002
    statement: The Harness must guide teams toward concise, accessible help at the point of use, with timing and repetition appropriate to the user need.
    acceptance:
      - For an empty screen or incomplete setup, the plan shows the benefit and a usable first step, example or configuration aid on the relevant screen. Users can continue independently without a tour, spotlight sequence or forced series of clicks.
      - For a first-visit introduction, the plan identifies the user, feature and trigger. After the first visit the introduction stays out of the way. Relevant instructions remain discoverable through the feature or guide.
      - For a recurring decision or consequential action, the plan justifies a short cue where it matters before acting or feedback immediately afterward. Returning users can still see essential constraints, results and recovery steps.
      - For occasional field explanations, the plan prefers an on-demand hint near the field. Users can open and dismiss it by keyboard and touch as well as pointer, without relying on hover alone. Essential information remains available before submission.
      - A routine feature introduction, release or promotion uses no banner. Only information of exceptional importance, such as an urgent disruption or emergency, can justify one. The plan explains the urgency, affected users and when to remove it.
  - id: REQ-003
    statement: For products with a Home screen and useful starting actions, the Harness must guide teams to plan an automatic, optional getting-started checklist.
    acceptance:
      - On an eligible user's first Home visit, a concise checklist appears automatically with actionable items leading to real tasks. Users can work in any order allowed by the product or ignore the list and use the product normally.
      - After one user hides the checklist, it stays hidden for that user across visits and sign-ins. Another user's visibility is unchanged. Restoring it from Settings brings it back on Home without resetting completed work.
      - When a feature fits an existing checklist, the plan considers updating that list without reopening it for users who hid it. A product without a suitable Home or meaningful list records the reason and uses its applicable first-use guidance.
  - id: REQ-004
    statement: Bootstrap and reviewed maintenance must record the blog CMS and mailing list infrastructure as independent product decisions.
    acceptance:
      - Given an existing brief or project context, the developer reuses each known decision and asks only about missing or conflicting information. The reviewable record identifies each service or its absence, intended audience, owner and applicable publication procedure without credentials or addresses.
      - A project without one or both services can proceed with the appropriate Markdown or manual alternative. A deferred or contradictory answer records a gap, owner and next step. No destination is silently assumed or provisioned.
      - Planning and release review reuse the latest reviewed decisions. Existing projects can adopt or revise them through maintenance without changing provider pins or reconfiguring services implicitly.
  - id: REQ-005
    statement: Maintainers must be able to derive one complete Markdown release notes document per version from a traceable chronological changelog.
    acceptance:
      - Reconcile the relevant changes since the previous release with CHANGELOG.md, including atypical commit subjects. Preserve history, source references, applicable Unreleased entries and existing exemptions. Surface missing or duplicate entries and conflicting rollout claims before release.
      - For a version containing features, fixes and technical work, the notes consolidate changes, impact, actual availability, required actions and useful links. Readers can distinguish pilot access from general availability. The review context retains the source and audience of each item without exposing restricted details.
      - The version document can be regenerated from the reviewed changelog without independently editing a second history. A generated documentation path such as docs/releases/<version>.md does not widen the routine PR beyond the exact version and changelog transformation. Additional tracked content follows ordinary review.
      - A maintenance-only version still has release notes. A legacy change without a plan can use existing guidance, notes alone or a documented deferral without a retrospective dossier. A missing record alone never triggers an announcement.
  - id: REQ-006
    statement: Where available free of charge, guide maintainers to publish the release notes on GitHub Releases and readers to subscribe to releases.
    acceptance:
      - For public repositories on GitHub Free under personal and organization accounts, the authorized operator publishes the full notes from the approved merged version section and verifies the tag, merge commit, URL and matching body. A retry reuses a matching publication and reports conflicts.
      - Readers can follow Watch → Custom → Releases and enable email for watched activity. They understand that repository access and personal preferences determine receipt. Watching differs from starring or following an account. No subscriber addresses are collected.
      - For other repository contexts verify free availability before recommending each GitHub feature. If unavailable or uncertain, retain accessible Markdown notes within the approved audience, record the limitation and avoid paid setup or unsupported subscription promises. Surface conflicts with an existing publication contract for review.
      - GitHub publication can trigger native notifications even for a release without a product announcement. Its URL establishes neither production rollout nor delivery of the product email.
  - id: REQ-007
    statement: Consumer SDD plans must include an announcement preparation task exactly when the change meets at least one of three adoption criteria.
    acceptance:
      - A relevant new capability such as saved searches qualifies on its own. The plan names who benefits and why.
      - A significant experience improvement such as replacing repeated manual entries with one bulk action qualifies even without a new feature.
      - A change requiring users to act, such as reconnecting an integration by a deadline, qualifies even when the change is small. The copy identifies the action, timing and consequence.
      - A minor cosmetic edit, ordinary fix or technical maintenance meeting none of the three criteria remains in the applicable changelog and release notes. It creates no announcement task, draft, operational follow-up or banner.
      - For qualifying work, draft the copy during planning or implementation. Before merge, the preparation task verifies the intended audience, benefit, availability, one concrete call to action per item, a reference to the complete release notes and the responsible operator. If the version is undecided, identify how the final link will be resolved and checked before publication.
      - When several changes qualify, consolidate approved copy once per release and audience. Multiple qualifying reasons for one item do not duplicate it. Exclude irrelevant or restricted items and prevent a recipient in overlapping segments from receiving duplicate product emails.
  - id: REQ-008
    statement: The existing SDD lifecycle must carry applicable adoption decisions into implementation and validation, supported by localized living guidance.
    acceptance:
      - A reviewer can trace each selected interaction and release decision from acceptance criteria through design, tasks and observed checks in the existing dossier. Relevant checks cover first and repeat use, errors and documented examples. Missing observations remain unverified.
      - A developer can follow maintained Harness and consumer examples covering a changed workflow, a notes-only release and a qualifying announcement. Updated user guides and UI copy have equivalent English, Portuguese and Spanish instructions and outcomes. Reviewers check applicable language versions, destinations and reader access.
      - Teams retain the existing quickstart or equivalent entry point and update affected usage alongside the feature. The four SDD artifacts, three human gates, shared template composition and exact provider adoption remain intact.
  - id: REQ-009
    statement: For releases with announcements, record a separate operational task to publish and distribute the approved copy when the product reaches production for the intended audience.
    acceptance:
      - Before merge, the plan identifies the operator, rollout condition, approved content source and publication steps. Future production execution is outside pre-merge completion. Neither a merge nor a GitHub Release alone authorizes or triggers posting or sending.
      - With both services, at verified rollout the authorized operator updates the consumer blog through its CMS and sends one consolidated email per eligible audience through its mailing list. Each item has a call to action and both materials link to the complete release notes.
      - With a CMS only, publish the blog post and provide the ready-to-use manual distribution handoff. Record that no mailing list send occurred.
      - With a mailing list only, make the announcement Markdown available to its intended readers under a dedicated documentation directory such as docs/announcements/ and send the consolidated product email. The Markdown is separate from the full release notes.
      - With neither service, make the dedicated announcement Markdown available and provide the manual handoff. The handoff includes a subject or headline, final copy, audience, timing, calls to action, verified notes link and suggested options such as social media, Slack or a private email list. Apply the same handoff requirements whenever mailing infrastructure is absent.
      - When a pilot is live but general rollout is pending, only eligible readers receive actionable content. Check authorization, production availability and access to each final link before acting. A failed service, unresolved link or missing approval leaves the affected step pending with a reason and next action. Never redirect restricted material to a public channel.
      - On resumption, reconcile blog or Markdown publication, email and manual handoff separately by version and audience. Reuse confirmed outcomes, retry only outstanding authorized actions and resolve ambiguous results with the owner. A prepared draft or manual handoff is never reported as sent email.
---

# Requirements

## Actors and context

The Harness guides developers and reviewers. Product teams own their interfaces, editorial decisions and delivery systems. Maintainers publish version notes. An authorized product operator publishes the announcement and handles distribution. A repository subscriber and a product user may be different people.

## Functional requirements

REQ-001 through REQ-003 address discovery and use. REQ-004 records the product context. REQ-005 and REQ-006 apply to each version. REQ-007 determines whether announcement work exists. REQ-008 connects these decisions to SDD. REQ-009 applies only when a release includes qualifying changes.

## Non-functional requirements

Keep help brief, accessible and proportional to the risk of misunderstanding. Avoid repeating the quickstart on screen. Keep private drafts, addresses, credentials and audience membership out of public records. Apply the project's existing access and language rules to each destination.

## Acceptance scenarios

A billing product introduces saved filters and moves its export action. An empty list offers “Save your first filter”. A short hint explains an optional date field on demand. Returning users find the export destination where the former action was located. A pre-export warning remains visible near the action whenever the export includes all accounts. A completed export provides a download link. Hiding the Home checklist leaves both actions available.

Suppose saved filters are a relevant new capability limited to a pilot. The export move is a minor layout adjustment that requires no user action. The release notes cover both. The pilot announcement explains the time saved and invites readers to “Save your first filter”. Other users receive no announcement for the layout adjustment. Neither change warrants a banner.

| Blog CMS | Mailing list | Authorized production action |
| --- | --- | --- |
| Available | Available | Publish the blog post and send the consolidated email. |
| Available | Absent | Publish the blog post and deliver the manual distribution package. |
| Absent | Available | Make the announcement Markdown accessible and send the consolidated email. |
| Absent | Absent | Make the announcement Markdown accessible and deliver the manual distribution package. |

## Constraints and assumptions

Use one editorial source for version history and release notes. Keep audience-specific copy separate. Public notes may precede rollout. Native GitHub subscriptions operate independently of the product mailing list. The proposed `versat-work` inbox belongs to that product and is outside this delivery guidance.
