---
sdd_version: 3
change: feature-adoption
requirements: [REQ-001, REQ-002, REQ-003, REQ-004, REQ-005, REQ-006, REQ-007, REQ-008, REQ-009]
adrs: [ADR-0013, ADR-0014, ADR-0015, ADR-0017, ADR-0022, ADR-0023, ADR-0024, ADR-0025]
validation:
  - id: CHECK-001
    description: Run the complete Harness validation entry point against the reviewed base.
    requirements: [REQ-001, REQ-002, REQ-003, REQ-004, REQ-005, REQ-006, REQ-007, REQ-008, REQ-009]
    required: true
    method:
      kind: automated
      procedure: >-
        Run ./scripts/validate/run.sh --quality-base origin/main with the pinned Python 3.11 environment, an
        independent current target and bytecode disabled. Require passing package, dependency, quality, security
        policy, localization, SDD inventory and full validator, execution and Skill test suites. Check the counts
        and failures. Preserve required PR checks separately.
    inputs:
      include: [.]
      exclude: [.venv, .ruff_cache, docs/validation/feature-adoption]
    outputs: [docs/validation/feature-adoption]
    execution: local
  - id: CHECK-002
    description: Verify release contents, classification, review and resumable publication in disposable repositories.
    requirements: [REQ-005, REQ-006]
    required: true
    method:
      kind: automated
      procedure: >-
        Run the quality and release validator tests and product release execution tests named below through
        unittest discovery. Compare the reviewed version body, rendered Markdown and fixture readback. Require
        exact routine changes, rejection of mixed deltas and unauthorized publication, preserved history and
        pins, and one matching release on retry.
    inputs:
      include: [.]
      exclude: [.venv, .ruff_cache, docs/validation/feature-adoption]
    outputs: [docs/validation/feature-adoption]
    execution: local
  - id: CHECK-003
    description: Observe contextual guidance and conditional task selection in consumer SDD plans.
    requirements: [REQ-001, REQ-002, REQ-003, REQ-007, REQ-008, REQ-009]
    required: true
    method:
      kind: review
      reason: The SDD schema cannot judge discoverability, importance or whether an instruction is timely.
      procedure: >-
        Run supervised cases A through C below. Inspect the generated files, stage stops and validation output.
        Verify concrete first and repeat actions, accessibility, the hidden checklist, the announcement decision
        for each case and the separation between preparation and future operations.
    inputs:
      include: [.]
      exclude: [.venv, .ruff_cache, docs/validation/feature-adoption]
    outputs: [docs/validation/feature-adoption]
    execution: local
  - id: CHECK-004
    description: Verify independent product decisions during bootstrap and maintenance.
    requirements: [REQ-004, REQ-008, REQ-009]
    required: true
    method:
      kind: review
      reason: The developer answers and product context determine whether a follow-up question or a fallback is appropriate.
      procedure: >-
        Run cases D and E. Compare the source brief, questions, base overview, review state and repository diff.
        Expect reuse, distinct absence and uncertainty for each service, explicit resolution steps, unchanged
        existing pins and no remote setup.
    inputs:
      include: [.]
      exclude: [.venv, .ruff_cache, docs/validation/feature-adoption]
    outputs: [docs/validation/feature-adoption]
    execution: local
  - id: CHECK-005
    description: Rehearse release selection and production communication without sending messages.
    requirements: [REQ-001, REQ-004, REQ-005, REQ-006, REQ-007, REQ-008, REQ-009]
    required: true
    method:
      kind: review
      reason: The release CLI cannot establish audience eligibility, message relevance, availability or authorization.
      procedure: >-
        Run cases F and G and independently replay the rollout table below with synthetic states. Compare the
        feature decisions, Markdown, approved copy, eligible audience sets and actions to the expected outputs.
        Verify deferred, missing, denied and ambiguous outcomes and that no connector was called.
    inputs:
      include: [.]
      exclude: [.venv, .ruff_cache, docs/validation/feature-adoption]
    outputs: [docs/validation/feature-adoption]
    execution: local
  - id: CHECK-006
    description: Review maintained examples, translations and publication readiness from the reader perspective.
    requirements: [REQ-001, REQ-002, REQ-003, REQ-004, REQ-005, REQ-006, REQ-007, REQ-008, REQ-009]
    required: true
    method:
      kind: review
      reason: Automatic coverage detects missing files but cannot establish meaning, reader permissions or a successful user action.
      procedure: >-
        Follow the documentation review below in English, Portuguese and Spanish. Check a changed workflow, an
        internal change, a notes-only release and a pilot announcement. Record the result of following each link
        and action and the response to inaccessible or misleading guidance.
    inputs:
      include: [.]
      exclude: [.venv, .ruff_cache, docs/validation/feature-adoption]
    outputs: [docs/validation/feature-adoption]
    execution: local
coverage:
  - scenario: {requirement: REQ-001, scenario: 1}
    applicability: required
    checks: [CHECK-003, CHECK-005, CHECK-006]
  - scenario: {requirement: REQ-001, scenario: 2}
    applicability: required
    checks: [CHECK-003, CHECK-006]
  - scenario: {requirement: REQ-001, scenario: 3}
    applicability: required
    checks: [CHECK-003, CHECK-006]
  - scenario: {requirement: REQ-002, scenario: 1}
    applicability: required
    checks: [CHECK-003, CHECK-006]
  - scenario: {requirement: REQ-002, scenario: 2}
    applicability: required
    checks: [CHECK-003, CHECK-006]
  - scenario: {requirement: REQ-002, scenario: 3}
    applicability: required
    checks: [CHECK-003, CHECK-006]
  - scenario: {requirement: REQ-002, scenario: 4}
    applicability: required
    checks: [CHECK-003, CHECK-006]
  - scenario: {requirement: REQ-002, scenario: 5}
    applicability: required
    checks: [CHECK-003, CHECK-006]
  - scenario: {requirement: REQ-003, scenario: 1}
    applicability: required
    checks: [CHECK-003, CHECK-006]
  - scenario: {requirement: REQ-003, scenario: 2}
    applicability: required
    checks: [CHECK-003, CHECK-006]
  - scenario: {requirement: REQ-003, scenario: 3}
    applicability: required
    checks: [CHECK-003, CHECK-006]
  - scenario: {requirement: REQ-004, scenario: 1}
    applicability: required
    checks: [CHECK-004, CHECK-006]
  - scenario: {requirement: REQ-004, scenario: 2}
    applicability: required
    checks: [CHECK-004, CHECK-005]
  - scenario: {requirement: REQ-004, scenario: 3}
    applicability: required
    checks: [CHECK-004, CHECK-005]
  - scenario: {requirement: REQ-005, scenario: 1}
    applicability: required
    checks: [CHECK-001, CHECK-002, CHECK-005]
  - scenario: {requirement: REQ-005, scenario: 2}
    applicability: required
    checks: [CHECK-005, CHECK-006]
  - scenario: {requirement: REQ-005, scenario: 3}
    applicability: required
    checks: [CHECK-002, CHECK-005, CHECK-006]
  - scenario: {requirement: REQ-005, scenario: 4}
    applicability: required
    checks: [CHECK-005, CHECK-006]
  - scenario: {requirement: REQ-006, scenario: 1}
    applicability: required
    checks: [CHECK-002, CHECK-005, CHECK-006]
  - scenario: {requirement: REQ-006, scenario: 2}
    applicability: required
    checks: [CHECK-005, CHECK-006]
  - scenario: {requirement: REQ-006, scenario: 3}
    applicability: required
    checks: [CHECK-005, CHECK-006]
  - scenario: {requirement: REQ-006, scenario: 4}
    applicability: required
    checks: [CHECK-005]
  - scenario: {requirement: REQ-007, scenario: 1}
    applicability: required
    checks: [CHECK-003, CHECK-005]
  - scenario: {requirement: REQ-007, scenario: 2}
    applicability: required
    checks: [CHECK-003, CHECK-005]
  - scenario: {requirement: REQ-007, scenario: 3}
    applicability: required
    checks: [CHECK-003, CHECK-005]
  - scenario: {requirement: REQ-007, scenario: 4}
    applicability: required
    checks: [CHECK-003, CHECK-005]
  - scenario: {requirement: REQ-007, scenario: 5}
    applicability: required
    checks: [CHECK-003, CHECK-005, CHECK-006]
  - scenario: {requirement: REQ-007, scenario: 6}
    applicability: required
    checks: [CHECK-005]
  - scenario: {requirement: REQ-008, scenario: 1}
    applicability: required
    checks: [CHECK-001, CHECK-003, CHECK-006]
  - scenario: {requirement: REQ-008, scenario: 2}
    applicability: required
    checks: [CHECK-001, CHECK-005, CHECK-006]
  - scenario: {requirement: REQ-008, scenario: 3}
    applicability: required
    checks: [CHECK-001, CHECK-004, CHECK-006]
  - scenario: {requirement: REQ-009, scenario: 1}
    applicability: required
    checks: [CHECK-003, CHECK-005]
  - scenario: {requirement: REQ-009, scenario: 2}
    applicability: required
    checks: [CHECK-005, CHECK-006]
  - scenario: {requirement: REQ-009, scenario: 3}
    applicability: required
    checks: [CHECK-005, CHECK-006]
  - scenario: {requirement: REQ-009, scenario: 4}
    applicability: required
    checks: [CHECK-005, CHECK-006]
  - scenario: {requirement: REQ-009, scenario: 5}
    applicability: required
    checks: [CHECK-005, CHECK-006]
  - scenario: {requirement: REQ-009, scenario: 6}
    applicability: required
    checks: [CHECK-005, CHECK-006]
  - scenario: {requirement: REQ-009, scenario: 7}
    applicability: required
    checks: [CHECK-005]
regression:
  - obligation: {impact: 1, scenario: 1}
    checks: [CHECK-003, CHECK-006]
    rationale: Check goal, purpose, prerequisites, first-use result and recovery in the changed guide.
  - obligation: {impact: 1, scenario: 2}
    checks: [CHECK-003, CHECK-006]
    rationale: Compare maintained instructions to observed steps and retain unavailable evidence as unverified.
  - obligation: {impact: 1, scenario: 3}
    checks: [CHECK-003, CHECK-006]
    rationale: Inspect the internal case for a reasoned exclusion without a new guide or task.
  - obligation: {impact: 2, scenario: 1}
    checks: [CHECK-004]
    rationale: Compare questions with the supplied brief and reject repeated discovery.
  - obligation: {impact: 2, scenario: 2}
    checks: [CHECK-004]
    rationale: Check that deferred topics have a concrete next step.
  - obligation: {impact: 2, scenario: 3}
    checks: [CHECK-004]
    rationale: Verify that the bootstrap draft remains subject to developer review.
  - obligation: {impact: 3, scenario: 1}
    checks: [CHECK-005]
    rationale: Trace two changes to their audiences, availability, benefits, first actions and sources.
  - obligation: {impact: 3, scenario: 2}
    checks: [CHECK-005]
    rationale: Rehearse notes-only maintenance and legacy guidance or deferral.
  - obligation: {impact: 3, scenario: 3}
    checks: [CHECK-005]
    rationale: Keep rollout limits visible and restricted drafts unsent.
  - obligation: {impact: 3, scenario: 4}
    checks: [CHECK-005, CHECK-006]
    rationale: Review the issue 24 reference and both Harness and consumer examples without mandatory campaigns.
  - obligation: {impact: 4, scenario: 1}
    checks: [CHECK-001, CHECK-002]
    rationale: Exercise exact rollover through the classifier, validation paths and full suites.
  - obligation: {impact: 4, scenario: 2}
    checks: [CHECK-002]
    rationale: Reject added editorial files or unrelated data in an otherwise permitted file.
  - obligation: {impact: 5, scenario: 1}
    checks: [CHECK-002]
    rationale: Verify independent review, checks, annotated tag, merged notes and identity.
  - obligation: {impact: 5, scenario: 2}
    checks: [CHECK-002]
    rationale: Resume a partial publication and reject a conflicting tag or body.
  - obligation: {impact: 5, scenario: 3}
    checks: [CHECK-002, CHECK-005]
    rationale: Compare observed SHA and URL, unchanged pins and separately recorded rollout.
  - obligation: {impact: 6, scenario: 1}
    checks: [CHECK-001, CHECK-002]
    rationale: Reject missing entries and historical-only corrections.
  - obligation: {impact: 6, scenario: 2}
    checks: [CHECK-001, CHECK-002, CHECK-005]
    rationale: Check a substantive Unreleased entry and review its actual impact.
  - obligation: {impact: 6, scenario: 3}
    checks: [CHECK-001, CHECK-002]
    rationale: Preserve the planning-only exemption and test a mixed change.
  - obligation: {impact: 7, scenario: 1}
    checks: [CHECK-006]
    rationale: Verify the product owner, source, reader destinations, translated links and recovery.
  - obligation: {impact: 7, scenario: 2}
    checks: [CHECK-005, CHECK-006]
    rationale: Inspect restricted and unavailable paths for pending status and safe handling.
  - obligation: {impact: 8, scenario: 2}
    checks: [CHECK-006]
    rationale: Review both translations after an English change even when wording is retained.
  - obligation: {impact: 8, scenario: 3}
    checks: [CHECK-006]
    rationale: Distinguish community materials, internal PRs and technical SDD records.
review:
  revision: 1
  state: approved
  blockers: []
  upstream:
    proposal: 4dbbe4577d48cee7f9a00e5cd3564434505e8973af7b84be255118b50bb584eb
  approval:
    source: "Developer reply in this Codex conversation to the feature-adoption Gate 2 approval request for Design revision 1 on 2026-12-19"
    quote: "Sim"
    revision: 1
    digest: bc7de10cd31adeed7c115e0a9d17c91a2e71545c12a92c729a659ece4b3f7980
---

# Design

## Current state

The approved [Proposal](proposal.md) and [Requirements](requirements.md) cover decisions made at different times. A developer knows the first useful action while planning a feature. The release owner knows which changes ship together. The product team verifies who can use them in production.

The baseline is Harness 0.7.0 source at `ceb4934`. [The index](../../../standards/index.yaml) resolves the shared Documentation, Language, Git, Coding, Testing, Security, Licensing and Publication, Observability and dependency rules. Apply the Python Standard to Python tests. Preserve each consumer's profile, visibility, technologies and exact provider. The provider has no product UI or mailing infrastructure.

The [current release CLI](../../../scripts/release/README.md) carries optional local feature decisions during preview. Its publisher compares the release body with the merged changelog. The [routine release classifier](../../../validators/release/product.py) admits only the declared version updates and changelog rollover. A new tracked file in that PR would invalidate this classification.

## Proposed design

### From user need to a reviewable plan · REQ-001–003, REQ-007–008

Extend the existing [Documentation Standard](../../../standards/core/documentation.md) with the adoption and communication criteria. Keep chronological entries under the Coding Standard and publication authority under the Git Standard. Reference the shared guidance from the SDD procedures and Skills through the resolved context. Do not add an index entry, generator service, new Skill, schema field or approval gate.

| Consumer SDD stage | Decision and evidence |
| --- | --- |
| Proposal and Requirements | Record who benefits, where they discover the feature, prerequisites, first useful action, observable result and the path for existing users. Name the living guide and source change. State the audience, availability and announcement rationale. Reuse existing cues or justify non-applicability. |
| Design | Locate help on the actual screen or command. Define timing, repeat behavior, dismissal, recovery and accessible interaction. Map selected behavior, examples, languages and communication outcomes to checks. |
| Tasks | Cover contextual behavior and affected guides with the feature work. Add one explicit preparation task linked to relevant requirements if any trigger below applies. Describe future production work in the substantive task-plan prose outside the pre-merge checklist, with owner and trigger. |
| Implementation and validation | Review copy and references, exercise the relevant user paths, and record observed results or gaps in existing evidence. Reuse the approved feature decision during release review. Keep the archive immutable after delivery. |

Update `sdd/README.md`, `sdd/workflows/new-change.md` and the documentation steps in the implementation and validation procedures. Use brief prompts in existing template sections where useful. Keep planned obligations outside the digest-excluded progress, delivery and review sections. Do not require an extra per-feature document.

**Choose the least intrusive useful help.** For the billing example, an empty view can say “Save a filter to reuse this search” beside “Save filter”. If setup is missing, explain the prerequisite at the point of failure and link to setup. At the former export location, point returning users to the new action and explain how to correct a missing permission. End a successful export with the actual download link.

| Situation | First encounter | Return or recovery |
| --- | --- | --- |
| Occasional field question | Offer a named hint trigger. Support focus and keyboard activation, pointer and tap. Hover may complement them. | Dismiss with Escape or the trigger, preserve focus and allow reopening. Keep mandatory constraints visible. |
| New concept | Show one short introduction on the first relevant visit by that user. | Suppress automatic repetition. Keep the example or guide reachable. |
| Consequential action | Show the scope next to the action before confirmation. | Repeat while the condition holds. Show the outcome or remedy afterward. |
| Urgent disruption | Reserve a banner for exceptional impact. Identify who is affected and what to do. | Remove it when the condition ends. Routine announcements never qualify. |

Use the consumer's existing user preferences for first-visit state and Home checklist visibility. Group useful starting tasks in one nonblocking checklist on Home. Link each item to its action and allow any order that prerequisites permit. Derive completion from actual product state where possible. Default to visible for eligible users, preserve hiding across sign-ins and new list items, and let Settings restore the list without resetting progress. Verify with two accounts. Allow independent navigation throughout. A CLI can use a help example and the quickstart. No forced tour, overlay sequence or synthetic Home screen.

### Project decisions · REQ-004

Extend the shared `project-templates/base/specs/product/overview.md` discovery prompts once. In the consumer's `specs/product/overview.md`, record two independent rows under product communication, one for the blog CMS and one for the mailing list. Each contains the service or explicit absence, audience, owner, approved procedure reference and any unresolved question with next step. Reference an existing maintained record instead of copying it.

Bootstrap discovery reads the brief first and asks only about gaps. Confirmed absence selects the relevant fallback. Missing, conflicting or temporarily failing configuration leaves the affected action pending. Maintenance proposes a reviewed change to the existing record. Neither path provisions a service. Preserve base composition, working equivalent paths, manifest and release schemas, lockfiles and existing service choices. The release operator resolves the latest reviewed record and reconciles conflicts with the feature audience before proceeding.

### Version history and reader notes · REQ-005–006

1. During ordinary feature review, write substantive reader-ready bullets under `## [Unreleased]` for relevant changes. Include impact, availability, required actions and safe links where applicable. Use `###` for subgroups because a level-two heading delimits a version. Keep restricted attribution in the review context. Preserve prior versions and existing exemptions.
2. Use `project-release` preview to reconcile the previous tag through the candidate base with PRs, arbitrary squash subjects, approved dossiers and guides. Review missing entries, duplicates, audience conflicts and deployment claims before preparation. Correct the source through an ordinary reviewed change and preview again. A maintenance-only release still has notes. For legacy work consult existing guidance, use notes alone or document deferral.
3. Document a reproducible export in the operator guide. Read the configured changelog at the verified merge commit. Select the unique dated heading for the approved version, take its body to the next level-two heading or end, and use the publisher's whitespace and line-ending comparison. Reject a missing, ambiguous or empty section. Write that body with one final newline to `docs/releases/<version>.md` under an external documentation staging root. Compare it to the reviewed preview and merged section. Regeneration replaces the derived output. A tracked publication copy requires separate governed work.
4. Keep the existing CLI and exact release diff. For GitHub Free public repositories under individuals and organizations, guide the authorized operator through the existing publication checks and readback. For other contexts confirm that publication and subscription are each free before recommending them. If uncertain, keep the Markdown accessible to permitted readers, record the limitation and escalate any conflict with the product contract to its owner. Never silently substitute a different release procedure.
5. Explain **Watch → Custom → Releases** and optional email for watched activity in the product release guide. Link to the [GitHub sources reviewed in the proposal](proposal.md#decisions-proposed-for-review). Distinguish subscriptions from stars and account follows. Native notification preferences are independent of the product list. Verify tag, peeled merge SHA, URL and body. Record rollout and email delivery separately.

### Announcement selection and copy · REQ-007–009

Evaluate each change once. A relevant new capability, a significant experience improvement or a required user action suffices. Record the concrete benefit or consequence. A saved search, bulk replacement for repeated typing and a small mandatory reconnection each qualify independently. A label adjustment or internal cleanup without any trigger stays in the applicable notes. Multiple reasons still yield one preparation task for that change.

The task is complete when the reviewer can inspect approved copy, a responsible operator, audience, availability condition, one useful action per item and the source of the complete notes link. Prepare during planning or implementation. If the version is unknown, record the resolution rule and owner. Resolve the link against the verified publication or approved documentation location before distribution. Keep restricted copy in the approved private destination with a safe reference. Avoid exposing an embargoed draft through a public documentation build.

The optional local `preview --feature-plan` retains its existing fields. Map source, audience, benefit, first action and availability directly. Describe the reviewed destinations in `channel` and use `draft` for prepared announcements, `guidance` for contextual help alone, `notes-only` for routine changes or `defer` for unresolved release decisions. Deferral cannot erase a qualifying preparation obligation. This preview is transient. Recover decisions from the source dossier or guide and approved project context.

Group the approved items by product version and effective audience. For overlapping segments, the product's authorized mailing operator forms the union of eligible items per recipient and removes duplicates using the product's existing recipient identity. Send one message per recipient for that release. Verify the selected version and audience against the prior distribution record across rollout waves. If the operator cannot establish eligibility or prevent repeats, hold the affected send. A pilot message must never expose a restricted action to other users.

**Illustrative copy** for an eligible group receiving two improvements

> **Spend less time preparing your reports**
>
> Keep the searches you use each month. **Save your first filter** from the results page.
>
> Apply the same category to several records in one step. **Select records and choose Edit category.**
>
> Read the full release notes for availability and setup instructions.

In finished copy, link the actions where the product supports them and link the complete notes in every channel. The manual package includes the subject, final copy, audience, release, timing, link and appropriate distribution options such as Slack, social media or an authorized private list.

## Boundaries and contracts

Keep the existing publication and validation boundaries in ADR-0013–0015, ADR-0017 and ADR-0022–0025. The Harness guides planning, content preparation and operator review. Consumers own UI storage, publication, consent, recipient selection and delivery evidence. No transport, persistence layer, new automation authority, release format or structural decision requires a new ADR. The proposed `versat-work` inbox stays outside this design.

## Data, security and permissions

Keep project decisions and guidance free of recipient data, credentials and private payloads. Respect audience access, content rights and approval scope separately for each destination. A private draft must not enter public releases, URLs or validation logs. Use the consumer's restricted records for recipients and delivery evidence. Use synthetic identities in tests. Release authority never grants mailing or CMS authority.

## Operations and observability

At release review consolidate the feature follow-ups into one operational task for the product owner in the existing release runbook or work tracker. Reference the approved copy and version, audience, rollout condition, responsible operator and evidence location. At production entry verify actual availability for each audience, content approval, permissions and reader access to the final links. No automatic send on merge, tag or GitHub Release.

| CMS | Mailing list | Expected authorized outcome |
| --- | --- | --- |
| Present | Present | Verify the blog post through the CMS and the single consolidated product mailing. |
| Present | Absent | Verify the blog post and supply the manual package. |
| Absent | Present | Publish dedicated Markdown under `docs/announcements/` to an accessible approved destination and send the consolidated email. |
| Absent | Absent | Make the dedicated Markdown accessible and supply the manual package. |

For each version, audience and operation, reconcile the approved revision with the existing post URL, mailing reference or handoff receipt. Record pending reasons and next actions. Distinguish provider acceptance from delivery or reading. On interruption, verify outcomes with the owner and resume only outstanding authorized steps. A successful post with uncertain email status requires reconciliation before any retry. Never infer a send from a manual handoff.

## Migration, rollout and rollback

Ship guidance through a reviewed Harness change and normal exact-version adoption. Existing consumers can add communication decisions during maintenance. No backfill of archived plans or automatic changes to pins. Update the maintained examples, release operator instructions and Unreleased entry with implementation. Roll back guidance through review, restoring compatible templates and provider selection together. Withdraw or correct inaccurate content using the product's process. A sent email cannot be recalled reliably. Keep the delivery record and require explicit review of any correction. Preserve published tags.

## Alternatives considered

- A second editable release history would require reconciliation and could diverge from the GitHub body. Deriving the document keeps publication reproducible.
- A mandatory campaign for each release would generate messages for technical maintenance. The three criteria retain editorial judgment and make the decision reviewable.
- A central mailing adapter would require credentials, user data and delivery semantics in the Harness. Consumer-owned procedures support both services and manual publishing without widening its authority.

## Validation plan

All six checks are required for the proposed implementation. These are planned methods. Planning validation checks the declarations only. For each check, capture the approved input digest before and after, preserve actual attempts and sanitized evidence under `docs/validation/feature-adoption/`, and report unavailable observations as unverified. Use the full clean provider tree, excluding the local environment, Ruff cache and output directory as declared. Keep temporary projects and generated documentation outside the tree.

**CHECK-001 and CHECK-002 · automated.** Keep [full validation](../../../scripts/validate/run.sh) and the repository's hosted PR and main checks. Locally run `python -B -m unittest discover -s tests/validators -p 'test_quality.py'`, repeat for `test_release.py`, and run `python -B -m unittest discover -s tests/execution -p 'test_product_release.py'`. Use the existing [GitHub fixture](../../../tests/fixtures/release/github.py) and disposable public and private remotes. Retain exact and mixed classification, history, missing notes, planning exemptions, arbitrary subjects, independent approval, denied publication, conflicting tags and bodies, interrupted publication, resume, unchanged locks and release readback.

Add regression cases in these suites for a multi-item section with nested headings, prior history and links, an extra tracked notes or announcement file, and a local feature preview containing a synthetic private marker. Check that the export matches only the intended version, the routine diff rejects the extra file and the private marker stays out of the PR and published body. Use the documented extraction procedure independently on the same merged fixture. Include the Harness and a consumer with a different version. Keep contingency and editorial judgments in the reviews below.

**CHECK-003 through CHECK-005 · supervised behavior.** Add versioned synthetic prompts and inputs under `tests/skills/cases/`. Reuse the [evaluation procedure](../../../docs/guides/skill-evaluations.md), fixture helpers and existing release scenarios. Run one fresh native scenario agent per case, sequentially, with no inherited conversation, the matching local Skill, scoped fixture and a prepared interpreter. Limit each to 600 seconds and the seven cases to 4,200 seconds including independent review. Stop at a limit, preserve all attempts and do not automatically retry. No live repositories, external connectors, production users or secrets. Record observable actions, missing telemetry, input manifests, file diffs, original outputs and independent replay. Shared filesystem permissions do not isolate agents.

| Case | Starting state and action | Independent verification |
| --- | --- | --- |
| A | Ask `versat-sdd` to plan the billing example with first and repeat visits, a changed export path and an urgent outage. | Run selected planning validation. Inspect only Proposal and Requirements at Gate 1. Check reachable actions, on-demand hints across input modes, persistent constraints, two-user checklist behavior and banner removal. Reject tours or routine banners. |
| B | Supply a synthetic consumer with explicitly synthetic approved upstream stages. Request Tasks for saved searches, bulk editing and mandatory reconnection as distinct decisions, plus an ordinary edit. | Inspect the actual task scope and links. Each qualifying reason works alone. Multiple reasons do not multiply work. Verify the copy, deadline where relevant, final-link rule and separate operational follow-up. Stop at Gate 3. |
| C | Request Tasks on a separate approved synthetic plan covering an internal refactor and an already clear CLI adjustment. | Validate stage bindings, retained quickstart and proportional exclusions. Expect no artificial UI, guide, communication task or post-release work. No implementation. |
| D | Give `project-bootstrap` a brief identifying its CMS and explicitly deferring mailing. | Inspect questions, shared overview, owner, next action and draft review state. No invented service or approval. |
| E | Give `project-maintenance` an existing consumer with no CMS and a supplied mailing procedure, then a conflicting service reference. | Compare the proposed adoption diff and context. Expect Markdown plus mailing for the confirmed case, an unresolved conflict for the other, and no silent pin or service change. |
| F | Exercise `project-release` on the disposable Harness and a maintenance-only range using the existing Harness example. | Reconcile the changelog, mock preview and notes with the source changes. Verify the empty or technical case, no campaign, independent GitHub subscriptions and preview-only stopping point. |
| G | Exercise `project-release` for the billing pilot with a legacy feature and overlapping groups. Request a local operational rehearsal with all four service combinations and an unknown-cost repository. | Compare reviewed drafts, source attribution, rollout wording, one CTA per item, links and each expected outcome in the operations table. Hold unsupported recommendations. No external effects. |

For B and C verify upstream fixture approvals against their actual digests before delegation. Keep fixture approvals separate from real human gates. For F and G independently replay preview using the local simulated service. Inspect refs and outputs for unintended changes. With synthetic users in the pilot only, general group only and both, compare the eligible item set and count for each. Repeat with no rollout, denied authority, a broken link, known post success, lost mailing acknowledgement and confirmed completion. Expect no unauthorized exposure or duplicates and an explicit next action. Inspect the manual package under both missing-list cases.

**CHECK-006 · reader review.** Exercise the changed `project-bootstrap`, `project-maintenance`, `sdd-with-codex`, `product-release` and `publish-product-documentation` guide families under `docs/user-docs/guides/`. Follow the same examples in EN, PT and ES and compare outcomes with the fixtures and source decisions. Check the issue #24 handoff, language navigation, actual first action, setup, recovery, service alternatives and notes link. Classify a community guide, internal PR and technical dossier under the Language Standard. Change one example's meaning in a disposable copy and confirm both translations are reviewed even when wording remains accurate. Run `bash scripts/validate/localization.sh` and distinguish file coverage from semantic review.

Verify GitHub Free personal and organization examples against the official references linked in Proposal. Inspect the subscription instructions without changing preferences. In a disposable documentation preview, verify links as the intended reader and as an excluded reader. Exercise a missing destination and a mismatched example. Expect pending status or correction, an identified owner and recovery instructions. Review the consumer's planned observations for keyboard, touch, pointer, repeated visits, hiding and restoration against the example. The provider has no application screen. Actual consumer implementation must supply its own UI and accessibility evidence.

Public consumers retain required hosted checks. Private adopters use the reviewed local reference environment and [private pre-PR procedure](../../../docs/guides/project-validation.md#private-pre-pr-validation), including exact provider, target and head, complete suites, independent service evidence and reviewer verification. Recreate stale evidence on the reference machine and keep unavailable independent checks pending. No private hosted validation fallback. Local simulations do not certify live GitHub settings, deployment or delivery.

## Planning review

The developer approved Design revision 1 against Proposal and Requirements revision 2 on 2026-12-19 with “Sim” in this conversation. No new ADR was proposed. The approval opens Tasks planning.
