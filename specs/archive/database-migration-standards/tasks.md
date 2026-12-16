---
sdd_version: 3
change: database-migration-standards
tasks:
  - id: TASK-001
    description: Establish the common Standard and verify exact provider adoption.
    requirements: [REQ-001, REQ-002, REQ-003, REQ-004, REQ-005, REQ-006]
    status: completed
  - id: TASK-002
    description: Define the per-service history schema and test the record invariants.
    requirements: [REQ-001, REQ-002, REQ-004, REQ-006]
    status: completed
  - id: TASK-003
    description: Implement and test read-only comparison of committed migration histories.
    requirements: [REQ-001, REQ-002, REQ-003, REQ-004, REQ-006]
    status: completed
  - id: TASK-004
    description: Rehearse compatible rollout and recovery in two disposable consumer stores.
    requirements: [REQ-002, REQ-003, REQ-004, REQ-005, REQ-006, REQ-007]
    status: completed
  - id: TASK-005
    description: Exercise the consumer validation example and preserve visibility and evidence rules.
    requirements: [REQ-003, REQ-005, REQ-007]
    status: completed
  - id: TASK-006
    description: Update living documentation and verify all three localized walkthroughs.
    requirements: [REQ-001, REQ-002, REQ-003, REQ-004, REQ-005, REQ-006, REQ-007]
    status: completed
  - id: TASK-007
    description: Validate the complete implementation and assess every acceptance and regression obligation.
    requirements: [REQ-001, REQ-002, REQ-003, REQ-004, REQ-005, REQ-006, REQ-007]
    status: completed
review:
  revision: 1
  state: approved
  blockers: []
  upstream:
    proposal: 47248581d29070ef967b4c52691a51bceae2c6f6270f429f6a80bb42b07f3f31
    design: b0f19bf3fdae61f0d1ffc62361786d898c645d56edb4d7502e673e1c49d9f193
  approval:
    source: Developer reply after Gate 3 revision 1 in the issue 30 Codex conversation
    quote: "Aprovo as Tasks R1. Avance para a implementação."
    revision: 1
    digest: dd0032fa5508b4125ce9e84c5ce574ec8a7cf24f447b00fcd13a131adc6b1975
validation:
  plan_digest: dd0032fa5508b4125ce9e84c5ce574ec8a7cf24f447b00fcd13a131adc6b1975
  results:
  - check: CHECK-001
    result: pass
    evidence: docs/validation/database-migration-standards/CHECK-001.txt
    revision: Local implementation on 810dde74be87a6495310cb3b460233b9d12de017 with input SHA-256 6fb6a0b2ef6c699a29b45472af3d63e1f464b8a85d09e3e01e8364a3367e1d88
    input_digest_before: 6fb6a0b2ef6c699a29b45472af3d63e1f464b8a85d09e3e01e8364a3367e1d88
    input_digest_after: 6fb6a0b2ef6c699a29b45472af3d63e1f464b8a85d09e3e01e8364a3367e1d88
    context:
      execution: local
      environment: macOS arm64, Python 3.11.4, Git 2.50.1, requirements-validation.txt
      observed: true
  - check: CHECK-002
    result: pass
    evidence: docs/validation/database-migration-standards/CHECK-002.txt
    revision: Local implementation on 810dde74be87a6495310cb3b460233b9d12de017 with input SHA-256 ed80c9c992af6e599494ade5ae1d4bc331e060710a70d7f7a99e412a9ea95cf8
    input_digest_before: ed80c9c992af6e599494ade5ae1d4bc331e060710a70d7f7a99e412a9ea95cf8
    input_digest_after: ed80c9c992af6e599494ade5ae1d4bc331e060710a70d7f7a99e412a9ea95cf8
    context:
      execution: local
      environment: macOS arm64, Python 3.11.4, Git 2.50.1, requirements-validation.txt
      observed: true
  - check: CHECK-003
    result: pass
    evidence: docs/validation/database-migration-standards/CHECK-003.txt
    revision: Local implementation on 810dde74be87a6495310cb3b460233b9d12de017 with input SHA-256 7d396d5de32e8ece1804be385137bb9784e180a68ccfad0e0e41c9c07ebde7f8
    input_digest_before: 7d396d5de32e8ece1804be385137bb9784e180a68ccfad0e0e41c9c07ebde7f8
    input_digest_after: 7d396d5de32e8ece1804be385137bb9784e180a68ccfad0e0e41c9c07ebde7f8
    context:
      execution: local
      environment: macOS arm64, Python 3.11.4, Git 2.50.1, requirements-validation.txt
      observed: true
  - check: CHECK-004
    result: pass
    evidence: docs/validation/database-migration-standards/CHECK-004.txt
    revision: Local implementation on 810dde74be87a6495310cb3b460233b9d12de017 with input SHA-256 4953b1825493bb8d220cff32e2cc88e43699938e06ef57615f45d7d0cfcf30ac
    input_digest_before: 4953b1825493bb8d220cff32e2cc88e43699938e06ef57615f45d7d0cfcf30ac
    input_digest_after: 4953b1825493bb8d220cff32e2cc88e43699938e06ef57615f45d7d0cfcf30ac
    context:
      execution: local
      environment: macOS arm64, Python 3.11.4, Git 2.50.1, requirements-validation.txt
      observed: true
  - check: CHECK-005
    result: pass
    evidence: docs/validation/database-migration-standards/CHECK-005.md
    revision: Local implementation on 810dde74be87a6495310cb3b460233b9d12de017 with input SHA-256 c1b641431d05906293b6c49cd2b3dd8d44115f22be41011bb346db2adb57a4dc
    input_digest_before: c1b641431d05906293b6c49cd2b3dd8d44115f22be41011bb346db2adb57a4dc
    input_digest_after: c1b641431d05906293b6c49cd2b3dd8d44115f22be41011bb346db2adb57a4dc
    context:
      execution: local
      environment: macOS arm64, Python 3.11.4, Git 2.50.1, requirements-validation.txt
      observed: true
  assessments:
  - obligation:
      local:
        requirement: REQ-001
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    - CHECK-002
    evidence: docs/validation/database-migration-standards/CHECK-002.txt
    explanation: Exact provider selection included the shared policy once. Equivalent service histories with script and
      JSON inputs produced matching outcomes.
  - obligation:
      local:
        requirement: REQ-001
        scenario: 2
    result: pass
    checks:
    - CHECK-001
    - CHECK-005
    evidence: docs/validation/database-migration-standards/CHECK-005.md
    explanation: The previously pinned fixture still verified. The new snapshot required reviewed repinning. Invalid
      technology and lock tests passed and the PostgreSQL policy retained its five controls.
  - obligation:
      local:
        requirement: REQ-001
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    - CHECK-002
    evidence: docs/validation/database-migration-standards/CHECK-002.txt
    explanation: All tested profiles verified with an empty technology list and no migration assets. Policy applicability
      follows ownership even without a catalog key.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 1
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/database-migration-standards/CHECK-002.txt
    explanation: The orders and ledger histories shared a migration ID. Their reports isolated native paths by service
      and bound the comparison to the supplied commits.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 2
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/database-migration-standards/CHECK-002.txt
    explanation: Duplicate identities, gaps, missing inputs and changed bytes, modes or entries failed. Restoring the
      original and appending a correction succeeded.
  - obligation:
      local:
        requirement: REQ-002
        scenario: 3
    result: pass
    checks:
    - CHECK-002
    - CHECK-004
    evidence: docs/validation/database-migration-standards/CHECK-004.txt
    explanation: An explicitly registered baseline validated. Unrecognized target state and divergent applied history
      stopped the consumer fixture before any mutation.
  - obligation:
      local:
        requirement: REQ-003
        scenario: 1
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/database-migration-standards/CHECK-002.txt
    explanation: Committed bytes determined the result despite dirty files. Command-like content left the sentinel absent
      and an unchanged declaration failed with migration-required.
  - obligation:
      local:
        requirement: REQ-003
        scenario: 2
    result: pass
    checks:
    - CHECK-003
    - CHECK-004
    evidence: docs/validation/database-migration-standards/CHECK-004.txt
    explanation: The consumer suite initialized isolated table and document stores, upgraded prior data and verified
      both representations after reopening.
  - obligation:
      local:
        requirement: REQ-003
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    - CHECK-003
    - CHECK-004
    evidence: docs/validation/database-migration-standards/CHECK-004.txt
    explanation: Stale candidate, unavailable tool, missing revision, failed and skipped rehearsals and an unrelated
      failing test each prevented full readiness.
  - obligation:
      local:
        requirement: REQ-003
        scenario: 4
    result: pass
    checks:
    - CHECK-001
    - CHECK-003
    evidence: docs/validation/database-migration-standards/CHECK-003.txt
    explanation: Composition retained private local checks, public event selection and the internal path. Synthetic private
      replay detected changed refs.
  - obligation:
      local:
        requirement: REQ-004
        scenario: 1
    result: pass
    checks:
    - CHECK-004
    evidence: docs/validation/database-migration-standards/CHECK-004.txt
    explanation: Old readers saw a new write and an intervening old write survived interrupted copying and repeated reconciliation
      on both stores.
  - obligation:
      local:
        requirement: REQ-004
        scenario: 2
    result: pass
    checks:
    - CHECK-002
    - CHECK-004
    - CHECK-005
    evidence: docs/validation/database-migration-standards/CHECK-005.md
    explanation: Same-release removal failed structural validation. The fixture withheld removal independently for missing
      reconciliation, active clients and rollback support. Review rejects direct renames.
  - obligation:
      local:
        requirement: REQ-004
        scenario: 3
    result: pass
    checks:
    - CHECK-002
    - CHECK-004
    evidence: docs/validation/database-migration-standards/CHECK-004.txt
    explanation: An additive expansion passed alone. A later removal passed comparison and the consumer fixture permitted
      it only once all prerequisites held.
  - obligation:
      local:
        requirement: REQ-005
        scenario: 1
    result: pass
    checks:
    - CHECK-004
    evidence: docs/validation/database-migration-standards/CHECK-004.txt
    explanation: Matching context allowed one application, postcondition verification and a no-op replay. Two competing
      attempts produced one write sequence.
  - obligation:
      local:
        requirement: REQ-005
        scenario: 2
    result: pass
    checks:
    - CHECK-004
    evidence: docs/validation/database-migration-standards/CHECK-004.txt
    explanation: Incorrect target, digest, baseline, missing verification and lost authority blocked advancement. Attempts
      under exclusion could not repeat the same effect.
  - obligation:
      local:
        requirement: REQ-005
        scenario: 3
    result: pass
    checks:
    - CHECK-004
    evidence: docs/validation/database-migration-standards/CHECK-004.txt
    explanation: After a durable write the pending checkpoint prevented retry until reconciliation. The interrupted fixture
      resumed missing data only. Events omitted the payload marker.
  - obligation:
      local:
        requirement: REQ-006
        scenario: 1
    result: pass
    checks:
    - CHECK-004
    evidence: docs/validation/database-migration-standards/CHECK-004.txt
    explanation: After a dual write the previous reader retrieved the latest address before the old representation retired.
  - obligation:
      local:
        requirement: REQ-006
        scenario: 2
    result: pass
    checks:
    - CHECK-002
    - CHECK-004
    - CHECK-005
    evidence: docs/validation/database-migration-standards/CHECK-005.md
    explanation: Withholding authorization or recovery evidence blocked removal. The shared rules require review of owner,
      limits, rollback boundary and tested recovery.
  - obligation:
      local:
        requirement: REQ-006
        scenario: 3
    result: pass
    checks:
    - CHECK-004
    evidence: docs/validation/database-migration-standards/CHECK-004.txt
    explanation: The document store reopened after interrupted work. Forward correction restored the damaged address
      within 30 seconds and retained the later independent write.
  - obligation:
      local:
        requirement: REQ-007
        scenario: 1
    result: pass
    checks:
    - CHECK-005
    evidence: docs/validation/database-migration-standards/CHECK-005.md
    explanation: The three language variants produced identical exits and decisions in five comparisons. The technical
      walkthrough separated provider verification, inspection, history checks and rehearsal.
  - obligation:
      local:
        requirement: REQ-007
        scenario: 2
    result: pass
    checks:
    - CHECK-002
    - CHECK-004
    - CHECK-005
    evidence: docs/validation/database-migration-standards/CHECK-005.md
    explanation: The column and nested-field examples both preserved writes across interruption and rejected unsafe contraction.
      The guides identify tool and target checks for consumers.
  - obligation:
      regression:
        impact: 1
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/database-migration-standards/CHECK-001.txt
    explanation: Provider matrix covered every profile and criticality, empty selections and overlapping Python and FastAPI
      paths.
  - obligation:
      regression:
        impact: 1
        scenario: 4
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/database-migration-standards/CHECK-001.txt
    explanation: Unknown technology, invalid profile and invalid criticality remained unverified.
  - obligation:
      regression:
        impact: 1
        scenario: 5
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/database-migration-standards/CHECK-001.txt
    explanation: Existing provider regressions retained rejection of invalid pins, dirty checkouts and mismatched lock
      entries before execution.
  - obligation:
      regression:
        impact: 2
        scenario: 0
    result: pass
    checks:
    - CHECK-001
    - CHECK-005
    evidence: docs/validation/database-migration-standards/CHECK-005.md
    explanation: PostgreSQL still resolved with the shared rule. The five original requirements remained byte-identical.
  - obligation:
      regression:
        impact: 3
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    - CHECK-003
    evidence: docs/validation/database-migration-standards/CHECK-003.txt
    explanation: A failing independent unit suite prevented readiness even with passing history and rehearsal.
  - obligation:
      regression:
        impact: 3
        scenario: 4
    result: pass
    checks:
    - CHECK-002
    - CHECK-003
    evidence: docs/validation/database-migration-standards/CHECK-003.txt
    explanation: Inspection launched no command. Comparison hashed executable content without triggering its sentinel.
  - obligation:
      regression:
        impact: 4
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    - CHECK-003
    evidence: docs/validation/database-migration-standards/CHECK-003.txt
    explanation: Private composition had no hosted validation jobs. Synthetic local replay checked current head and target
      identities.
  - obligation:
      regression:
        impact: 4
        scenario: 2
    result: pass
    checks:
    - CHECK-001
    - CHECK-003
    evidence: docs/validation/database-migration-standards/CHECK-003.txt
    explanation: Public composition kept one eligible full-validation path and branch feedback separate.
  - obligation:
      regression:
        impact: 5
        scenario: 0
    result: pass
    checks:
    - CHECK-004
    - CHECK-005
    evidence: docs/validation/database-migration-standards/CHECK-005.md
    explanation: Missing destructive authorization blocked removal. Review confirmed scoped authority, recovery controls
      and restricted logs.
  findings: []
closure: prepared
---

# Database migration tasks

The [approved design](design.md) defines the check procedures and matrices. [ADR-0027](../../../docs/decisions/0027-engine-independent-database-migrations.md) keeps execution in the consumer. The two example stores below are test fixtures only.

## Dependencies and completion criteria

- [x] TASK-001 — Establish the common Standard and verify exact provider adoption.

  **Prerequisites.** No predecessor. All work requires approved Tasks and explicit implementation authorization.

  Add `standards/core/database-migrations.md` to `core.always` in `standards/index.yaml`. Define service ownership, history, rehearsal, compatibility, deployment, recovery and authorization obligations. Update the Standards overview and Unreleased notes. Extend `tests/execution/test_consumer.py` with the CHECK-001 provider matrix.

  **Done when** each profile resolves the shared policy once, PostgreSQL retains all five controls, and an unlisted store needs no fabricated technology key. Verify stateless projects need no migration tooling, old pins remain usable, and reviewed adoption updates the lock. Invalid context, provider and lock combinations still fail.

- [x] TASK-002 — Define the per-service history schema and test the record invariants.

  **Depends on TASK-001.** Add `schemas/migration-history.schema.yaml` and record validation under `validators/migrations/`. Exercise the approved `.versat/migrations/<service>.json` example in `tests/validators/test_migrations.py`. Keep the schema closed and versioned. Check input bounds, unique keys, ownership and scope, baseline, sequence, phase references, destructive classification, native artifact paths and recovery references.

  **Done when** CHECK-002 record cases accept equivalent histories with different native formats, allow independent services to reuse an ID and reject duplicate, ambiguous, malformed or unsafe records with a precise diagnostic.

- [x] TASK-003 — Implement and test read-only comparison of committed migration histories.

  **Depends on TASK-002.** Implement `validators/migrations/validate.py` and its usage reference. Compare trusted base and candidate blobs, validate explicit adoption and independently declared changes, enforce the frozen prefix, and check file modes, streamed digests and recovery content. Complete the temporary Git matrix in `tests/validators/test_migrations.py`.

  **Done when** CHECK-002 produces deterministic JSON and exits 0 for valid history, 1 for invalid history and 2 for unavailable evidence. Demonstrate rejection of rewritten history, missing artifacts, a declared change without an entry and premature contraction. Dirty files cannot change the result. Sentinel files remain untouched and validation launches no consumer code or database client.

- [x] TASK-004 — Rehearse compatible rollout and recovery in two disposable consumer stores.

  **Depends on TASK-002.** Build `tests/execution/test_migration_rehearsal.py` with temporary SQLite tables and JSON documents in a standard-library key-value store. Use the same order address scenario and independently verified postconditions for both. Exercise the full CHECK-004 matrix, including old and new writers, interrupted backfill, a crash after a durable write, competing deployments, rejected targets and missing authorization.

  **Done when** reopened stores preserve every expected write, retries produce no duplicate effects and unknown outcomes block promotion until reconciled. Show rollback before contraction, rejection of each missing removal prerequisite, authorized later removal and recovery within declared fixture limits. Audit records identify attempts without exposing synthetic secrets. Keep execution helpers inside tests.

- [x] TASK-005 — Exercise the consumer validation example and preserve visibility and evidence rules.

  **Depends on TASK-003 and TASK-004.** Add the opt-in example to `docs/guides/project-validation.md` and exercise it in `tests/execution/test_migration_integration.py`. Use the existing exact-provider verification, an independent change declaration and separate required history and rehearsal suites. Bind tested inputs, service, comparison base and candidate to the observed results.

  **Done when** CHECK-003 observes no execution during inspection, real counts during rehearsal and blocked promotion on stale, skipped, failed or missing evidence, including an unrelated required regression. Verify private local replay with changed refs, public validation once per eligible event and unchanged internal behavior. Preserve the existing private report format.

- [x] TASK-006 — Update living documentation and verify all three localized walkthroughs.

  **Depends on TASK-005.** Align the architecture overview, ADR index, Standards overview, validator reference, technical guide and changelog. Update `docs/user-docs/guides/validation-and-evaluations.md` and its Portuguese and Spanish siblings. Use the same two examples from adoption through an unsafe rename, phased replacement, deployment and recovery.

  **Done when** the CHECK-005 walkthrough matches actual commands and observed decisions in each language. Verify links, terminology, continued PostgreSQL obligations, approval boundaries and publication prerequisites. Readers can distinguish structural validation, consumer rehearsal and authorization for a specific target.

- [x] TASK-007 — Validate the complete implementation and assess every obligation.

  **Depends on TASK-006.** Follow the [validation plan](design.md#validation-plan) for CHECK-001 through CHECK-005 on the completed candidate, including `./scripts/validate/run.sh --quality-base origin/main`. Capture each check's declared inputs before and after execution, actual revision, environment, attempts and sanitized evidence under `docs/validation/database-migration-standards/`. Record the current Tasks digest and assess each mapped obligation.

  **Done when** all five required checks pass on current inputs, all 21 acceptance scenarios and nine regression obligations have supporting observations and no unresolved finding remains. Reassess affected checks after corrections. Keep unavailable evidence unverified. Remote CI, PR review, publication and a real consumer deployment remain separate outcomes.

## Sequencing and risks

After the shared record contract in TASK-002, the history comparator and consumer rehearsals can proceed independently. They converge in TASK-005. The main risks are omitted service declarations, stale revision evidence and unsafe retries after partial execution. Review service inventory independently, compare trusted inputs and verify persisted state before allowing further writes. Test fixtures cannot certify a production engine.

## Planning review

The developer approved Tasks R1 and explicitly requested implementation.

## Progress

All seven tasks completed locally under the approved scope. The implementation retains consumer-owned execution and the existing visibility policy.

## Validation evidence

Five local checks passed with matching input snapshots. All 21 acceptance scenarios and nine retained obligations were assessed. See the [review](../../../docs/validation/database-migration-standards/CHECK-005.md) and adjacent check logs. Consumer production readiness and remote checks still require independent verification at adoption and delivery.

## Delivery

The developer authorized documentary closure, commit and PR creation. All five checks were repeated after updating the branch to 810dde7 (0.7.0). The dossier is prepared for review. Remote checks, review and merge remain separate.
