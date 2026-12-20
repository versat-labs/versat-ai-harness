# Archive change

Reconfirm the operating assumptions before relying on evidence. Keep publication, first use, promotion and service deployment separate from documentary closure.

Use to prepare documentary closure in the implementation branch/PR, or to confirm delivery read-only after merge. Read the [process](../process.md) and [metadata](../metadata.md). Archive storage is a documentary state; it is not proof of merge or deployment.

## Prepare documentary closure before merge

Prerequisites: authorized preparation, current planning approvals, no material blockers, completed tasks, consistent living specifications and actual passing required checks. Run `--change <change-id> --phase delivery` using the [SDD validator](../../validators/sdd/README.md). Failure or inability to verify blocks a readiness claim and the archival move for new delivery. An exact legacy exemption is not enough; migrate with real records before preparing delivery. For already merged legacy history, use the administrative procedure below.

1. Review the implementation and living specifications against the approved scope and recorded evidence. Preserve history, actual approval records, stable IDs and ADR links. Resolve unfinished required work; do not relabel it as future work merely to pass closure.
2. Move the unique dossier from `specs/changes/<change-id>/` to `specs/archive/<change-id>/` in the same working branch. Set Tasks `closure: prepared`. Keep evidence at stable locations and update affected repository links. Do not create a second copy or fabricate a merge record.
3. Recheck all affected references and rerun the applicable checks, including SDD delivery validation, on the resulting branch content. A changed plan/link that participates in a digest follows the normal reapproval rules; prefer stable references to avoid needless invalidation. Report readiness only after the final checks pass.
4. Before submitting the completed implementation for PR review or marking its draft ready, run `python validators/sdd/validate.py --root <project> --change <change-id> --phase delivery --require-archive` from the selected Harness root. Do not perform that remote action if this preflight fails or is unverified. Confirm that its unique dossier is in `specs/archive/<change-id>/`, Tasks has `closure: prepared`, living documentation remains outside the dossier and delivery validation passes on the resulting content. A package-wide validation pass alone does not establish that this preparation happened. Include the dossier path and validation result in the existing PR summary; no separate checklist file is needed. If a draft PR already exists and publication is authorized, use that same PR. Otherwise publish only when authorized. Keep PR review and final required CI checks as separate delivery requirements.

An unmerged archived dossier remains revisable in the same change and branch. Review fixes rerun the affected checks; material planning changes reopen the relevant gates and can move the dossier back to active storage with `closure: active`. Archive location/prepared closure enforces delivery eligibility, so a dossier with newly stale approvals or evidence fails until corrected. Do not treat the prior archival move as permission to bypass review.

## Confirm delivery after merge

When asked to check delivery, inspect actual Git/PR merge evidence and final check status read-only. Confirm the relevant branch/PR and distinguish merged, unmerged, failed and unverified. If evidence is unavailable, report that limitation; do not infer merge from `specs/archive/`, completed tasks, a proposal status or local validator success. Deployment remains a separate fact.

Merge brings code, living specifications and the dossier to the default branch together. No mandatory second branch, commit or PR is needed to write that the first PR merged. Do not require a self-referential final commit SHA in the dossier. Preserve recorded tested revisions/runs; the platform records the actual merge result.

Administrative migration/closure of existing changes can use a reviewed maintenance PR without recursively creating another functional SDD change. New behavior or an out-of-scope defect after delivery starts a new change ID. Preserve the delivered dossier's history.

When post-merge cleanup is requested or included in the authorized delivery scope, apply the resolved [Git Standard](../../standards/core/git.md#branch-and-worktree-cleanup) to remote branches, local branches and worktrees. Report what was retired or retained and any remaining dependency. A status-only request remains read-only.

## Relocate already merged legacy history

When authorized to correct historical storage, verify each legacy change's merge in the default branch and record the observed commit and evidence in its manifest entry using the [historical archive contract](../metadata.md#legacy-dossiers). Preserve dossier bytes, hashes and IDs; move the unique dossier to `specs/archive/` and update live incoming links. Preserve historical transcripts and validation logs as recorded.

Run package validation and the default SDD check after the move. Review the maintenance diff and merge evidence through the normal PR controls. Report the result as historical archival, with v2 readiness unverified. Do not synthesize planning approvals, change old task evidence or claim `closure: prepared`. Explicit implementation/delivery validation must continue to report `unable-to-verify` for these legacy dossiers. New delivery and resumed execution follow the current contract above.

## Handoff

Report dossier location, documentary closure, local validation results, PR/review status when observed, and the next authorized delivery step. Say “prepared for review/merge” before merge; say “merged” only with actual evidence. Do not silently perform merge or deployment.

## Current versus historical checks

Selected `--change <id> --phase delivery` performs live v3 snapshots before and after the move. The current dossier and storage container entries are excluded from its input snapshot, while other dossier files remain ordinary inputs if included. Stable evidence outputs need reviewed exclusions under broad input roots. No old pass is refreshed by changing a digest.

Repository inventory validates stored archive records without comparing obsolete scopes with current code. CI must also use the event's trusted PR-base/push-before baseline to run live checks for new/modified archive dossiers. A missing baseline or removed archive cannot silently produce a successful empty delivery selection. The baseline selects candidates; it is not proof of merge. Preserve historical bytes; the next functional change references retained behavior and reruns maintained regression tests against today's implementation.

For private adoption, follow the [candidate command and review procedure](../../docs/guides/project-validation.md#private-pre-pr-validation) for final archive submission. Ordinary selected delivery remains the pre-move prerequisite. Verify the current PR refs and separately required service evidence before reporting merge readiness.

After confirming the implementation PR actually merged, use the adopted project-release Skill to preview pending product changes. Offer preparation once when the preview identifies releasable work. A deferral ends the offer for this delivery. Resume an existing candidate on request.
