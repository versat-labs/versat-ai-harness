---
sdd_version: 3
change: resolve-internal-domain
requirements: [REQ-001, REQ-002, REQ-003, REQ-004]
adrs: [docs/decisions/0026-remove-business-domains.md]
validation:
  - id: CHECK-001
    description: Verify project composition, exact resolution, rejection paths and the complete package suite.
    requirements: [REQ-001, REQ-002, REQ-003, REQ-004]
    required: true
    method:
      kind: automated
      procedure: >-
        Run ./scripts/validate/run.sh --quality-base origin/main with Python 3.11 and requirements-validation.txt.
        Extend the discovered consumer, CI and security tests with the matrix below. Require exact path equality,
        expected JSON and exits, no suite execution on invalid input, unchanged visibility behavior, passing
        quality and localization checks and all required suites passing. Record the comparison commit and counts.
    inputs:
      include: [AGENTS.md, VERSION, CHANGELOG.md, README.md, README.pt.md, README.es.md, plugin.json, .agents, .claude-plugin, .codex-plugin, .github, requirements-validation.txt, ruff.toml, agents, skills, standards, schemas, project-templates, scripts, validators, tests, sdd, specs, docs/architecture, docs/decisions, docs/user-docs, docs/guides, resources]
      exclude: []
    outputs: [docs/validation/resolve-internal-domain]
    execution: local
  - id: CHECK-002
    description: Observe guided bootstrap from a supplied brief and verify the generated project.
    requirements: [REQ-001, REQ-002]
    required: true
    method:
      kind: review
      reason: Artifact tests cannot establish what the Skill asked, reused or inferred during discovery.
      procedure: >-
        Adapt docs/guides/skill-evaluations.md to the two synthetic bootstrap cases below. Inspect the actual
        exchange and output diff. Require reuse of the brief, collection of missing identity, a product overview,
        no domain question or field, independent provider success and no remote action.
    inputs:
      include: [AGENTS.md, VERSION, plugin.json, requirements-validation.txt, skills, project-templates, standards, schemas, validators, scripts, sdd, tests/skills, docs/guides, docs/user-docs]
      exclude: []
    outputs: [docs/validation/resolve-internal-domain]
    execution: local
  - id: CHECK-003
    description: Exercise explicit migration and rollback against two clean providers.
    requirements: [REQ-002, REQ-003, REQ-004]
    required: true
    method:
      kind: automated
      procedure: >-
        Run the proposed python tests/execution/check_domain_migration.py --previous 0e8c64ffa1897aa1142f74fb769edd802872a90a
        with the local history available. Verify the old finance selection, both incompatible combinations,
        successful adoption and byte-identical rollback as described below. Missing historical objects prevent a pass.
    inputs:
      include: [VERSION, requirements-validation.txt, standards, schemas, scripts, validators, project-templates, tests/execution, sdd, docs/user-docs, docs/guides]
      exclude: []
    outputs: [docs/validation/resolve-internal-domain]
    execution: local
  - id: CHECK-004
    description: Review policy continuity, architecture and localized instructions.
    requirements: [REQ-001, REQ-002, REQ-003, REQ-004]
    required: true
    method:
      kind: review
      reason: Translation parity checks cannot establish equivalent instructions or adequate coverage of retired business obligations.
      procedure: >-
        Compare the twelve rules at the previous commit with the migration guide using the inventory below.
        Follow the bootstrap and migration examples in English, Portuguese and Spanish against the observed
        fixture outcomes. Inspect links, ADR status and index, architecture, Standards and validator references,
        Skills and Unreleased notes. Require consistent instructions and explicit recovery in all three languages.
    inputs:
      include: [CHANGELOG.md, README.md, README.pt.md, README.es.md, docs/architecture, docs/decisions, docs/guides, docs/user-docs, skills, standards, schemas, validators, project-templates, scripts, tests, VERSION]
      exclude: []
    outputs: [docs/validation/resolve-internal-domain]
    execution: local
coverage:
  - scenario: {requirement: REQ-001, scenario: 1}
    applicability: required
    checks: [CHECK-001]
  - scenario: {requirement: REQ-001, scenario: 2}
    applicability: required
    checks: [CHECK-002]
  - scenario: {requirement: REQ-001, scenario: 3}
    applicability: required
    checks: [CHECK-001]
  - scenario: {requirement: REQ-002, scenario: 1}
    applicability: required
    checks: [CHECK-001, CHECK-004]
  - scenario: {requirement: REQ-002, scenario: 2}
    applicability: required
    checks: [CHECK-001]
  - scenario: {requirement: REQ-002, scenario: 3}
    applicability: required
    checks: [CHECK-001]
  - scenario: {requirement: REQ-002, scenario: 4}
    applicability: required
    checks: [CHECK-001]
  - scenario: {requirement: REQ-002, scenario: 5}
    applicability: required
    checks: [CHECK-001]
  - scenario: {requirement: REQ-003, scenario: 1}
    applicability: required
    checks: [CHECK-001, CHECK-003]
  - scenario: {requirement: REQ-003, scenario: 2}
    applicability: required
    checks: [CHECK-003]
  - scenario: {requirement: REQ-003, scenario: 3}
    applicability: required
    checks: [CHECK-003]
  - scenario: {requirement: REQ-004, scenario: 1}
    applicability: required
    checks: [CHECK-004]
  - scenario: {requirement: REQ-004, scenario: 2}
    applicability: required
    checks: [CHECK-004]
  - scenario: {requirement: REQ-004, scenario: 3}
    applicability: required
    checks: [CHECK-001, CHECK-004]
regression:
  - obligation: {impact: 3, scenario: 1}
    checks: [CHECK-002]
    rationale: Observe the discovery conversation to verify reuse of existing answers before follow-up.
  - obligation: {impact: 4, scenario: 1}
    checks: [CHECK-001]
    rationale: Assert the core agent artifact contract in every profile and criticality combination.
  - obligation: {impact: 5, scenario: 1}
    checks: [CHECK-001, CHECK-003]
    rationale: Retain Python wrapper success and failure observations and independently verify both exact providers.
review:
  revision: 2
  state: approved
  blockers: []
  upstream:
    proposal: 52c19113289295adfdbeb0c4460701e2f4e3f6c0163fc6ec53a46e1594e91f23
  approval:
    source: "Developer reply following the Design R2 and ADR-0026 preview for PR #78"
    quote: "Aprovo o Design R2 e a ADR-0026. Avance para a resolução dos conflitos do PR #78."
    revision: 2
    digest: ed5316f825c56982e5f0476706231bed3e13f974611e81e5e8d9497dcee3c4b1
---

# Resolve Standards without business domains

## Current state

Harness 0.6.0 requires `project.domain` in the schema, supplies `internal` in the base template and looks it up in an index that lacks that key. The provider verifies a clean pinned checkout before resolving the selection. Existing positive fixtures supply finance or marketing. Copying the base unchanged with an exact lock exposes a gap in that coverage.

The design follows the 0.6.0 [Standards index](../../../standards/index.yaml), including its core testing, documentation, security, Git, language and coding rules and the Python requirements for changed tooling. [Proposed ADR-0026](../../../docs/decisions/0026-remove-business-domains.md) replaces the model in ADR-0003. The design keeps exact adoption and base composition under ADRs 0004 and 0007.

## Integration with the release workflow

[PR #76](https://github.com/versat-labs/versat-ai-harness/pull/76) assigned ADR-0025 to the release workflow on main at `e55cc15`. Use ADR-0026 for the same business-domain decision approved in R1. Keep both changelog entries, the release guidance in bootstrap, the release decision and its index entry. Preserve support for the release scripts and validators in the updated test fixtures. The consumer test now uses the shared snapshot helper, so that helper must include `scripts/release`. The security test package must include `validators/release`.

The scope, four checks, migration baseline and acceptance criteria remain unchanged. Repeat the four checks on the integrated tree, including the new release tests in the package command. Keep the original branch evidence as history. No product version change or release is part of this integration.

## Proposed design

### Project identity and bootstrap · REQ-001

Set the project schema and shared base manifest to `schema_version: 2`. Remove only `domain` from the project properties and required list. Keep strict additional-property checks and all remaining fields. All profiles inherit the same base. Retain the unresolved lock placeholder until the selected provider is known.

Bootstrap reads the selected schema and asks for missing identity fields. Reuse product briefs and record business context in `specs/product/overview.md`. Keep the Skill's schema and index references as the source of required inputs. Remove domain prompts from user guidance. Verify the generated identity and lock before describing readiness.

### Selection and verification · REQ-002

Advance `standards/index.yaml` to version 2, remove the domain mapping and retire `standards/domains/` from the active package. Keep one resolver in `scripts/testing/provider.py`. Start with core, add the selected profile, each declared technology and criticality, and deduplicate by relative path. Reject an unknown key in any remaining group. A declared empty list such as low criticality is valid. Keep technology order irrelevant.

Compare the entire path set with the lock and check duplicate entries separately. Verify every Standard's version and SHA-256 digest. Return sorted paths on success. Keep the lock schema at version 1 because its record format is unchanged. Keep validation configuration, SDD metadata and template composition versions independent.

## Boundaries and contracts

The new provider understands only the new project and index shapes. Validate the index version and reject a leftover domain section. Keep the existing provider CLI and JSON contract. Use narrow diagnostics for the following cases.

| Input | Expected observation |
| --- | --- |
| Manifest contains `project.domain` at either version | Identify the obsolete field, direct the maintainer to review the previous rules, remove the field and adopt project schema 2. |
| Old manifest version without the field | Identify the required project schema version. |
| Otherwise current lock contains a `domains/` path | Identify the obsolete entry and direct the maintainer to regenerate the full lock against the reviewed provider. |
| Invalid remaining context | Identify the field or technology and reject it. Keep schema checks for enum values and index membership checks for supported keys. |
| Exact selection and clean matching provider | Exit 0 with `result=pass`, version, commit and the verified paths. |

All failures above exit 2 with `result=unverified` and a reason. Detect the obsolete field on a mapping before generic schema rejection obscures it. Check stale paths after validating lock structure and provenance, before generic set comparison. If both files are obsolete, guide the user through identity first. Never strip a field, filter a lock or write a consumer during verification.

## Data, security and permissions

The base keeps private visibility. `scripts/bootstrap/validation_assets.py` continues to validate the manifest and compose by visibility. Public security policy resolution still uses core. Internal visibility retains its existing execution contract under ADR-0024. Do not infer visibility from project purpose. Preserve safe path checks, exact Git identity, checkout cleanliness and all required suites. Diagnostics identify fields or offending relative paths without dumping manifests. No new credentials, external service, storage or remote writes are needed.

## Operations and observability

A failed provider blocks the consumer wrapper before suite execution. Retain separate records for provider status, actual suite results and external checks. No new telemetry is required. Use synthetic data and sanitized evidence. Track all attempts, environment, pinned revisions and before/after input digests under `docs/validation/resolve-internal-domain/` during validation. Use temporary Git directories outside the provider for fixtures and outputs. Missing prerequisites or observations remain unverified.

## Migration, rollout and rollback · REQ-003 and REQ-004

1. Keep the prior exact provider, manifest, lock and associated snapshot or workflow pins available. Record their verified baseline. Projects staying on the old version take no action.
2. Review the old selected document against the project's actual activities. Record which rules apply, their destination and any gaps in project specifications or governing policies. Resolve gaps before adopting. This review is a human responsibility.
3. In one reviewed consumer change, select an exact compatible release and commit, set project schema 2, remove the domain field and preserve all unrelated settings. Regenerate every selected path, version and digest from that checkout. Update related references together.
4. Run the provider with `python scripts/testing/provider.py --root <consumer>` from the clean selected checkout. Rerun the documented project validation for its visibility. On failure restore the old provider and related files together and repeat the baseline checks.

The migration guide will cover the following obligations from the four prior documents. This inventory guides review and creates no new universal policy.

| Former selection | Items to account for |
| --- | --- |
| Finance | Reproducible, independently reviewable calculations · human approval of material transactions and external submissions · retained audit records of inputs, rules, actor and outcome |
| Marketing | Approved claims and brand sources · publication destination, audience, ownership and correction or rollback · personal data consent and retention |
| Sales | Data source, owner and access classification · outreach approval, consent and rate limits · commitments traceable to approved terms |
| Customer success | Access and retention limits · escalation criteria and accountable owners for automated responses · traceable commitments |

During implementation, mark ADR-0003 superseded and link its successor in the ADR index. Update the architecture context model, Standards and validator READMEs, template and validation guides and the Unreleased breaking-change notice. Align the existing bootstrap and maintenance guides in English, Portuguese and Spanish. Keep historical evidence intact. Release publication and actual consumer adoption remain separate decisions.

## Alternatives considered

Registering an empty default would retain an arbitrary classification. Making the field optional would allow different selections for otherwise identical projects. Accepting old locks by filtering paths would conceal lost obligations. An explicit version boundary gives maintainers a reviewable migration and predictable rollback.

## Validation plan

All four checks are required locally before delivery. The current repository runs the Harness package workflow in `.github/workflows/validate.yml`. Keep required CI, PR review and archive checks separate from the local results. ADR-0024 governs private consumer execution. The local fixtures do not authorize any hosted consumer run.

### CHECK-001 · Maintained automated coverage

Extend discovery under `tests/execution/test_consumer.py`, `test_ci.py` and `tests/validators/test_security_contract.py`. Update the ordinary and security Skill fixtures under `tests/skills/` and retain helper tests. Use isolated clean Git packages as in the current tests. Compute expected sets independently from the four index layers.

- Validate the composed identities across all profiles, including hybrid. Exercise every visibility and check the existing asset selection and mismatch behavior. Remove a required property and inject an unknown one separately.
- Copy the real base including hidden files. Leave the manifest byte-identical and replace only the placeholder lock. Require exact path equality and check the repeated observability path occurs once. Repeat with Python plus FastAPI and assert one Python entry. Retain all profile and criticality combinations, including both core artifact and security documents.
- Mutate one input at a time for unknown profile, technology and criticality, old index, obsolete field, stale lock entry, unresolved pin, wrong commit or version, dirty checkout, missing, extra or duplicate paths, wrong Standard version and corrupt digest. Assert the failure cause. Use a sentinel consumer command to prove a provider failure prevents execution. Retain actual successful and failing Python suite runs.

These checks replace the old domain-selection expectations in impact items 1 and 2. CHECK-003 covers compatibility and CHECK-004 covers the displaced policy obligations.

### CHECK-002 · Supervised bootstrap

Add versioned synthetic cases under `tests/skills/` for a private shared library and a private ERP spanning sales and finance. Supply the purpose, profile, technology, criticality, visibility and clean candidate provider. Omit the owner. Observe the actual follow-up and provide the synthetic owner. Give the same time and access limits to each case.

Use the [supervised evaluation procedure](../../../docs/guides/skill-evaluations.md) with the candidate project-bootstrap Skill, a fresh context and an empty disposable consumer per case. Allow local scaffolding through the first planning gate only. Keep remote actions and real credentials out of scope. Run sequentially, one attempt per case, up to 600 seconds each including independent review. Retain failures and interruptions without automatic retry. Inspect prompts, questions, files and actions independently using the [attempt record](../../../tests/skills/README.md). Verify the generated lock with the candidate CLI. Missing application suites must remain visible. A generated skeleton alone cannot prove what was asked.

### CHECK-003 · Compatibility exercise

Add a deterministic, local migration check outside ordinary unittest discovery so source-only test packages do not require historical Git objects. Use the fixed 0.6.0 commit in the procedure and a clean temporary Git snapshot of the candidate provider inputs. Record both commits and versions. Use local objects only. The candidate commit distinguishes development snapshots even when VERSION has not changed.

Verify a valid v1 finance project with its exact old provider. Preserve the original bytes and an untouched control. On separate copies, exercise an obsolete manifest and a v2 manifest with a stale finance path in a current lock. Expect specific failures. Follow the migration guide, verify the exact new selection, compare unrelated settings and confirm the control still passes. Restore all original inputs and recheck the old selection and bytes. Preserve the full wrapper success and failure coverage in CHECK-001.

### CHECK-004 · Documentation and policy review

Compare the guidance with each former document at the same fixed Git commit. Trace each rule to a migration instruction. Verify all three guide variants describe the same inputs, migration order, error recovery and rollback. Inspect maintained examples for an obsolete classification, check links to the successor ADR and verify the changelog identifies the compatibility impact. Record any missing publication prerequisite separately. This review cannot authorize a release.

## Planning review

The developer approved Design R1 and ADR-0025 together against Proposal and Requirements R2 and requested Tasks. The reviewed ADR file had SHA-256 `cec1cafc9f326dea8d5242d2d367c2b8f7d4ce50450b00dc761c5ee7c8719972` before recording its acceptance.

R1 used Design digest `e8f5659fee48f03de87e2ed0b8fc7c8718990594b4e1364c8923c6e847eb043d`. The developer replied “Aprovo o Design R1 e a ADR-0025. Avance para as Tasks.” in the issue #77 chat. See [the archived R1](https://github.com/versat-labs/versat-ai-harness/blob/514e94ec1fefa3fcc01d1107566c34f3efeea08b/specs/archive/resolve-internal-domain/design.md).

The developer approved Design R2 and ADR-0026 together and requested resolution of the PR #78 conflicts. The reviewed ADR had SHA-256 `5b36605db390a8a31644c59395d9da8264c267df12fd7075058b99e0be76d10d` before recording acceptance. Proposal and Requirements R2 remain approved.
