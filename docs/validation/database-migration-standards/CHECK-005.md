# CHECK-005 — Migration guidance review

Repeated the local review on the working tree based on `810dde74be87a6495310cb3b460233b9d12de017` with Python 3.11.4 on macOS arm64 after the 0.7.0 changelog rollover. The declared input digest before and after review was `c1b641431d05906293b6c49cd2b3dd8d44115f22be41011bb346db2adb57a4dc`.

## Reproduction and observations

1. Compare `standards/technologies/postgres.md` with the approved base, then inspect the core selection, [shared Standard](../../../standards/core/database-migrations.md), [architecture](../../architecture/overview.md), [ADR index](../../decisions/README.md) and [Unreleased notes](../../../CHANGELOG.md). The original file is unchanged. Versioning, reviewed destructive rollout and recovery, index and cost assessment, criticality-based backup and restore testing, and least privilege remain applicable.
2. Use the temporary commits prepared by `MigrationIntegration.setUp` in [the integration tests](../../../tests/execution/test_migration_integration.py). The clean provider verified the exact consumer lock. The documented inspect command reported three suites and no execution. Running the reference integration returned pass for unit, orders-history and orders-rehearsal. The integration tests also reject a missing declaration and changed candidate. The comparison and test counts remain distinct.
3. Use `Histories.setUp` from [the validator tests](../../../tests/validators/test_migrations.py). Take its initial registered record and expansion commit. Append CONTRACT with its removal file in another commit. Run the command printed in each guide with every pair below. The table records the observed exit and appended ID or diagnostic. Relative file links in the guides, Standard, ADR and validator reference resolved.

| Base → candidate | English | Portuguese | Spanish |
| --- | --- | --- | --- |
| Registered → expansion | 0 address-v2 | 0 address-v2 | 0 address-v2 |
| Expansion → unchanged, change expected | 1 migration-required | 1 migration-required | 1 migration-required |
| Registered → expansion plus removal | 1 premature-contract | 1 premature-contract | 1 premature-contract |
| Expansion → subsequent removal | 0 remove | 0 remove | 0 remove |
| Unknown base → removal | 2 base-unavailable | 2 base-unavailable | 2 base-unavailable |

## Meaning and limits

All three guides call for review of a direct rename, expansion before removal, reconciliation and recovery. The technical instructions explain how to bind the candidate and verified base, keep privileges separate, and require authorization on the actual target. A later structural pass still needs client retirement, a tested recovery path and target checks. The [two-store rehearsal](CHECK-004.txt) demonstrated interrupted copying, retention of a concurrent edit, removal gates and forward correction preserving a newer write. The example time limit and zero lost fixture writes do not establish a production recovery objective.

The guides agree on the lock update, return codes and consumer responsibilities. An adopting team needs a reviewed provider containing these files, a correct service inventory, real engine tests and release controls. Publication requires the normal reviewed release and documentation process. No hosted workflow, production operation or publication was observed.
