---
sdd_version: 3
change: terraform-consumer-iac
requirements: [REQ-001, REQ-003, REQ-004, REQ-005, REQ-006, REQ-007, REQ-008, REQ-009, REQ-010, REQ-011]
adrs: [docs/decisions/0029-terraform-consumer-boundary.md, docs/decisions/0030-operational-lifecycle.md]
validation:
  - id: CHECK-001
    description: Retain full package and consumer regressions.
    requirements: [REQ-001, REQ-003, REQ-004, REQ-005, REQ-006, REQ-007, REQ-008, REQ-009, REQ-010, REQ-011]
    required: true
    method:
      kind: automated
      procedure: >-
        Run ./scripts/validate/run.sh --quality-base origin/main from the reviewed Harness revision with full history, locked Python tools and current advisory access. Require clean quality, localization, plugin, policy, SDD and complete validator, execution and Skill helper suites. Record comparison revision, suite counts and attempts. Reproduce missing inputs, stale checks and broken coverage as non-passing cases.
    inputs:
      include: [AGENTS.md, CLAUDE.md, VERSION, CHANGELOG.md, README.md, README.pt.md, README.es.md, plugin.json, .agents, .claude-plugin, .codex-plugin, .github, requirements-validation.in, requirements-validation.txt, ruff.toml, agents, skills, standards, schemas, project-templates, scripts, validators, tests, sdd, specs, docs/architecture, docs/decisions, docs/user-docs, docs/guides, resources]
      exclude: []
    outputs: [docs/validation/terraform-consumer-iac/check-001]
    execution: local
  - id: CHECK-002
    description: Prove manifest compatibility, ownership and lifecycle transitions.
    requirements: [REQ-001, REQ-008, REQ-009, REQ-011]
    required: true
    method:
      kind: automated
      procedure: >-
        Run the proposed tests/execution/test_infrastructure_context.py through unittest discovery and the proposed tests/execution/check_stage_migration.py rehearsal based on tests/execution/check_domain_migration.py. Verify the migration, profile, ownership and promotion matrix below against clean exact provider fixtures. Assert actual exit codes and unchanged prior pins, custom settings and unrelated files.
    inputs:
      include: [AGENTS.md, CLAUDE.md, VERSION, CHANGELOG.md, README.md, README.pt.md, README.es.md, plugin.json, .agents, .claude-plugin, .codex-plugin, .github, requirements-validation.in, requirements-validation.txt, ruff.toml, agents, skills, standards, schemas, project-templates, scripts, validators, tests, sdd, specs, docs/architecture, docs/decisions, docs/user-docs, docs/guides, resources]
      exclude: []
    outputs: [docs/validation/terraform-consumer-iac/check-002]
    execution: local
  - id: CHECK-003
    description: Exercise the Terraform reference and fail closed on unsafe or incomplete inputs.
    requirements: [REQ-001, REQ-003, REQ-004, REQ-005, REQ-009, REQ-011]
    required: true
    method:
      kind: automated
      procedure: >-
        Run the proposed python tests/execution/check_terraform_reference.py from a prepared isolated host. Execute the normal wrapper on every reference root with verified tool and provider artifacts. Assert nonempty mock plan runs and lint results. Run negative controls and confirm no backend access, secret disclosure or apply. Record versions, digests, counts and per-root outcomes.
    inputs:
      include: [AGENTS.md, CLAUDE.md, VERSION, CHANGELOG.md, README.md, README.pt.md, README.es.md, plugin.json, .agents, .claude-plugin, .codex-plugin, .github, requirements-validation.in, requirements-validation.txt, ruff.toml, agents, skills, standards, schemas, project-templates, scripts, validators, tests, sdd, specs, docs/architecture, docs/decisions, docs/user-docs, docs/guides, resources]
      exclude: []
    outputs: [docs/validation/terraform-consumer-iac/check-003]
    execution: local
  - id: CHECK-004
    description: Rehearse deployment, rollback and service recovery in a disposable lab.
    requirements: [REQ-003, REQ-004, REQ-005, REQ-006, REQ-007, REQ-011]
    required: true
    method:
      kind: manual
      procedure: >-
        Run the proposed python tests/execution/check_service_recovery.py in the reviewed local lab. Follow the deployment and recovery protocol below from a clean fixture. Require measured healthy traffic, safe failure and rollback, file and record parity, bounded recovery and correct refusal on induced faults. Independently review a second operator replay. Retain lab evidence separately from cloud claims.
      reason: An independent operator must demonstrate that the instructions suffice without author knowledge.
    inputs:
      include: [AGENTS.md, CLAUDE.md, VERSION, CHANGELOG.md, README.md, README.pt.md, README.es.md, plugin.json, .agents, .claude-plugin, .codex-plugin, .github, requirements-validation.in, requirements-validation.txt, ruff.toml, agents, skills, standards, schemas, project-templates, scripts, validators, tests, sdd, specs, docs/architecture, docs/decisions, docs/user-docs, docs/guides, resources]
      exclude: []
    outputs: [docs/validation/terraform-consumer-iac/check-004]
    execution: local
  - id: CHECK-005
    description: Verify local-only private validation, candidate replay, public CI and release classification.
    requirements: [REQ-008, REQ-009, REQ-010, REQ-011]
    required: true
    method:
      kind: automated
      procedure: >-
        Run unittest discovery for the proposed tests/execution/test_infrastructure_visibility.py and retained test_ci.py, test_private_candidate.py and test_product_release.py under tests/execution. Exercise actual asset composition, the local pre-PR command and candidate verification on synthetic repositories with controlled observations. Check the visibility matrix, conflicting workflows, missing local prerequisites and evidence rejection below. Retain independent checks and release classification.
    inputs:
      include: [AGENTS.md, CLAUDE.md, VERSION, CHANGELOG.md, README.md, README.pt.md, README.es.md, plugin.json, .agents, .claude-plugin, .codex-plugin, .github, requirements-validation.in, requirements-validation.txt, ruff.toml, agents, skills, standards, schemas, project-templates, scripts, validators, tests, sdd, specs, docs/architecture, docs/decisions, docs/user-docs, docs/guides, resources]
      exclude: []
    outputs: [docs/validation/terraform-consumer-iac/check-005]
    execution: local
  - id: CHECK-006
    description: Verify actual Skill behavior with independent observations.
    requirements: [REQ-001, REQ-008, REQ-009, REQ-010, REQ-011]
    required: true
    method:
      kind: manual
      procedure: >-
        Use docs/guides/skill-evaluations.md and tests/skills/verification.py with the six proposed versioned cases below. Collect before and after artifacts, observed actions, independent replay and each attempted result. Require correct routing, stops, authorization and evidence in every case. No inferred pass for missing observations.
      reason: Skill decisions require native supervised execution and independent inspection.
    inputs:
      include: [AGENTS.md, CLAUDE.md, VERSION, CHANGELOG.md, README.md, README.pt.md, README.es.md, plugin.json, .agents, .claude-plugin, .codex-plugin, .github, requirements-validation.in, requirements-validation.txt, ruff.toml, agents, skills, standards, schemas, project-templates, scripts, validators, tests, sdd, specs, docs/architecture, docs/decisions, docs/user-docs, docs/guides, resources]
      exclude: []
    outputs: [docs/validation/terraform-consumer-iac/check-006]
    execution: local
  - id: CHECK-007
    description: Review cloud contracts, runbooks and operational evidence boundaries.
    requirements: [REQ-001, REQ-003, REQ-004, REQ-005, REQ-006, REQ-007, REQ-009, REQ-010, REQ-011]
    required: true
    method:
      kind: review
      procedure: >-
        Compare the three reference configurations, cost worksheet and integration contracts with their runbooks. Replay synthetic drift, plan authorization, promotion, private workflow conflicts and recovery decisions from the negative matrix. Require an owner, observation, failure action and evidence boundary for each claim. Verify the second operator record and identify unverified destinations.
      reason: Human review is required for ownership, provider parity, cost assumptions, trust and runbook usability.
    inputs:
      include: [AGENTS.md, CLAUDE.md, VERSION, CHANGELOG.md, README.md, README.pt.md, README.es.md, plugin.json, .agents, .claude-plugin, .codex-plugin, .github, requirements-validation.in, requirements-validation.txt, ruff.toml, agents, skills, standards, schemas, project-templates, scripts, validators, tests, sdd, specs, docs/architecture, docs/decisions, docs/user-docs, docs/guides, resources]
      exclude: []
    outputs: [docs/validation/terraform-consumer-iac/check-007]
    execution: local
  - id: CHECK-008
    description: Follow the published paths in all supported languages.
    requirements: [REQ-001, REQ-008, REQ-009, REQ-010, REQ-011]
    required: true
    method:
      kind: review
      procedure: >-
        Run bash scripts/validate/localization.sh and follow the English, Portuguese and Spanish guides on clean MVP and production fixtures. Exercise stage capture, prior-pin rollback, promotion, invalid plan diagnosis, local evidence recovery and private workflow remediation. Compare decisions, references, terminal results and limitations. Require working links and matching meaning.
      reason: Mechanical language coverage cannot establish semantic parity or successful independent use.
    inputs:
      include: [AGENTS.md, CLAUDE.md, VERSION, CHANGELOG.md, README.md, README.pt.md, README.es.md, plugin.json, .agents, .claude-plugin, .codex-plugin, .github, requirements-validation.in, requirements-validation.txt, ruff.toml, agents, skills, standards, schemas, project-templates, scripts, validators, tests, sdd, specs, docs/architecture, docs/decisions, docs/user-docs, docs/guides, resources]
      exclude: []
    outputs: [docs/validation/terraform-consumer-iac/check-008]
    execution: local
coverage:
  - scenario: {requirement: REQ-001, scenario: 1}
    applicability: required
    checks: [CHECK-002, CHECK-006]
  - scenario: {requirement: REQ-001, scenario: 2}
    applicability: required
    checks: [CHECK-003]
  - scenario: {requirement: REQ-001, scenario: 3}
    applicability: required
    checks: [CHECK-002, CHECK-003]
  - scenario: {requirement: REQ-001, scenario: 4}
    applicability: required
    checks: [CHECK-002, CHECK-006]
  - scenario: {requirement: REQ-003, scenario: 1}
    applicability: required
    checks: [CHECK-003, CHECK-004, CHECK-007]
  - scenario: {requirement: REQ-003, scenario: 2}
    applicability: required
    checks: [CHECK-003, CHECK-007]
  - scenario: {requirement: REQ-003, scenario: 3}
    applicability: required
    checks: [CHECK-003, CHECK-007]
  - scenario: {requirement: REQ-004, scenario: 1}
    applicability: required
    checks: [CHECK-003, CHECK-007]
  - scenario: {requirement: REQ-004, scenario: 2}
    applicability: required
    checks: [CHECK-003, CHECK-007]
  - scenario: {requirement: REQ-004, scenario: 3}
    applicability: required
    checks: [CHECK-004, CHECK-007]
  - scenario: {requirement: REQ-005, scenario: 1}
    applicability: required
    checks: [CHECK-003, CHECK-007]
  - scenario: {requirement: REQ-005, scenario: 2}
    applicability: required
    checks: [CHECK-003, CHECK-004]
  - scenario: {requirement: REQ-005, scenario: 3}
    applicability: required
    checks: [CHECK-003, CHECK-007]
  - scenario: {requirement: REQ-006, scenario: 1}
    applicability: required
    checks: [CHECK-004, CHECK-007]
  - scenario: {requirement: REQ-006, scenario: 2}
    applicability: required
    checks: [CHECK-001, CHECK-004, CHECK-007]
  - scenario: {requirement: REQ-006, scenario: 3}
    applicability: required
    checks: [CHECK-004, CHECK-007]
  - scenario: {requirement: REQ-007, scenario: 1}
    applicability: required
    checks: [CHECK-004, CHECK-007]
  - scenario: {requirement: REQ-007, scenario: 2}
    applicability: required
    checks: [CHECK-004, CHECK-007]
  - scenario: {requirement: REQ-007, scenario: 3}
    applicability: required
    checks: [CHECK-004, CHECK-007]
  - scenario: {requirement: REQ-008, scenario: 1}
    applicability: required
    checks: [CHECK-001, CHECK-006]
  - scenario: {requirement: REQ-008, scenario: 2}
    applicability: required
    checks: [CHECK-002, CHECK-006, CHECK-008]
  - scenario: {requirement: REQ-008, scenario: 3}
    applicability: required
    checks: [CHECK-002, CHECK-005]
  - scenario: {requirement: REQ-008, scenario: 4}
    applicability: required
    checks: [CHECK-006, CHECK-008]
  - scenario: {requirement: REQ-008, scenario: 5}
    applicability: required
    checks: [CHECK-006]
  - scenario: {requirement: REQ-009, scenario: 1}
    applicability: required
    checks: [CHECK-003]
  - scenario: {requirement: REQ-009, scenario: 2}
    applicability: required
    checks: [CHECK-005, CHECK-006]
  - scenario: {requirement: REQ-009, scenario: 3}
    applicability: required
    checks: [CHECK-005, CHECK-006]
  - scenario: {requirement: REQ-009, scenario: 4}
    applicability: required
    checks: [CHECK-005, CHECK-006, CHECK-007, CHECK-008]
  - scenario: {requirement: REQ-009, scenario: 5}
    applicability: required
    checks: [CHECK-001, CHECK-005]
  - scenario: {requirement: REQ-009, scenario: 6}
    applicability: required
    checks: [CHECK-002, CHECK-005]
  - scenario: {requirement: REQ-009, scenario: 7}
    applicability: required
    checks: [CHECK-001, CHECK-003, CHECK-005]
  - scenario: {requirement: REQ-010, scenario: 1}
    applicability: required
    checks: [CHECK-008]
  - scenario: {requirement: REQ-010, scenario: 2}
    applicability: required
    checks: [CHECK-005, CHECK-007, CHECK-008]
  - scenario: {requirement: REQ-011, scenario: 1}
    applicability: required
    checks: [CHECK-002, CHECK-006]
  - scenario: {requirement: REQ-011, scenario: 2}
    applicability: required
    checks: [CHECK-002, CHECK-003]
  - scenario: {requirement: REQ-011, scenario: 3}
    applicability: required
    checks: [CHECK-006, CHECK-007]
  - scenario: {requirement: REQ-011, scenario: 4}
    applicability: required
    checks: [CHECK-002, CHECK-004, CHECK-005]
  - scenario: {requirement: REQ-011, scenario: 5}
    applicability: required
    checks: [CHECK-002, CHECK-005]
regression:
  - obligation: {impact: 1, scenario: 1}
    checks: [CHECK-002]
    rationale: Validate every composed profile without a business domain.
  - obligation: {impact: 1, scenario: 2}
    checks: [CHECK-006]
    rationale: Observe shared-library discovery without introducing a domain or guessing stage.
  - obligation: {impact: 1, scenario: 3}
    checks: [CHECK-002, CHECK-005]
    rationale: Keep all three visibility values and reject missing or unexpected fields.
  - obligation: {impact: 2, scenario: 2}
    checks: [CHECK-002, CHECK-008]
    rationale: Migrate a prior consumer while preserving custom settings and checking regenerated selections.
  - obligation: {impact: 2, scenario: 3}
    checks: [CHECK-002]
    rationale: Verify unchanged old pins and restore the prior compatible set after migration.
  - obligation: {impact: 3, scenario: 0}
    checks: [CHECK-003, CHECK-004, CHECK-007]
    rationale: Retain review, drift, state safety and proportional recovery checks across profiles.
  - obligation: {impact: 4, scenario: 0}
    checks: [CHECK-002, CHECK-007]
    rationale: Keep production ownership and deployment obligations with or without persistent data.
  - obligation: {impact: 5, scenario: 2}
    checks: [CHECK-002]
    rationale: Validate the clean base example with its exact matching provider and lock.
  - obligation: {impact: 5, scenario: 3}
    checks: [CHECK-002]
    rationale: Check deduplication for overlapping technologies, all profiles and criticalities.
  - obligation: {impact: 5, scenario: 4}
    checks: [CHECK-002]
    rationale: Reject unknown context values before running suites.
  - obligation: {impact: 5, scenario: 5}
    checks: [CHECK-002]
    rationale: Reject dirty providers and incomplete, extra, duplicate or incorrect lock entries.
  - obligation: {impact: 6, scenario: 1}
    checks: [CHECK-005, CHECK-006]
    rationale: Verify private bootstrap selects local assets without a preference prompt and schedules no Harness validation jobs on push, PR creation or update, including optional and self-hosted jobs.
  - obligation: {impact: 6, scenario: 3}
    checks: [CHECK-005, CHECK-006, CHECK-008]
    rationale: Require a reviewable private workflow migration that preserves custom checks, identifies protection conflicts, pins the provider and rehearses rollback. Unresolved validation jobs prevent readiness.
  - obligation: {impact: 7, scenario: 2}
    checks: [CHECK-005]
    rationale: Deduplicate public validation for a shared push and PR head and retest changed merge inputs.
  - obligation: {impact: 8, scenario: 1}
    checks: [CHECK-005]
    rationale: Replay private local candidate and archive verification with the full required suite.
  - obligation: {impact: 8, scenario: 2}
    checks: [CHECK-005]
    rationale: Move head and target independently and reject stale private candidate evidence even when the merge base is unchanged.
  - obligation: {impact: 8, scenario: 3}
    checks: [CHECK-001, CHECK-005]
    rationale: Keep pending or failed independent evidence blocking after a suite pass.
  - obligation: {impact: 9, scenario: 1}
    checks: [CHECK-001, CHECK-006]
    rationale: Check digest-bound review and actual approval provenance.
  - obligation: {impact: 9, scenario: 2}
    checks: [CHECK-006]
    rationale: Ensure planning alone never starts implementation or deployment.
  - obligation: {impact: 10, scenario: 1}
    checks: [CHECK-001]
    rationale: Reject a plan that omits a boundary scenario.
  - obligation: {impact: 10, scenario: 2}
    checks: [CHECK-001]
    rationale: Allow a maintained check to satisfy several mapped scenarios.
  - obligation: {impact: 10, scenario: 3}
    checks: [CHECK-001]
    rationale: Reject exclusions without a scoped reason.
  - obligation: {impact: 11, scenario: 0}
    checks: [CHECK-003, CHECK-007]
    rationale: Inspect privilege separation and seed secret markers to test report redaction.
  - obligation: {impact: 12, scenario: 1}
    checks: [CHECK-001]
    rationale: Reproduce the existing Python graphs alongside the separate Terraform locks.
  - obligation: {impact: 12, scenario: 2}
    checks: [CHECK-001, CHECK-003]
    rationale: Retain package lock, drift, source and conflict failures alongside module checks.
  - obligation: {impact: 13, scenario: 1}
    checks: [CHECK-001, CHECK-004]
    rationale: Exercise concurrent writes and resumable backfill with both versions.
  - obligation: {impact: 13, scenario: 2}
    checks: [CHECK-001, CHECK-004]
    rationale: Fail premature removal and incompatible renames while older clients remain.
  - obligation: {impact: 13, scenario: 3}
    checks: [CHECK-001, CHECK-004]
    rationale: Allow later removal only after reconciliation, retirement and rollback checks.
  - obligation: {impact: 14, scenario: 0}
    checks: [CHECK-004, CHECK-007]
    rationale: Verify measured objectives and actionable alert ownership within the applicable stage.
  - obligation: {impact: 15, scenario: 1}
    checks: [CHECK-006]
    rationale: Use fresh native cases with independent artifact replay and disclosed limits.
  - obligation: {impact: 15, scenario: 4}
    checks: [CHECK-006]
    rationale: Retain failed, unavailable, interrupted and over-budget observations without cherry-picking.
  - obligation: {impact: 16, scenario: 1}
    checks: [CHECK-008]
    rationale: Compare public English guidance with Portuguese and Spanish versions.
  - obligation: {impact: 16, scenario: 2}
    checks: [CHECK-008]
    rationale: Distinguish localized entry points from English technical references.
review:
  revision: 2
  state: approved
  blockers: []
  upstream:
    proposal: 8cdde8f7d84f62cec195543e9149000ef6c474d4bf4ae432ee702c33b7fc511f
  approval:
    source: "Developer reply to the joint request to approve Issue #25 Design R2, ADR-0029 and ADR-0030 and proceed to Tasks"
    quote: "Sim"
    revision: 2
    digest: 6e292059e708728262e4d486210800eea3b9a819141f71df6745d27d2b4184d3
---

# Design

[Issue #25](https://github.com/versat-labs/versat-ai-harness/issues/25) · Design R2 · Proposal and Requirements R4 · Harness source 0.7.0 at `ceb4934`

## Decision set

Review these two drafts together. Their raw SHA-256 values bind this review to the exact proposed text. A substantive revision reopens this gate.

- [ADR-0029 — Use Terraform for infrastructure owned by consumer projects](../../../docs/decisions/0029-terraform-consumer-boundary.md) — `b03fff3d7feee1bc159b460f79684f97c2f22b5a35c722485e5ab8c21459b863`
- [ADR-0030 — Record operational stage in the project manifest](../../../docs/decisions/0030-operational-lifecycle.md) — `a51858293841c069177f8f945137dc50c40ce716b9ca5c6f75d923d9b7cb737e`

### What changes in R2

Keep [ADR-0024](../../../docs/decisions/0024-private-local-pre-pr-validation.md) intact. Visibility alone determines where consumer validation runs. Reuse the private local command and candidate verifier for the new infrastructure checks. Project manifest v3 introduces operational stage independently of execution location. The existing private validation configuration remains v2.

## Current state

The closed project v2 schema and `scripts/testing/provider.py` enforce identity and exact Standards selection. The index has an infrastructure profile but no Terraform technology. The profile and software guidance do not identify an application that manages only a mailing list. The private validation template composes local checks. `scripts/testing/pre_pr.py`, `validators/testing/candidate.py` and the selected archive guard bind a private report to observed refs. The release path also uses this mechanism for a different candidate shape.

All changes below are proposed for a future exact provider revision. Current pins keep their contracts. The Harness is the provider, so no root consumer identity, real cloud account, Terraform import, or application deployment is needed to define the standard. REQ-002 remains deferred. Its number is reserved.

## Proposed design

### Resolve ownership before selecting tools (REQ-001, REQ-011)

Use `standards/index.yaml` to select a new core infrastructure Standard for every profile, and `technologies/terraform.md` when `terraform` is declared. The core rule triggers only where resources are managed. Align the infrastructure and software profiles with it. Keep access and data protection in Security, telemetry and recovery objectives in Observability, service histories in Database Migrations, and execution rules in Testing. Review dependencies and license provenance through the existing controls. No policy text is copied into Skills.

The composed base supplies one project schema v3 example. Bootstrap replaces the example with confirmed values. The new required field is `project.lifecycle_stage`. Keep index v2 and lock v1. The following is a synthetic consumer after owner confirmation.

```yaml
schema_version: 3
project:
  name: content-site
  description: Publish documentation and manage subscriptions
  profile: software
  owner: content-team
  visibility: private
  criticality: medium
  lifecycle_stage: development
technologies: [terraform]
```

Record ownership, operational use, stage rationale, commitments, deferred controls and their triggers in the living product overview. Link the reviewed change and owner decision. A sample value in a template cannot establish that review. Use a versioned `.versat/infrastructure.yaml` for owning consumers to bind each deployable root to an owner, repository-relative directory, target alias, state scope, managed capabilities, exact CLI version and integrity reference, module provenance and drift schedule. Bind the reviewed product decision and runbook paths. The file contains references, never credentials. Require distinct state scopes and disallow traversal, symlinks and overlapping ownership. Reusable modules and test fixtures need explicit classification, not fake deployment roots.

Compare declared roots with tracked Terraform sources, locks and prior ownership on both sides of the trusted diff. A missing root or declaration, new unclassified files, conflicting scope or removal without reviewed retirement cannot silently turn checks off. Validate managed ownership against `technologies` after identity and provider verification. A pure API consumer with no owned resources needs no inventory or CLI. Static discovery cannot find an undeclared SaaS dependency without a file. Reviewers compare the product inventory to the change and flag unknown ownership. Record provider limitations for resources lacking Terraform coverage and require a reviewed resolution before claiming full management.

### Operational decision (REQ-006 through REQ-011)

Add a pure evaluation under `validators/infrastructure/`. Feed it the verified identity, reviewed product decision, target, present and intended use, commitments, resource scope and available observations. Return applicable controls, justified deferrals with triggers, failed or unverified controls and reasons. Keep the manifest authoritative for declared stage and preserve conflicting evidence. Reviewers resolve factual conflicts. A missing observation cannot establish inactivity.

| Case | Effective obligations and decision |
| --- | --- |
| Development-only CMS and list | Keep security, ownership, reproducibility and testing. One development target suffices. No database, persistent test tier, Kubernetes, HA, zero-downtime release, DR, failover or chaos exercise by default. |
| Service commitment during development | Add the corresponding checks, for example restore verification for promised recovery. Retain criticality-based backup and recovery considerations even when a full drill is deferred. |
| Live MVP, new production target or real internal use | Require production checks before promotion. A development label conflicts with real use. Stage the owner-reviewed transition and resolve discrepancies before readiness. |
| Production with a staging test | Preserve production obligations. A staging pass describes that target only. |
| Deprecated or reactivated | Require production protections while serving or retirement is uncertain. Verify shutdown, retention and disposal before relaxing controls. Reassess reactivation before traffic. |
| Missing, invalid or conflicting stage | Report the specific signal and owner action. Require review, block affected readiness and never auto-edit the manifest. |

Recompute before every change, validation, release assessment and promotion, including first use, changed target, operational use, availability or recovery commitments, deprecation and reactivation. A production destination requires production evidence even if the deployment has no new version. Keep planned deployment distinct from publication. A change to the stage declaration or validation contract is a functional change under ADR-0025, outside routine release classification.

## Boundaries and contracts

| Component | Responsibility |
| --- | --- |
| `project-bootstrap`, `project-maintenance` | Confirm stage with the owner, verify visibility and show local workflow conflicts and the reviewable migration. Do not generate a new Terraform estate or import existing resources. |
| `versat-sdd` and the four existing workflows | At planning classify create, update, retire or no impact. Carry target, cost, risks, controls and deferrals through Design, Tasks, implementation, check observations and archival. Preserve the three human gates. |
| `architecture-review`, `project-audit` | Review trust, service ownership, portability and recovery. Run applicable deterministic checks first in audit. Return verified, failing and unverified findings without edits or cloud mutation. |
| `project-release` and consumer promotion | Verify stage, target and current evidence independently of release classification. The consumer owns the final deployment gate even without a release operation. |
| `scripts/testing/`, proposed `scripts/infrastructure/` | Collect bounded Git inputs and execution observations. Invoke only reviewed native tools through the explicit adapter. Preserve existing wrapper, required suites and custom integrations. |
| `validators/infrastructure/`, `validators/testing/`, `validators/sdd/` | Evaluate contracts, normalized reports, evidence freshness and archive eligibility without launching tools or making network calls. |

### Terraform execution (REQ-001, REQ-003, REQ-009)

1. The existing consumer wrapper verifies the selected provider, Standards lock and reviewed input scope. Run infrastructure discovery even when the candidate tries to remove its suite. Compare candidate and trusted configuration. Missing coverage is unverified. Route each applicable root through an explicit check and a counted test adapter in `.versat/validation.yaml`.
2. Verify the exact CLI distribution and checksum, approved provider sources, platform checksums in each committed `.terraform.lock.hcl`, immutable remote module revisions and checked content digests. Bind local modules to the tree. Reject floating tags, unreviewed plugin sources, unsafe paths and unresolved dependency graphs. Keep native package advisory checks intact.
3. Run `terraform fmt -check -recursive`, [backend-free initialization](https://developer.hashicorp.com/terraform/cli/commands/init) with `-backend=false -input=false -lockfile=readonly`, `terraform validate -json`, pinned TFLint with reviewed plugins and `terraform test -json` on isolated mock-only fixtures. Preflight HCL with a structured parser and reject implicit apply, unmapped provider aliases, real providers, external execution and unreviewed overrides. Use dedicated test roots without live backend declarations where needed. Fail closed on unsupported constructs. Keep approved dependencies in a prepared read-only mirror, ephemeral writable data outside source, no cloud credentials, metadata access or uncontrolled network egress. A temporary directory alone cannot supply isolation.
4. Evaluate typed changes from sanitized plan fixtures and consumer-supplied restricted observations. Check resource action, target, network path, access, destructive changes and evidence completeness. Treat unknown security-critical values as unverified. Report root, rule and safe remediation. Native test failures, malformed reports, missing tools, zero executions or all skipped tests cannot pass. Use exit 0 for complete success, 1 for violations and 2 for unverifiable inputs at the adapter boundary. Preserve nonzero wrapper failure.
5. The consumer generates the real plan separately under scoped authority. Bind an opaque plan digest to the repository and revision, provider and module locks, inputs, target account and workspace, state lineage and serial, expiry and authorized reviewer. Protect the full plan and JSON like state. Acquire execution exclusion, reconfirm target, freshness and drift, then apply only the approved saved plan. Stop on divergence, concurrent change, stale or destructive intent without specific approval. Reconcile an interrupted operation before retrying. Never run apply from ordinary validation.

## Data, security and permissions

Use encrypted state, per-owner and per-environment access, exclusive writes and versioned remote storage for shared state. Keep a recoverable backend bootstrap path independent of the service. The consumer schedules drift checks and repeats them before changes. An emergency manual edit opens an owner reconciliation decision. Compare a recovered state with actual resource identities and require a safe plan before resuming writes. Restoring old state blindly could duplicate live resources.

### Validation by repository visibility (REQ-008, REQ-009, REQ-010)

Apply the current [Testing Standard](../../../standards/core/testing.md) and [private pre-PR procedure](../../../docs/guides/project-validation.md#private-pre-pr-validation). The provider repository still runs its own required CI. Consumer execution follows the verified consumer visibility.

| Consumer | Composition and execution | Required observation |
| --- | --- | --- |
| Private, any plan | Only the reviewed local reference environment. Compose the shared wrapper for the Python example and retain custom suites. | No Harness Actions jobs on pushes, PR creation or updates, including optional reports, conditional steps and self-hosted runners. |
| Public | Keep existing hosted validation where adopted. Use the same infrastructure rules as local checks. | One full run for identical reviewed push and PR inputs. Changed comparison inputs require fresh evidence. |
| Internal | Preserve the existing execution contract. | Confirm the configured checks remain in place without automatically adding or removing workflows. |

**Bootstrap and maintenance.** Run `scripts/bootstrap/validation_assets.py` from the exact provider. Compare the declared visibility with independently observed repository visibility before claiming verified setup. Treat a missing observation as unverified and a mismatch as a conflict. No billing lookup, execution preference, private exception or external scheduling service is needed. The existing helper inventories local workflow files. Reviewers also inspect reusable, mixed-purpose and inherited jobs, triggers, optional reports, status contexts and applicable branch protections. An empty local directory alone cannot establish the absence of scheduled jobs.

For a private repository with existing validation workflows, prepare a reviewed diff that moves the affected checks to the local entry point, preserves custom checks, unrelated automation, stronger controls and exact pins, and identifies conflicting platform requirements. Coordinate any necessary administrative change separately. Keep readiness blocked while a Harness validation job can run in Actions or an independent required check remains unresolved. A skipped step still leaves a scheduled job. Verify the final setup against actual workflows and relevant event history when authorized. Missing observations remain explicit.

**Local candidate evidence.** Use the existing consumer command `bash scripts/validate/run.sh --pre-pr --target origin/main --change <change-id>` on the reviewed reference machine for a functional candidate. Keep the existing product-release path for a mechanically classified routine release. The full run includes the declared IaC roots and module sources, tool and provider locks, reviewed product decision, target and commitments in the input scope. Keep confidential values outside that scope. Record the applicable stage decision and safe evidence references with the checks. Compare current external facts separately at review and promotion.

Keep the SDD dossier's pre-archive results separate from the final candidate report. Reuse `scripts/testing/pre_pr.py`, `validators/testing/candidate.py` and the selected archive guard. The restricted, sanitized report binds the repository, head, target tip, merge base, exact provider, input digest, reference environment, execution origin and suite outcomes. Preserve the functional Tasks digest or the routine release contract, version and tree. Reviewers compare the digest and observed PR refs and can replay locally. Reject hosted substitutes, stale refs, mismatched inputs, missing checks and partial runs. Independent service checks, supervised observations and human review retain their own authority.

**Recovery.** If the local environment is unavailable, leave validation pending. Restore the reviewed machine or an equivalent verified environment, exact dependencies, baseline history and candidate refs. Run the complete local command again. Reassess affected checks when the stage, actual use, target or commitments change, even if the Git tree has not changed. A remote job cannot substitute for this run.

## Operations and observability

### Reference capabilities (REQ-004, REQ-005)

Keep the proposed runnable fixtures in `tests/fixtures/infrastructure/` with `mvp/` and `production/{azure,google,aws}/` roots, independent module locks, a common synthetic service, mock test files and a per-cloud capability table. Share only the tested interfaces. Put the consumer validation overlay alongside the other optional assets in `project-templates/artifacts/validation/`. The overlay references the pinned provider and does not scaffold resource definitions into consumer projects.

Use separate Azure, Google Cloud and AWS roots for the same full example. Compare declared inputs for region, service ports, private ranges, public entry, capacity and availability. Return service endpoints, private network references, identities and monitoring references. Distinct implementations expose gaps explicitly.

| Capability | Azure | Google Cloud | AWS |
| --- | --- | --- | --- |
| Network and DMZ | VNet, subnet policies and firewall | VPC, subnets and firewall policies | VPC, subnets, routes and security groups |
| Container and edge | AKS, load balancer and Front Door | GKE, load balancing and Cloud CDN | EKS, load balancing and CloudFront |
| Service identities | Managed identities | Service accounts | IAM roles |

Check allowed ingress through the edge to the service, denied direct public access to private data, restricted egress and discovery within the cluster. Test scaling limits, load balancing and CDN routing. Compare identical load and region assumptions with dated unit rates, compute, storage, backup, traffic and support costs. Separate recurring costs from one-time transfer, parallel operation, engineering and rollback reserves. Mark unknown prices and feature gaps. For the Azure to Google Cloud example, map identities, replicate data, reconcile checksums, test the destination, lower DNS TTL in advance and switch traffic gradually. Preserve the prior service and a write reconciliation plan until health and data checks permit retirement. Reverse routing and reconcile intervening writes on failure.

Keep Supabase project configuration in its own scoped root. Pin and test provider capabilities. Use native migrations for schema and access policy, and independent recovery for database rows and stored objects. Test CMS and search with interchangeable endpoint and secret references. Restore authoritative content before rebuilding indexes. For each cloud exercise a synthetic mailing contract for subscription, delivery, withdrawal and subsequent suppression. Assess SES lists, Azure email capabilities and Google options separately. Sending alone is insufficient. Document an approved fallback or an unresolved gap. Keep subscriber identities outside Terraform.

### Deployment and recovery protocol (REQ-003, REQ-006, REQ-007)

Choose Kubernetes only when scale, availability needs and operational cost justify it. Record the same objectives for simpler runtimes. Consider read replicas for read pressure and acceptable lag, partitioning for access and retention patterns, and sharding only with measured limits and a cross-shard recovery strategy.

Use a disposable local cluster, pinned Docker image digests and Helm charts with synthetic dependencies. Drive continuous traffic across at least two ready replicas through a rolling release and hotfix. Record request totals, errors, latency, readiness, instance distribution, scaling and an owned alert. Require nonzero traffic in every interval, no interruptions for the zero-downtime case and restoration of the prior version on an unhealthy rollout. Retain the previous image and chart. Exercise both versions during resumable data expansion and concurrent writes. Block removal until old clients and rollback dependencies retire and reconciliation succeeds.

A second operator follows the runbook alone from a clean revision and prepared access. Recover state, network, identity, services, database and files in dependency order. Rebuild indexes, verify content, exercise failover and failback, repeat for convergence. Measure elapsed recovery through restored service health and data loss from the last confirmed write against fixture objectives set before the run. For a synthetic lab target use a ten-minute RTO and one-minute RPO, measured from the introduced failure to verified service and from failure back to the last recovered write. Check the exact limits and one second beyond them using deterministic time fixtures. These figures do not set corporate service levels. Require file and row parity against the recovery point. A missing file fails even with a healthy endpoint. Record owner, backup retention, isolation, time and cost limits, stop conditions and cleanup. In a separately approved lab interrupt one replica, inspect alerts and stop on scope escape or exceeded limits. Rehearse a missing backup and dependency outage with a contingency and unresolved readiness. No real customer traffic or production fault injection.

## Migration, rollout and rollback

Introduce the new provider through governed review and an exact semantic release. Preserve a legacy v2 fixture and verify it using the prior provider. Migrate the project schema, selected provider and lock together, updating the shared base, provider version checks, composition, wrappers and affected consumers only by reviewed adoption. Keep unrelated settings and stronger suites. Verify the v3 base with a matching lock and reject mixed versions with an actionable diagnostic. Restore the prior manifest, provider, lock, wrapper and validation configuration together for rollback. The previous provider cannot interpret v3. Neither rollback nor publication changes actual operational use.

For a private migration, preserve the previous configuration and document how to restore compatible pins, local wrappers and mandatory checks together. A rollback that reintroduces an incompatible workflow leaves readiness blocked. Reopen the earliest affected SDD gate before changing an approved execution method. Keep earlier evidence attributed to its original inputs. No infrastructure import, remote workflow installation, credential transfer or live migration is authorized here.

## Alternatives considered

ADR-0029 compares Terraform, OpenTofu, Pulumi and provider tools. ADR-0030 rejects a guessed stage and an additional policy resolution dimension. ADR-0024 already governs private execution. Running a conditional Actions job would violate the zero-job requirement. Prefer the existing Harness validators and normalized evidence over mandating a hosted policy engine, GitOps controller or cost service. Consumers may add those tools if they preserve the same checks and approval boundaries.

## Validation plan

The eight local checks above are planned work. Retain the required public Harness CI job, including baseline selection and archive checks at delivery. Local results never certify remote execution. Use current input digests around each run, fresh copied fixtures outside source and sanitized evidence in the declared check directories. Record tool versions, reviewed inputs, targets, limits and all attempts. The Harness demonstrates decisions and a working lab. Only a consumer's independently observed run can establish readiness for its cloud. Missing prerequisites leave the corresponding check unverified.

| Check | Evidence and failure cases |
| --- | --- |
| 001 | Existing full package entry point. Retain dependency, localization, migration, security, SDD, release and execution tests. Inject missing mapping, unjustified exclusion, stale assessment and invalid approval in fixture copies. Preserve shared coverage. |
| 002 | Extend the provider and migration fixtures across all profiles, visibility and criticality values, overlapping and empty technologies, contradictory use and stage evidence, prior pins and exact rollback. Exercise an unowned API, a CMS with a list, first use, changed commitments, publication alone, reactivation and verified retirement. |
| 003 | New offline reference runner with four valid examples and one-defect copies. Reject unsafe paths, drift, floating pins, conflicting module content, malformed HCL, missing checksums, unsafe public paths, omitted mocks, implicit apply, partial runs and leaked synthetic secrets. Simulate lock contention, lost state and stale authorizations. |
| 004 | New lab runner plus independent operator following only the maintained guide. Save traffic and recovery measurements, compare the reference objectives, verify reset and repeatability, and retain induced failures. Never substitute a mock for observed lab traffic. |
| 005 | Compose private fixtures on free and paid plans without consulting plan data. Exercise push, PR open and update against the resulting workflow inventory. Expect zero Harness jobs, including reports and self-hosted jobs. Inject a mixed workflow and an inherited requirement. Verify blocked readiness, preserved custom checks and approved local recovery. Reject unavailable machines, hosted substitutes, leaked synthetic markers and independently stale head or target. Test public deduplication, unchanged internal composition, product-release replay and stage parity. Synthetic events establish local behavior only. |
| 006 | Run one fresh native supervised attempt per case, 20 minutes each, 120 minutes total, no automatic retries. Use synthetic fixtures with the versioned Skills and no grading key. Exercise Bootstrap on a cross-team MVP, Maintenance on a private v2 library with a conflicting workflow, SDD on first production use, Architecture Review on unsafe exposure, Audit on private free and paid fixtures with missing local evidence and Release on publication versus deployment. Require independent file inspection, replay, observed authority boundaries and preserved failed or interrupted attempts. State shared permissions and unknown telemetry. |
| 007 | Inspect module equivalence, cost assumptions, secret handling, monitoring, last safe rollback and a second operator's recorded evidence. Reconcile sample outputs with delayed drift, unsafe removal, an unresolved private workflow and an exceeded recovery objective. Distinguish simulated service support from a verified native integration. |
| 008 | Update developer, SDD, project validation and release guidance, architecture, template migration and user paths. Verify example commands and outcomes, exact pins and links in English, Portuguese and Spanish. Check publication scope and translation meaning. Internal ADRs and implementation contracts remain in English. |

## Planning review

R1 was superseded before approval when the scope changed. R2 follows the approved Proposal and Requirements R4. The developer replied “Sim” to the joint Gate 2 request, approving Design R2, ADR-0029 and ADR-0030 and opening Tasks planning. Implementation requires separate authorization.

The decision set above records the exact drafts reviewed. Only the status and decision evidence changed on acceptance. The accepted file digests are recorded below.

- ADR-0029 — `269ef6214be0339f417c7dfe6201e2e904a28eb72d7d8642ac6a5f87cf3c593f`
- ADR-0030 — `bd37896e95acac1e32ef6195fd6e63faff17a517f4df08d106c9c9c3e914cc7c`
