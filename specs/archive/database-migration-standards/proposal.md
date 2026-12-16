---
sdd_version: 3
change: database-migration-standards
status: archived
owner: Versat
summary: Give service teams a common way to version, validate, deploy and recover database changes across engines.
risk: high
impact:
  state: assessed
  summary: Extend migration governance beyond PostgreSQL while retaining exact Standards selection, explicit execution and visibility-specific validation.
  items:
    - source:
        change: resolve-internal-domain
        requirement: REQ-002
        scenarios: [3, 4, 5]
        requirements_digest: feac668bc7054afd545e086fb77ac5cc847cfa079337302e9e8f976c16d380f7
      current_contract:
        path: standards/index.yaml
        locator: "core:"
        digest: 5756b4f6bc322cfef1fff30d62af519139b89fc0623ed07ff46eb111c6ec3103
      effect: extend
      targets: [REQ-001]
      reason: Make common obligations available independently of the engine while preserving deduplication, exact locks and invalid-context rejection.
    - current_contract:
        path: standards/technologies/postgres.md
        locator: "# PostgreSQL Standard"
        digest: 7a322224408d0736c3b7afc0d7d1c62d4e3c27a52a0b95bcd7307060b5345bb8
      effect: preserve
      targets: [REQ-001, REQ-002, REQ-006]
      reason: Retain versioned changes and reviewed destructive rollout and recovery alongside all existing PostgreSQL controls.
    - source:
        change: automated-test-execution
        requirement: REQ-003
        scenarios: [1, 4]
        requirements_digest: 63fc678f2c350f828a5ce5e2e3e077f60e3d51d1cbd4d57c04fe5ad4665755a5
      current_contract:
        path: standards/core/testing.md
        locator: "## Explicit execution and coverage"
        digest: b9ecbeb9625d90fdb280b799b2c5987d091268a7a78268692c20903d50ad70e5
      effect: preserve
      targets: [REQ-003, REQ-005]
      reason: Keep inspection free of side effects and run the full required suites separately from deployment.
    - source:
        change: local-pre-pr-validation
        requirement: REQ-001
        scenarios: [1, 2]
        requirements_digest: f119a1d57a92f9580bb86c7dc0d10a0f06abc2a244e3929e43d368792457d28f
      current_contract:
        path: standards/core/testing.md
        locator: "private project validation MUST run exclusively"
        digest: b9ecbeb9625d90fdb280b799b2c5987d091268a7a78268692c20903d50ad70e5
      effect: preserve
      targets: [REQ-003]
      reason: Integrate automated checks into the existing validation path for each visibility.
    - current_contract:
        path: standards/core/security.md
        locator: "High-impact or irreversible actions"
        digest: e854aa3434dcd732e8ffeeae54f97a72a698abe5a97f4cffc053579a42878e0c
      effect: preserve
      targets: [REQ-005, REQ-006]
      reason: Preserve explicit authorization, least privilege and safe audit evidence for changes to persistent data.
review:
  revision: 1
  state: approved
  blockers: []
  upstream: {}
  approval:
    source: Developer reply after Gate 1 revision 1 in the issue 30 Codex conversation
    quote: "Aprovo a Proposta e os Requisitos R1, incluindo a divisão de responsabilidades. Avance para o Design."
    revision: 1
    digest: 47248581d29070ef967b4c52691a51bceae2c6f6270f429f6a80bb42b07f3f31
---

# Database migration standards

## Context and problem

Two versions of a service can run at the same time during a release. If the new version renames a stored field in place, the old version may stop reading orders. Reverting the application alone may leave both versions unable to read writes made during the rollout.

[Issue #30](https://github.com/versat-labs/versat-ai-harness/issues/30) asks for reproducible changes owned by each service, automatic validation and controlled deployment. The developer requires the same mechanism across the database engines chosen by consumers.

## Expected outcome

A service team can show which migration belongs to a release, how it was tested against existing data, when older clients can safely retire and what to do if execution stops midway. Reviewers can distinguish a valid change record from a successful migration rehearsal and a completed deployment.

## Scope

- Establish a common Standard resolved through the [index](../../../standards/index.yaml). Apply it to services that own persistent structures or data transitions. Keep engine-specific controls additive.
- Define what the Harness can verify from versioned inputs and what the consumer must demonstrate with its own migration tool, application checks and deployment pipeline.
- Cover service ownership, immutable history, compatible expansion, data movement, eventual removal, safe retries and recovery. Include existing databases with a known starting state.
- Help developers adopt the Standard and operators interpret failures. Update the Standards overview, [project validation guide](../../../docs/guides/project-validation.md), [user guidance](../../../docs/user-docs/guides/validation-and-evaluations.md) in English, Portuguese and Spanish, and Unreleased notes. Document changes to component responsibilities in the architecture overview and review significant decisions with Design.

## Out of scope

Choosing an engine, ORM, language, migration framework or CI vendor for consumers. Generating portable migration scripts, provisioning databases, moving data between engines, coordinating distributed transactions across services or changing any deployed consumer. No publication or implicit upgrade.

## Work tracking

GitHub issue [#30](https://github.com/versat-labs/versat-ai-harness/issues/30) tracks `database-migration-standards`. No Shortcut Story is associated. Local branch `codex/30-database-migration-standards` starts at `127310e` (repository VERSION `0.6.0`). Policy delivery requires a reviewed PR and required checks.

## Impact and risks

The main risks are loss of writes during a backfill, an incompatible release, concurrent application of the same change and an unsafe retry after partial execution. The proposal requires checks on actual consumer behavior, an explicit point at which rollback ceases to be safe and a rehearsed recovery path. Engine-specific locking, transaction semantics and runtime costs must be evaluated in the consumer environment.

## Current contract baseline

The [PostgreSQL Standard](../../../standards/technologies/postgres.md) requires versioned schema changes and reviewed destructive rollout and recovery. The current catalog has no shared migration rule. [Provider resolution](../../../scripts/testing/provider.py) rejects unknown technology keys, so declaring an invented engine key cannot be a prerequisite. The existing [consumer tests](../../../tests/execution/test_consumer.py) exercise empty and overlapping technology selections and lock mismatches.

The [runner tests](../../../tests/execution/test_runner.py) cover required failures and targeted runs. [Private candidate tests](../../../tests/execution/test_private_candidate.py) cover evidence for local review. These checks do not establish database compatibility or recovery. No dedicated migration dossier or maintained database migration suite was found.

## Proposal acceptance criterion

Reviewers can use the [requirements](requirements.md) to decide whether two services using different persistence models can follow the same release rules and identify the evidence that would stop an unsafe rollout.

## Planning review

The developer approved Proposal and Requirements R1 together, including the division of responsibilities, and authorized Design.
