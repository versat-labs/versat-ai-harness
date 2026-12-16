# Committed migration histories

Use this read-only check for one service at a time. Apply the [Standard](../../standards/core/database-migrations.md) and [consumer setup](../../docs/guides/project-validation.md#database-migrations). Install the reviewed provider's validation dependencies. Supply a local Git checkout with complete objects and two trusted full commit IDs. Run from the consumer root after verifying the provider.

```sh
"$PYTHON" "$VERSAT_HARNESS_ROOT/validators/migrations/validate.py" \
  --root . --base "$BASE_OID" --candidate "$CANDIDATE_OID" \
  --service orders --expect-change
```

## Record

Commit [this example](../../tests/fixtures/migrations/orders.json) as `.versat/migrations/orders.json` after adapting the owner, scope, baseline and files. See the [schema](../../schemas/migration-history.schema.yaml). Both referenced files must exist in the same commit. The artifact can be a native script, a data transformation or another format. The validator reads bytes only.

- Supply a UTF-8 JSON object up to 1 MiB with unique keys. Service, scope and migration IDs use lowercase letters, digits and single hyphens between groups. The service matches the filename. Use opaque, nonsensitive baseline and scope names. Owner can change under review. Keep service, baseline and scope stable.
- Start with an empty array for a recognized starting state. List each change once in order, numbered from 1 without gaps. List distinct replay inputs in execution order and reference a nonempty recovery document. Use normalized repository-relative paths with forward slashes to regular nonempty files. Links, submodules, absolute paths and traversal are invalid. Freeze historical records, bytes and executable modes. Append corrections with new IDs and paths.
- An `expand` entry is additive with `destructive: false`. For a related `backfill` or `contract`, set `expansion` to the earlier open expansion ID. A contract requires `destructive: true` and the expansion in the base. It closes that expansion. Mark irreversible backfills destructive. Review the native code, compatibility and recovery plan separately.

## Decisions

For initial registration only, pass `--adopt` with a reviewed starting state and a base commit that lacks the record. The candidate must contain it. Never use adoption to bypass lost history. For a previously registered service, pass `--expect-change` whenever the independent review declares a change. Without this flag the comparison still validates both histories and permits an unchanged record.

| Exit | JSON status | Next action |
| --- | --- | --- |
| 0 | `pass` | Check the service, scope, baseline, base and candidate IDs, ordered migrations, appended IDs, and file modes and SHA-256 values. Rehearse the release. |
| 1 | `fail` | Correct the record or restore immutable inputs. For `migration-required`, add the missing change. For `history-rewritten`, preserve the original and append a correction. For `premature-contract`, defer removal to a later release. |
| 2 | `unverified` | Restore the requested Git objects and provider, or verify initial registration for `unregistered-service`. Rerun the check. |

A well-formed invocation emits one version 1 JSON object on stdout. An unsuccessful comparison provides a diagnostic code. Invalid command arguments are CLI errors. Working files do not participate. Git reads use literal paths, a 30-second timeout per command and streamed artifact hashing. Store the report with the corresponding release. A difference between Git commits does not reveal what has already run on a target.
