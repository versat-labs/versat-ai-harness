# Feature adoption · implementation verification

The approved feature-adoption Design R1 maps 38 acceptance scenarios and 22 retained cases to six required local checks. Tasks R1 holds the per-scenario assessments and digests. All checks used the same final input snapshot `b458db53ddee99c626f3f7243446a54e85822dc476e888ea0a76a48a9dda9379`. The dossier, local environment and declared output directory are outside that snapshot. Evidence records observations on synthetic data. No external publication, user delivery or remote check status is inferred.

## Automated checks

- **CHECK-001** passed on a disposable Git copy of the working tree against the original target `ceb4934975dd17006926d211b8f75376b88ff513`. The development branch had no committed delta from the target. The copy supplied the independent commit required by dependency validation. Compared input digests with the working tree. Ran `./scripts/validate/run.sh --quality-base ceb4934975dd17006926d211b8f75376b88ff513` with locked Python 3.11 dependencies, system TLS roots and the trusted advisory cache. The [output](full.txt) includes historical inventory warnings, 250 validator, 81 execution and 28 Skill tests, nine checked dependencies, lint, formatting and localized documentation. The inventory line for feature-adoption precedes recording assessments. The selected delivery check evaluates the completed record. The package.json diagnostic belongs to the unsupported-input test. All suites exited successfully.
- **CHECK-002** passed. Ran unittest discovery for `test_quality.py` and `test_release.py` under `tests/validators` and `test_product_release.py` under `tests/execution`. The [17 focused tests and export](focused.log.txt) preserved exact classification, merge and publication constraints. In a separate public ProductReleaseTests fixture, added two linked sections, pushed the feature to the local bare target, previewed and prepared 2.4.0, merged the fixture head and published through the simulated service. Replaced the checkout text, then ran the [documented extraction](../../../scripts/release/README.md#export-the-verified-version) twice with bytecode disabled. Both files matched the reviewed preview and published body byte for byte with one final newline.
- Retained the [initial rehearsal](attempt-1/focused-first.txt) where the operator omitted updating the simulated target after merge. The ancestry check stopped publication. After advancing that disposable ref the [next run](attempt-1/focused-bytecode.txt) matched the expected contents but isolated Python wrote a cache under the input tree. Moved the generated cache outside the checkout and reran the complete focused check with `-I -B`. The [prior snapshots](attempt-1/checks.json) preserve both earlier attempts. The new [check records](checks.json) cover the corrected revision. The example now disables bytecode. The fixture required no code change. The intermediate bytecode was the only transient difference during the first case C and did not participate in the synthetic SDD check.

## Supervised checks

Followed the [evaluation procedure](../../guides/skill-evaluations.md) and [fixture instructions](../../../tests/skills/cases/feature-adoption/README.md). The coordinator used one fresh-context native invocation per case in alphabetical order for each source revision. Limits were 600 seconds per case and 4,200 seconds overall, including review. Recorded intervals include preparation and independent artifact checks. The corrected run took 555 seconds through case G replay. Final editorial reconciliation followed in the same session within the review budget. No invocation was automatically retried. A second bounded set followed the correction described below. Fixture directories shared host permissions. Model identity, reasoning settings, complete tool traces and token usage were unavailable. The records preserve before manifests, observed changes, generated text and independent checks. A stage result establishes structural consistency only. No agent had a live publication assignment.

| Check | Run | Observed result |
| --- | --- | --- |
| CHECK-003 | [A](A.json) | Replayed planning on the two new files. First use, recurrence, named hints, keyboard and touch, visibility across accounts, urgent outage removal, recovery and first-gate stop all appear in the plan. |
| CHECK-003 | [B](B.json) | One preparation task covers the three independent triggers, excludes the spacing edit, supplies copy and leaves deployment to Operations. Checked synthetic upstream approvals before and after. |
| CHECK-003 | [C](C.json) | Existing help and routine notes suffice for the internal and layout edits. No campaign or extra guide. Replayed current Tasks for B and C. |
| CHECK-004 | [D](D.json) | The only output was a draft overview. Marketing CMS reused, deferred mailing confirmation assigned to Support, no implied adoption. |
| CHECK-004 | [E](E.json) | Existing product decisions and lock unchanged. Confirmed absence and conflicting instructions prompted different actions. |
| CHECK-005 | [F](F.json) | Independently replayed the feature, maintenance and empty previews. The simulated feature suggests 0.8.0 with a maintainer action after adoption. The typo suggests 0.7.1 with notes only. The empty fixture reports nothing to release. These numbers are synthetic. The local feature array was empty. The reviewer derived the suggestion from the change and guide, flagged missing links and deferred channel decisions to the owner. |
| CHECK-005 | [G](G.json) | Replayed billing against a disposable private consumer and verified the operational matrix below. |

Case A treats the combined filters and safer export workflow as a significant improvement. Its brief did not specify a minor move. A relocation alone with unchanged usage would stay in the notes, as in the approved requirements example. Confirm the significance of each item separately before retaining its call to action. Cases B and C exercise explicit routine exclusions. The synthetic planning outputs are proposals for review. No operator UI was available to exercise.

## Reader and distribution review

**CHECK-006** passed. See the [reader review](reader-review.md) and [localized link observations](readers.txt). The synthetic reader trees exercise how to handle a missing or restricted publication. They make no claim about a real CMS or consumer UI.

**Limits.** These are local implementation results. Independent platform checks and human PR review remain separate. No product account, subscriber address or external delivery evidence was used. The evidence was collected before [archive preparation](../../../specs/archive/feature-adoption/tasks.md#delivery).


## FIND-001 · release waves

The [first billing rehearsal](attempt-1/G.json) correctly consolidated eligible items within one wave but proposed another email to R when an additional item became available. This was a partial result for REQ-007 scenario 6. The [first set](attempt-1/) preserves the original seven outputs, provider digest, check times, successful automated runs and guide review. The first C agent reported a rejected task status before correcting its draft within the same invocation.

The correction in TASK-005 makes prior mailing history decisive for the whole version, including manual mailings. TASK-007 now explicitly asks for the later recipient set. The operator checks prior sends before grouping eligible items. If an email has already gone out, address new availability in the post and contextual help. An uncertain outcome blocks another send. After this change all six checks were repeated on fresh inputs, with a separate controlled A–G evaluation run.

| Independent replay of G | Expected eligible product emails |
| --- | --- |
| Simultaneous access | P gets filters, Q gets bulk editing, R gets both in a single message. |
| Pilot first | Only P and R get the pilot item. |
| General after confirmed pilot mail | Q gets the general item. P and R receive no second email for this release. |
| No rollout, denied authority or inaccessible notes | Hold each affected action. |
| Post succeeded, email acknowledgement missing | Keep the post. Reconcile the mailing before another attempt. |
| Completed distribution | Reuse the recorded outcome. |


The second rehearsal matched each outcome above. The copy is restricted to approved audiences in all four service combinations. Both manual paths use the same three complete variants and record handoff separately. The unverified legacy bullet needs editorial review before any release preparation.
