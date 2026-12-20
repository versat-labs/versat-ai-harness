# Validation and evaluations

[English](validation-and-evaluations.md) | [Português](validation-and-evaluations.pt.md) | [Español](validation-and-evaluations.es.md)

Choose the check for the repository and outcome you need: Harness package consistency, consumer application suites or supervised Skill behavior. Prepare Python 3.11+ and the selected provider’s validation dependencies; application dependencies are separate.

## Try it

Example request; replace the change ID or supply the actual project inputs:

```text
Use $versat-sdd to validate <change-id> against its approved plan. Report actual evidence and gaps. Do not fix product files under this validation-only request.
```

## Expected result

In the Harness root, `./scripts/validate/run.sh --quality-base origin/main` checks the package, SDD records and maintained regressions. It does not run another project’s application tests. Consumer execution and supervised evaluation described in the specialized guides are unreleased source capabilities: use an exact provider containing them and follow their adoption prerequisites. Full required suites, targeted runs and supervised observations have different evidence limits.

## Recovery and limits

Expect pass, fail or unable-to-verify with actual counts/results and tested inputs. Preserve failed attempts; missing access, empty tests or unavailable observations cannot establish success. Assess every acceptance and retained regression obligation; structural success cannot prove semantic acceptance, human identity or remote merge.

## Private and public validation

For a private project, use the prepared reference machine and an exact provider checkout. Run the command below on the committed archive. A passing run prints the shareable JSON path and SHA-256. If the machine is unavailable, restore it and rerun locally. Keep the original failed attempt.

```sh
bash scripts/validate/run.sh --pre-pr --target origin/main --change example-change
```

[Technical procedure](../../guides/project-validation.md#private-pre-pr-validation)

## Database migrations

When a service owns persistent changes, review an exact provider and update its Standards lock. Follow the [setup](../../guides/project-validation.md#database-migrations) to verify the baseline and register the service. From the consumer root, check a new entry in `.versat/migrations/orders.json` against the trusted base and candidate commits.

```sh
"$PYTHON" "$VERSAT_HARNESS_ROOT/validators/migrations/validate.py" --root . --base "$BASE_OID" --candidate "$CANDIDATE_OID" --service orders --expect-change
```

A structural pass lists `address-v2` under `appended`. A declared change without a new entry fails with `migration-required`. Reject a direct rename during review. Removing the old field in the same release as its expansion gives `premature-contract`. If evidence is unavailable, restore the Git history and rerun.

For a table, add a delivery column. For a document, add a nested address field. In both cases rehearse old and new reads and writes on your engine, resume an interrupted backfill and reconcile concurrent edits. The consumer pipeline verifies the release and target before applying pending changes under exclusive access. Keep application rollback safe until old clients and rollback versions retire. Only then authorize removal in a later release with verified recovery. On partial failure stop, reconcile the stored state and correct forward or restore with intervening writes preserved. A structural pass alone cannot authorize deployment.

## Managed packages

Choose an exact provider containing this feature, refresh its Standards lock and preserve custom checks. Follow the [Python setup](../../guides/project-validation.md#managed-dependencies) to authorize public names and prepare approved wheels. For a compatible update, change the direct pin in `requirements.in`, regenerate `requirements.txt` with hashes and run `bash scripts/validate/run.sh --quality-base origin/main`. A stale pin fails. Reconcile the constraints, regenerate and repeat. Use approved local checks for private packages. Private projects keep pre-PR validation local.

Use the Mac and Linux together only for initial qualification and changes affecting compatibility. Use native Linux or a local Linux Docker container, including on Windows. No VM provisioning is needed.

## References

- [Project validation (English)](../../guides/project-validation.md)
- [Skill evaluations (English)](../../guides/skill-evaluations.md)
- [SDD validation (English)](../../../validators/sdd/README.md)

[Quickstart](../quickstart.md) · [Harness](../../../README.md)

## Operating stage

Merge the reviewed Terraform suite for managed resources, retain custom checks and include the inventory, sources, locks, decision and runbook. Run the full command below. A mock pass validates only the example. Stop on a stale plan, unsupported provider or missing evidence. In private repositories remove conflicting validation jobs through review, check inherited requirements and restore the pinned local environment before rerunning. Never substitute Actions.

```sh
bash scripts/validate/run.sh --quality-base origin/main
```
