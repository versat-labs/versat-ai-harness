# Database migrations

Apply this Standard when a service owns persistent structures or a data transition required to use them. Technology Standards can add controls. A stateless project needs no migration assets. Applicability follows ownership even if the catalog has no key for the engine.

## History and review

- Teams MUST inventory owners and logical scopes, including boundaries within shared stores. Each independently ordered history MUST have one stable service identifier. A service MUST NOT silently modify another scope.
- Commit native migrations, replay inputs, recovery plans and [service histories](../../validators/migrations/README.md) in Git alongside dependent code. Each migration MUST have a unique service-local ID and explicit order. Preserve released entries, artifacts and modes. Correct errors with new entries.
- Teams MUST review how to build and recognize the starting state. Register an existing store only after reconciling its native history with its observed state. Preserve earlier records. Never assume an unknown store is empty.
- Reviewers MUST check the service inventory, independently declared changes, actual operation risks, recovery plans and external dependency pins. Common checks cannot infer undeclared changes or native semantics.

## Before promotion

- Run the read-only history check for each owned scope against trusted commits. Require an appended migration for every declared structural or related data change. Recheck against the last approved service release before deployment.
- Consumer tests MUST rehearse initialization and upgrade from the previous release on the chosen engine with isolated synthetic data. Run full required suites under the [Testing Standard](testing.md). Bind results to release, previous revision, inputs, environment and tool versions. Missing, stale, skipped or failed required evidence MUST block promotion.
- Expand compatibly before switching code. Rehearse reads, writes and application rollback with both versions. Keep a representation readable by supported versions. Backfill in bounded, resumable steps with conflict detection. Reconcile concurrent writes, insertions and deletions before switching. Respect reviewed latency, contention and error limits.
- Remove an old representation only in a later release after reconciliation, retirement of dependent clients and rollback versions, and verified recovery. Check again immediately before removal. Additive changes need no removal.

## Execution and recovery

- The consumer pipeline MUST verify provenance, exact migration contents, evidence and authorized target before writing. Use least privilege and enforce exclusive access across deployments for the physical target and scope. Prevent writes after loss of authority. Require explicit, auditable authorization for high-impact, destructive or irreversible operations bound to release, operation and target.
- Under exclusion, recheck target, authorization and preconditions. Require a recognized baseline and matching applied prefix of IDs and digests. Automatically apply only the pending suffix in order. Record attempts durably before acting. Verify postconditions before confirming each step or promoting dependent code. A completed history requires verification only.
- Stop on divergence, partial or uncertain results. Reconcile actual effects under renewed exclusion before confirming completion, resuming a safe remainder or performing reviewed recovery. Never retry blindly. Preserve failed attempts.
- Every release MUST identify owner, compatibility window, limits, stop conditions, last safe application rollback point and a tested recovery procedure meeting time and data loss objectives. Beyond that point, use verified forward correction or restore and reconcile intervening writes. Do not assume transactional schema changes or an automatic inverse.
- Record service, target alias, environment, revision, migration ID and digest, attempt, timing, checkpoint, outcome and applicable authorization reference. Alert the owner on failure or breached limits. Keep records access-controlled and exclude credentials, personal data and payloads.
