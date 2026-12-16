---
sdd_version: 3
change: database-migration-standards
requirements:
  - id: REQ-001
    statement: The same migration policy and Harness checks MUST apply independently of the consumer's database engine and migration tool.
    acceptance:
      - A PostgreSQL service and a document-oriented service with no engine entry in the catalog resolve the shared policy once each. Equivalent migration records yield the same decision without a specific driver, query language, file extension or transaction model.
      - PostgreSQL retains its additional controls. Unknown technology keys and inconsistent locks still fail verification. Existing consumers retain their pinned behavior until reviewed adoption.
      - A project that owns no persistent structures can validate without database tooling, migration files or deployment steps. A service with an unlisted engine still has migration obligations.
  - id: REQ-002
    statement: Each service MUST version its migrations in Git with the code that depends on them and preserve a reproducible history.
    acceptance:
      - Two services sharing a repository can reuse a local version identifier. Each history identifies the owner, target scope, ordered changes and release revision. Selecting one service excludes the other's changes.
      - Given the reviewed history and proposed revision, automated checks reject duplicate identities within a service, ambiguous ordering, a missing declared artifact or a modified or deleted released migration. A new corrective migration preserves history.
      - A service adopting the policy for an existing store can identify a reviewed baseline and apply only subsequent changes. An unknown or mismatched starting state blocks application.
  - id: REQ-003
    statement: Automated project validation MUST check the proposed history and rehearse applicable migrations before promotion.
    acceptance:
      - A valid record passes read-only Harness checks without opening a database or running consumer commands. A declared structure change with no migration fails with a service-specific diagnostic.
      - In an isolated test environment the consumer exercises initialization from the supported baseline and upgrade from the previous release with representative synthetic data. Application checks confirm the expected structures and data invariants on the chosen engine.
      - An invalid history, failed rehearsal, missing prerequisite or stale evidence prevents a passing release decision. A structural pass alone cannot establish runtime compatibility. Required regression suites still run.
      - Public consumers can run the checks in existing CI. Private adopters run them in the reviewed local pre-PR environment without a hosted validation fallback. Internal projects retain their validation path.
  - id: REQ-004
    statement: Changes MUST preserve the previous application version during coexistence and defer incompatible removal until it is safe.
    acceptance:
      - After expansion, both application versions can read and write supported data. Backfill accounts for concurrent writes and can resume after interruption without losing or duplicating data.
      - Incomplete reconciliation, active old clients or a supported rollback version that still needs the old structure blocks removal. A direct breaking rename during coexistence fails review.
      - A later release may remove the old representation once data checks pass, dependent versions have retired and the reviewed recovery strategy covers the resulting state. A compatible additive change needs no artificial removal step.
  - id: REQ-005
    statement: The consumer deployment pipeline MUST automatically apply only validated pending changes to the authorized service and environment before dependent code advances.
    acceptance:
      - The deployment verifies the reviewed revision, migration contents and target history, applies pending changes in order with least privilege and checks postconditions. Repeating the deployment leaves completed changes untouched.
      - Concurrent runs for the same target cannot apply a change twice. An unexpected target, divergent history, changed artifact or missing validation evidence stops promotion before mutation.
      - A partial failure stops dependent rollout and records the last confirmed state. An uncertain outcome requires reconciliation before retry. Audit evidence identifies service, environment, revision, migration, attempt and outcome without credentials or customer payloads.
  - id: REQ-006
    statement: Each release MUST document a viable recovery path and require explicit authorization for destructive or irreversible changes.
    acceptance:
      - If the new application fails during expansion, a rehearsal demonstrates that the previous version can resume safely with writes preserved.
      - Before irreversible removal, reviewers can verify the owner, rollout limits, stop conditions, rollback boundary and a tested forward correction or restore procedure meeting the project's recovery objectives. Missing authorization or recovery evidence blocks the operation.
      - An example with partial changes and no transactional rollback demonstrates how to inspect state, recover and verify data integrity before resuming. No universal reverse script is required.
  - id: REQ-007
    statement: Maintainers MUST be able to adopt and verify the migration rules using the published guidance.
    acceptance:
      - English, Portuguese and Spanish guidance walks through a service change from the reviewed provider and lock update to validation, rollout and recovery. Examples distinguish Harness diagnostics from consumer execution results.
      - Worked examples for two different persistence models show the same acceptance decisions, including a rejected unsafe removal and the evidence needed to proceed. Readers can identify the parts they must adapt to their own tools.
---

# Database migration requirements

## Actors and context

The service team owns the persistent structures it changes, even when several services share infrastructure. Reviewers assess compatibility and recovery. Release operators control access to each target. A migration includes a versioned change to stored structure or to existing data needed for that structure to work.

## Functional requirements

REQ-001 through REQ-003 cover adoption and validation. REQ-004 through REQ-006 cover the transition between releases and recovery. REQ-007 makes those decisions reproducible for new adopters.

## Non-functional requirements

Engine independence applies to the policy, inputs to common checks and expected outcomes. Consumers choose how to achieve safe ordering, exclusion, retries and recovery. They establish acceptable interruption, resource use and data loss limits according to criticality. A passing rehearsal on one engine supplies evidence only for that tested environment.

## Acceptance scenarios

Consider an order service replacing a stored delivery address. A team using tables may add a column. Another using documents may add a nested field. In both cases, introduce the new representation, keep writes readable by both application versions, migrate existing orders and reconcile an order edited during the migration. Interrupt and resume the migration. Removal remains unsafe while the old release still reads the original address. The scenarios above define the acceptance decision at each step.

## Constraints and assumptions

The proposed division of responsibility gives the Harness deterministic checks over declared changes and reviewed history. The consumer supplies the migration tool, integration tests and deployment automation. Reviewers assess whether all material changes were declared. Common checks cannot infer arbitrary schema changes from application code or prove semantic compatibility from metadata.

The policy covers independently owned service scopes. A service sharing a physical store must identify its own scope and may not silently change another service's structures. Neither planning approval nor a passing validation authorizes access to a deployment target.
