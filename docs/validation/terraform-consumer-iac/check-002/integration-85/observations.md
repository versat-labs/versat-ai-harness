# CHECK-002 — Context and migration

Rechecked on 2026-12-20 after integrating PR #85 into PR #86. Source `655e991d3002e1e7f13ea07e906a3fc4c7d5ff19` on Darwin arm64 with Python 3.11.4. The local input digest was `26d4fa4a47157a44dd5ab6b71ce57a5c05f441a90982ed47dceff6bc5352736f` both before and after the check. [Earlier evidence](../observations.md) remains historical.

Ran `tests/execution/check_stage_migration.py`, unittest discovery for `test_infrastructure_context.py` and the provider selection grid on isolated fixtures. The v2 control verified before migration and after restoring the prior provider, lock and manifest. Mixed versions stopped. Custom consumer files and unrelated checks survived. The grid covered five profiles, three criticalities and three technology selections, rotating visibilities. Reviewed ownership, missing decisions, commitments, first use, target changes and retirement independently of criticality.

```text
PASS v2 control, mixed versions rejected, v3 adoption and rollback
test_contexts (test_infrastructure_context.Stage.test_contexts) ... ok
test_inventory_mutations (test_infrastructure_context.Stage.test_inventory_mutations) ... ok
test_preflight (test_infrastructure_context.Stage.test_preflight) ... ok
test_state_and_plan (test_infrastructure_context.Stage.test_state_and_plan) ... ok
test_use_target_commitments_and_retirement (test_infrastructure_context.Stage.test_use_target_commitments_and_retirement) ... ok

----------------------------------------------------------------------
Ran 5 tests in 1.209s

OK
45 verified provider selections
6 invalid identities rejected
```
