---
sdd_version: 3
change: database-migration-standards
requirements: [REQ-001, REQ-002, REQ-003, REQ-004, REQ-005, REQ-006, REQ-007]
adrs: [docs/decisions/0027-engine-independent-database-migrations.md]
validation:
  - id: CHECK-001
    description: Exercise exact selection and adoption, retained suites and the complete Harness validation path.
    requirements: [REQ-001, REQ-003]
    required: true
    method:
      kind: automated
      procedure: >-
        Run ./scripts/validate/run.sh --quality-base origin/main with the pinned validation dependencies.
        Require the provider matrix below, existing consumer, CI and private candidate regressions,
        all discovered migration tests, quality, localization and all other required suites to pass.
        Record base commit, environment, test counts and outcome.
    inputs:
      include: [AGENTS.md, VERSION, CHANGELOG.md, README.md, README.pt.md, README.es.md, plugin.json, .agents, .claude-plugin, .codex-plugin, .github, requirements-validation.txt, ruff.toml, agents, skills, standards, schemas, project-templates, scripts, validators, tests, sdd, specs, docs/architecture, docs/decisions, docs/user-docs, docs/guides, resources]
      exclude: []
    outputs: [docs/validation/database-migration-standards]
    execution: local
  - id: CHECK-002
    description: Compare committed histories under both persistence models and detect invalid changes without execution.
    requirements: [REQ-001, REQ-002, REQ-003, REQ-004, REQ-006, REQ-007]
    required: true
    method:
      kind: automated
      procedure: >-
        Run python -m unittest discover -s tests/validators -p test_migrations.py -v (proposed).
        Require the snapshot matrix below to produce identical decision codes on equivalent inputs,
        stable service diagnostics, expected exit statuses and unchanged sentinel and working files.
    inputs:
      include: [VERSION, requirements-validation.txt, validators, schemas, tests/validators, tests/fixtures, standards, docs/guides]
      exclude: []
    outputs: [docs/validation/database-migration-standards]
    execution: local
  - id: CHECK-003
    description: Verify consumer integration, visibility, evidence freshness and failure propagation.
    requirements: [REQ-003, REQ-005]
    required: true
    method:
      kind: automated
      procedure: >-
        Run python -m unittest discover -s tests/execution -p test_migration_integration.py -v (proposed).
        Exercise the reviewed example with isolated consumer Git histories. Require observed suite counts,
        appropriate execution origin and blocked promotion on each invalid or missing result in the integration matrix.
    inputs:
      include: [VERSION, requirements-validation.txt, .github, project-templates, scripts, validators, schemas, sdd, tests, standards, docs/guides, docs/user-docs]
      exclude: []
    outputs: [docs/validation/database-migration-standards]
    execution: local
  - id: CHECK-004
    description: Rehearse application compatibility, interruption and recovery in two disposable consumer fixtures.
    requirements: [REQ-002, REQ-003, REQ-004, REQ-005, REQ-006, REQ-007]
    required: true
    method:
      kind: automated
      procedure: >-
        Run python -m unittest discover -s tests/execution -p test_migration_rehearsal.py -v (proposed).
        Run the rollout matrix below against both stores. Check persisted values after reopening, attempt ordering,
        exact mutation counts, withheld promotions, recovery objectives and sanitized audit records.
    inputs:
      include: [VERSION, requirements-validation.txt, tests, scripts, validators, schemas, standards, docs/guides, docs/user-docs, project-templates, sdd]
      exclude: []
    outputs: [docs/validation/database-migration-standards]
    execution: local
  - id: CHECK-005
    description: Review policy continuity, operational safeguards and the three language versions against observed results.
    requirements: [REQ-001, REQ-002, REQ-004, REQ-005, REQ-006, REQ-007]
    required: true
    method:
      kind: review
      reason: Structural validation cannot establish the meaning of a destructive change, the adequacy of recovery instructions or equivalence of translated guidance.
      procedure: >-
        Follow the adoption, change and recovery examples in each locale against the fixtures from CHECK-002 through CHECK-004.
        Compare observed decisions, evidence boundaries and rollback instructions with the review checklist below.
        Record discrepancies, inspect links and confirm the PostgreSQL controls and audience-specific instructions remain intact.
    inputs:
      include: [CHANGELOG.md, VERSION, README.md, README.pt.md, README.es.md, requirements-validation.txt, standards, docs/architecture, docs/decisions, docs/guides, docs/user-docs, schemas, scripts, validators, tests, project-templates, sdd]
      exclude: []
    outputs: [docs/validation/database-migration-standards]
    execution: local
coverage:
  - scenario: {requirement: REQ-001, scenario: 1}
    applicability: required
    checks: [CHECK-001, CHECK-002]
  - scenario: {requirement: REQ-001, scenario: 2}
    applicability: required
    checks: [CHECK-001, CHECK-005]
  - scenario: {requirement: REQ-001, scenario: 3}
    applicability: required
    checks: [CHECK-001, CHECK-002]
  - scenario: {requirement: REQ-002, scenario: 1}
    applicability: required
    checks: [CHECK-002]
  - scenario: {requirement: REQ-002, scenario: 2}
    applicability: required
    checks: [CHECK-002]
  - scenario: {requirement: REQ-002, scenario: 3}
    applicability: required
    checks: [CHECK-002, CHECK-004]
  - scenario: {requirement: REQ-003, scenario: 1}
    applicability: required
    checks: [CHECK-002]
  - scenario: {requirement: REQ-003, scenario: 2}
    applicability: required
    checks: [CHECK-003, CHECK-004]
  - scenario: {requirement: REQ-003, scenario: 3}
    applicability: required
    checks: [CHECK-001, CHECK-003, CHECK-004]
  - scenario: {requirement: REQ-003, scenario: 4}
    applicability: required
    checks: [CHECK-001, CHECK-003]
  - scenario: {requirement: REQ-004, scenario: 1}
    applicability: required
    checks: [CHECK-004]
  - scenario: {requirement: REQ-004, scenario: 2}
    applicability: required
    checks: [CHECK-002, CHECK-004, CHECK-005]
  - scenario: {requirement: REQ-004, scenario: 3}
    applicability: required
    checks: [CHECK-002, CHECK-004]
  - scenario: {requirement: REQ-005, scenario: 1}
    applicability: required
    checks: [CHECK-004]
  - scenario: {requirement: REQ-005, scenario: 2}
    applicability: required
    checks: [CHECK-004]
  - scenario: {requirement: REQ-005, scenario: 3}
    applicability: required
    checks: [CHECK-004]
  - scenario: {requirement: REQ-006, scenario: 1}
    applicability: required
    checks: [CHECK-004]
  - scenario: {requirement: REQ-006, scenario: 2}
    applicability: required
    checks: [CHECK-002, CHECK-004, CHECK-005]
  - scenario: {requirement: REQ-006, scenario: 3}
    applicability: required
    checks: [CHECK-004]
  - scenario: {requirement: REQ-007, scenario: 1}
    applicability: required
    checks: [CHECK-005]
  - scenario: {requirement: REQ-007, scenario: 2}
    applicability: required
    checks: [CHECK-002, CHECK-004, CHECK-005]
regression:
  - obligation: {impact: 1, scenario: 3}
    checks: [CHECK-001]
    rationale: Retain resolution for all profiles, overlapping paths and empty technology lists.
  - obligation: {impact: 1, scenario: 4}
    checks: [CHECK-001]
    rationale: Unknown context keys remain unverified.
  - obligation: {impact: 1, scenario: 5}
    checks: [CHECK-001]
    rationale: Reject invalid pins, dirty providers and inconsistent lock inventories before running suites.
  - obligation: {impact: 2, scenario: 0}
    checks: [CHECK-001, CHECK-005]
    rationale: Resolve PostgreSQL guidance alongside the shared rule and compare its five obligations with the approved baseline.
  - obligation: {impact: 3, scenario: 1}
    checks: [CHECK-001, CHECK-003]
    rationale: An unrelated required failure still defeats passing migration checks.
  - obligation: {impact: 3, scenario: 4}
    checks: [CHECK-002, CHECK-003]
    rationale: Inspection and validation of declarations cannot execute embedded instructions.
  - obligation: {impact: 4, scenario: 1}
    checks: [CHECK-001, CHECK-003]
    rationale: Private project checks remain local on the reviewed reference environment.
  - obligation: {impact: 4, scenario: 2}
    checks: [CHECK-001, CHECK-003]
    rationale: Retain the existing public event selection without duplicate full validation.
  - obligation: {impact: 5, scenario: 0}
    checks: [CHECK-004, CHECK-005]
    rationale: Exercise denied destructive operations and review the authorization, access and audit boundaries.
review:
  revision: 1
  state: approved
  blockers: []
  upstream:
    proposal: 47248581d29070ef967b4c52691a51bceae2c6f6270f429f6a80bb42b07f3f31
  approval:
    source: Developer reply after Gate 2 revision 1 in the issue 30 Codex conversation
    quote: "Aprovo o Design R1 e a ADR-0027. Avance para as Tasks."
    revision: 1
    digest: b0f19bf3fdae61f0d1ffc62361786d898c645d56edb4d7502e673e1c49d9f193
---

# Database migration design

## Current state

The [approved requirements](requirements.md) cover policy, structural checks and consumer behavior. At `127310e` (VERSION `0.6.0`), [provider resolution](../../../scripts/testing/provider.py) uses the version 2 index and exact lock. PostgreSQL is the only database technology selection. The [validation runner](../../../scripts/testing/run.py) distinguishes checks with exit codes from tests with counts. It has no deployment role.

This design follows the index-resolved Language, Documentation, Git, Security, Testing, Coding and Observability Standards, the applicable consumer profile and technology guidance. [ADR-0027](../../../docs/decisions/0027-engine-independent-database-migrations.md) proposes the responsibility boundary. All migration-specific paths, interfaces and checks below are proposed.

## Proposed design

| Decision | Who makes it | Evidence |
| --- | --- | --- |
| Can this change extend the reviewed history? | Harness validator | Committed records, artifacts and trusted base and candidate revisions |
| Can the old and new service safely use the data? | Consumer test suite and reviewers | Observed reads and writes, backfill reconciliation, interruption and recovery tests |
| May this target advance now? | Authorized consumer deployment pipeline | Current release evidence, target identity, exclusive access, observed history and postconditions |

Each decision is necessary for a migration. The validator cannot authorize a deployment or attest to a database state.

### Policy and adoption (REQ-001)

Add `core/database-migrations.md` once to `core.always` in [the index](../../../standards/index.yaml). The Standard applies to services owning persistent changes, including stores with no technology key. Leave [PostgreSQL](../../../standards/technologies/postgres.md) and its stronger operational controls in force. Keep the project, index and lock formats unchanged. No engine enumeration, new profile, Skill, SDD gate or always-installed migration asset is needed.

At adoption, review which services own persistent structures, their logical scopes and who authorizes changes. Record these in existing service documentation and validation configuration. A stateless project updates its lock with the chosen provider and needs no migration configuration. For a stateful service, configure checks for each owned scope. Use a stable service identifier per independently ordered history. A service with separately deployed stores can use separate qualified identifiers. Reviewers reconcile this inventory with the actual application and reject undeclared changes or conflicting ownership.

## Boundaries and contracts

### Consumer history (REQ-002)

Use one file per history at `.versat/migrations/<service>.json`, validated by `schemas/migration-history.schema.yaml` (JSON Schema 2020-12). The native tool keeps its own layout. This example represents a first expansion.

```json
{
  "schema_version": 1,
  "service": "orders",
  "scope": "order-records",
  "owner": "fulfillment",
  "baseline": "orders-v1",
  "migrations": [
    {
      "id": "address-v2",
      "sequence": 1,
      "phase": "expand",
      "artifacts": ["orders/changes/add-address.v2"],
      "recovery": "orders/recovery/address-v2.md",
      "destructive": false
    }
  ]
}
```

- Use unique JSON keys, closed objects, nonempty values and lowercase hyphenated identifiers for service, scope and migration ID. Match the service to the filename. The logical scope contains no connection information. The owner can change through review. Freeze service, scope and baseline after adoption.
- The baseline identifies a reviewed initial state, including an empty state when appropriate. The consumer documents how to build and recognize it. Allow an empty history for initial inventory. No automatic assumption that an unknown database is empty.
- An entry has a unique ID within its service and a consecutive integer sequence starting at one in array order. Supply one or more distinct, ordered, repository-relative files and a recovery document for that version. Freeze released entries and referenced files. Use new paths for corrections. Reference immutable migration-specific inputs, including helpers needed for replay. Pin external runtimes and dependencies separately in the reviewed release.
- `phase` is `expand`, `backfill` or `contract`. Contract entries must be destructive and name the corresponding earlier `expand` ID in `expansion`. That expansion must already exist in the trusted base at release validation. A backfill names its preceding expansion in the same history. Reject unknown, forward or already contracted references and a second contraction. Expansion must be additive. Flag irreversible data operations as destructive even when no structure is removed. Reviewers check classification against native content and require separate releases for incompatible removal.
- `recovery` identifies a versioned plan with owner, compatibility window, verification steps, operating limits, stop conditions, last safe rollback point and correction or restore procedure. The validator checks the file exists and has content. Reviewers assess its adequacy and require rehearsal evidence. An approval flag in source cannot authorize an operation.

### Read-only validation (REQ-002, REQ-003)

Proposed invocation from the consumer root, after the existing exact provider check, with full commit IDs supplied by the reviewed integration.

```sh
python "$VERSAT_HARNESS_ROOT/validators/migrations/validate.py" \
  --root . --base "$BASE_OID" --candidate "$CANDIDATE_OID" \
  --service orders --expect-change
```

1. The caller chooses the service from the reviewed inventory. Pass `--expect-change` when independent change scope declares a structural or migration-dependent data change for that service. Derive this signal from reviewed change records or a consumer-specific rule for affected paths, independently of the manifest diff. A declared change requires an appended migration. Omitting this flag still checks the entire selected history. Reviewers must check inventory and signal coverage. A passing result for one service says nothing about another.
2. Use the trusted comparison revision for PR feedback and the last approved service release for release comparison. Bind the candidate to the exact revision being assessed. PR feedback alone cannot establish a release comparison. Reject missing commits. For initial registration only, explicit `--adopt` allows absence at the base and requires a candidate record and independent review of the baseline. Prior registration precludes this option. Never allow missing history at the candidate or a missing Git object to trigger adoption. Without adoption, absence at the base is unverified.
3. Follow the committed-tree approach in [documentation validation](../../../validators/documentation/validate.py). Read regular blobs with argument arrays using Git tree entries and object IDs. Never check out code, import migrations, expand a shell, run filters, open a database or follow links. Validate both snapshots. Compare the base entries as an exact structured prefix, then compare the referenced bytes and file modes. Digest files from Git bytes with SHA-256. Reject removal, reordering, replacement, or modified historical inputs even if the candidate also edits a checksum. New migration IDs may repeat across services.
4. Emit a versioned JSON result on stdout with status, service, scope, base and candidate OIDs, baseline, ordered IDs, phases, file paths and SHA-256 values, appended IDs and stable diagnostics. No timestamp or machine path in the comparison result. Distinguish invalid history (exit 1, e.g. `history-rewritten`, `missing-artifact`, `migration-required`) from unavailable evidence (exit 2, e.g. `base-unavailable`). Exit 0 means the structural checks passed. Appended entries describe a Git difference. Only the target's verified history determines which operations remain pending.

### Consumer integration (REQ-003)

Document an opt-in example using existing [project validation](../../../docs/guides/project-validation.md). Configure a required `kind: check` with `result: exit-code` for history and a separate required `kind: tests` with structured counts for rehearsal. Use a reviewed consumer wrapper to supply service inventory, trusted revision inputs and the exact provider path. The runner substitutes whole argument tokens only. Pass nonsecret context through its declared environment or a reviewed input file. Include configuration, inventory, native files, code, tests, wrapper, recovery plans and relevant dependencies in input scopes. Check the tested tree against the candidate. Keep Git comparison identities with the run, since environment variables alone are outside file snapshots.

Private GitHub adopters keep the [local reference workflow](../../../docs/guides/project-validation.md#private-pre-pr-validation) with the reviewed OS, architecture, interpreter, Ruff and dependency locks. Use the verified candidate and comparison base for that run. Restore missing history, tooling or reference environment and rerun locally if unavailable. Keep raw attempts restricted and preserve independent checks. Public adopters reuse their existing CI event selection. Internal consumers retain their existing path. No additional hosted validation job or change to the private report schema.

Keep all required suites. Private or public pre-merge evidence binds the reviewed candidate. Before deployment, obtain current release-specific evidence for the actual revision, tested input digests, previous release, engine and tool versions. If the release differs, repeat affected checks under the applicable execution policy. Missing, stale, skipped, failed or partial required evidence blocks promotion. Keep operational checks in the authorized deployment environment.

## Data, security and permissions

Treat both commits as untrusted input. Use a bounded JSON reader (1 MiB per manifest), reject duplicate keys and unsupported versions, and stream large artifact hashes. Require normalized relative paths, reject empty components, traversal, backslashes, control characters, submodules and symlinks. Bound subprocess time and handle incomplete reads as unverified. Do not expose file contents, raw Git errors, credentials, payloads or customer identifiers in diagnostics. Pin the validator independently of the candidate.

Run rehearsals with synthetic data on disposable stores isolated from deployment targets. Never provide production credentials to PR code. In deployment, use a scoped identity for the selected service and environment. Separate ordinary application access from migration privileges. Require auditable, independent authorization bound to the operation, release and target before any destructive, high-impact or irreversible action. Keep detailed records in access-controlled consumer storage.

## Operations and observability

### Deployment protocol (REQ-005, REQ-006)

The following obligations apply to the consumer's native tooling. Harness ships no deployment executor.

1. Verify artifact provenance, reviewed revision, all required evidence and intended service, environment and physical target. Verify actual migration inputs against the checked bytes or a reproducible, attested build mapping. Fail closed on discrepancies.
2. Acquire exclusive migration access for the physical target and owned scope across all deployments. A native lock or externally enforced single writer is acceptable. Ensure a worker that loses authority cannot continue writing. Recheck target, authorization, data preconditions and applied state under exclusion before mutation.
3. Match the recognized baseline and applied IDs and content digests to an exact prefix of candidate history. Use the native tool's durable history with supplemental consumer evidence where needed. Divergence, a gap, a partial attempt or unknown state requires investigation. A matching complete history only needs verification. Never replay it.
4. Process the pending suffix in order. Durably identify each attempt before acting. Verify operation-specific postconditions before recording completion and advancing. Keep dependent application rollout blocked until the required changes and data checks succeed. Release exclusive access on exit without erasing unresolved attempts.
5. Record service, target alias, environment, release, migration ID and digest, attempt, timing, verified checkpoint, outcome and authorization reference when required. Alert the owner on failure or exceeded limits. Logs omit row values and secrets. Preserve failed attempts on retry.

If a process dies between a write and confirmation, stop. Reacquire exclusive access, reconcile actual effects with history and verify invariants. Confirm an already completed effect with evidence, resume a proven safe remainder or perform reviewed correction or restore. Unknown effects remain blocked. This protocol makes no assumption about transactional DDL or atomic writes across stores.

### Coexistence and recovery (REQ-004, REQ-006)

For the order address example, keep the old representation authoritative while old writers remain. Expand storage first. Have the new version read the old value while maintaining the new representation. An old writer can still update only the old field. Backfill in bounded batches with a stable cursor and change detection. A worker must verify the source version before writing or use equivalent serialization. Revisit changed and newly inserted records. A checkpoint alone cannot establish convergence.

After old writers retire, drain or reconcile remaining differences and verify reads against the source before switching. Keep the old representation current for the supported rollback window. Test reverting the application with writes made by the new version. A failed rehearsal or unacceptable latency, contention or error rate stops progression at the consumer's reviewed limits.

Only a later release may contract. Require independent evidence of complete reconciliation, retirement of all dependent readers, writers and rollback versions, tested recovery within the agreed time and data loss objectives, and target-specific authorization. Recheck immediately before removal. If a compatible release only adds a field, it can end at expansion. After the rollback boundary, use a tested forward correction or verified restore with reconciliation of intervening writes. Do not automatically run an inverse migration.

## Migration, rollout and rollback

Adopt a reviewed exact provider, regenerate the lock, review the service inventory and register the verified baseline and checks in a consumer PR. For an existing store, establish a trusted checkpoint from its native history and observed state. Preserve historical records outside the new sequence. Rehearse both a fresh initialization to that baseline and an upgrade using synthetic prior-release data. A new deployment target must prove its starting point before applying the suffix.

Start with an additive migration in a disposable environment. Promote the same reviewed release through the consumer's authorized stages. Preserve the original baseline and history across deployments. Rolling back the integration restores a matching provider, lock and wrapper configuration through review. Preserve the migration history and equivalent safety controls or suspend promotion. Operational recovery follows the actual data state independently.

Update the Standards overview, architecture overview, ADR index, Unreleased entry, technical validation guide and validator reference. Extend [Validation and evaluations](../../../docs/user-docs/guides/validation-and-evaluations.md) and its Portuguese and Spanish siblings with the same adoption path, examples and recovery decisions. Keep technical references in English. Publish through the existing documentation process after review. No release, deployment or publication is part of this plan.

## Alternatives considered

[ADR-0027](../../../docs/decisions/0027-engine-independent-database-migrations.md) covers engine-specific selection, a common executor and guidance alone. A single repository-wide sequence would couple releases of unrelated services. Per-service histories permit independent revisions and require reviewers to check ownership boundaries. A declared checksum alone could be edited with the file. Comparing trusted Git snapshots requires history availability but detects that replacement.

## Validation plan

All five checks are required. CHECK-001 uses the existing entry point. The migration tests in CHECK-002 through CHECK-004 are proposed additions under its existing discovery paths. CHECK-005 is a human-readable review procedure. Run locally on Python 3.11 with the pinned validation dependencies, record environment and before/after snapshots, and preserve sanitized outputs under the declared evidence directory. The Harness repository keeps its full required CI, archive guard, policy review and independent platform checks. Local results cannot establish remote status.

| Check | Fixture and decisive observations |
| --- | --- |
| CHECK-001 | Extend [consumer tests](../../../tests/execution/test_consumer.py) for profiles, criticalities, overlapping selections, PostgreSQL, an uncatalogued store with no engine key, and a stateless project. Verify one shared rule, no new tool for stateless projects, and rejection of unknown keys, dirty or mismatched providers and incorrect locks. Compare a pinned pre-adoption fixture with the newly resolved lock. Retain [CI](../../../tests/execution/test_ci.py), [runner](../../../tests/execution/test_runner.py) and [private candidate](../../../tests/execution/test_private_candidate.py) tests. |
| CHECK-002 | Build temporary Git histories for two services using the same ID and different file formats. Compare valid append, adoption and unchanged history. Seed missing or altered base, duplicate keys, invalid paths and types, missing artifacts, reordering, historical deletion or byte edits, absent declared migration, and invalid phase or recovery references. Test dirty working files and command-like content with a sentinel that must stay untouched. Assert deterministic results, service isolation and exits 0, 1 and 2. |
| CHECK-003 | Run a synthetic consumer through inspection and full execution. Check zero command launches on inspection, independent suite counts, unavailable tooling, stale revision or evidence, failed rehearsal, skipped tests and an unrelated regression despite a passing history. Inspect private composition for zero Actions validation jobs, replay the local candidate with changed refs and verify public event selection runs once. Preserve the internal path. |
| CHECK-004 | Use temporary SQLite tables and JSON documents in a Python standard-library key-value store as test-only consumers. Exercise initialization and upgrade, cross-version reads and writes, an edit during backfill, interruption and reopening, a retry and two competing attempts. Verify no stale overwrite, duplicate effect or lost order. Inject a wrong target, mismatched checksum, unknown baseline, missing evidence, lost authority and a crash after a durable write. Prove zero unauthorized mutations and no dependent promotion until reconciliation. Verify rollback before removal, block each missing contraction prerequisite separately, then authorize a later removal and rehearse recovery against the fixture's declared limits. Check audit fields and absence of synthetic secret markers. |
| CHECK-005 | Compare the original five PostgreSQL obligations with resolved policy. Walk the localized examples from exact adoption through a rejected direct rename and successful phased replacement. Check links, commands, expected diagnostics, operator decisions, least privilege, explicit approval and recovery within documented limits. Review architecture, ADR listing, validator instructions, changelog and translation parity. Record publication prerequisites separately from actual availability. |

The fixtures demonstrate the contract on two persistence models. They do not certify PostgreSQL or any production deployment. Each adopting consumer supplies its own real engine rehearsal, operational limits and release evidence. An unavailable required check stays unverified.

## Planning review

The developer approved Design R1 and ADR-0027 together and authorized Tasks. The reviewed ADR had SHA-256 `d9830dd39dc7c8d3517621cd074aa1eef2c6dd0e5db6f1276cc0c9f06149a59f` before recording acceptance.
