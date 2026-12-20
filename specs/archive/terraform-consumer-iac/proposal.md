---
sdd_version: 3
change: terraform-consumer-iac
status: accepted
owner: Versat
summary: Adopt Terraform across consumer profiles and scale operational requirements to the product stage.
risk: high
impact:
  state: assessed
  summary: Apply Terraform by resource ownership and lifecycle. Preserve consumer authority and local-only validation for every private GitHub repository under ADR-0024.
  items:
    - source:
        change: resolve-internal-domain
        requirement: REQ-001
        scenarios: [1, 2, 3]
        requirements_digest: feac668bc7054afd545e086fb77ac5cc847cfa079337302e9e8f976c16d380f7
      current_contract:
        path: docs/decisions/0026-remove-business-domains.md
        locator: "## Decision"
        digest: 97520472e7f8d1580a6a948dd55b7f3821e42676469fe4d9c9a035ce56f35ebf
      effect: extend
      targets: [REQ-008, REQ-009, REQ-011]
      reason: Capture operational stage in the reviewed manifest while preserving profile composition, criticality, visibility and independent Standards selection.
    - source:
        change: resolve-internal-domain
        requirement: REQ-003
        scenarios: [2, 3]
        requirements_digest: feac668bc7054afd545e086fb77ac5cc847cfa079337302e9e8f976c16d380f7
      current_contract:
        path: project-templates/README.md
        locator: "## Consumer migration"
        digest: ca41be31acdf149c934d7a13c99ade38c4e877c09c2b38c473822d74e0876f10
      effect: extend
      targets: [REQ-008, REQ-010, REQ-011]
      reason: Rehearse reviewed stage adoption and rollback without changing existing consumer pins or importing cloud resources.
    - current_contract:
        path: standards/profiles/infrastructure.md
        locator: "# Infrastructure Profile"
        digest: f4e5fcb8c01ee9036e53ac8b83af1acc9220b50b5b58e52e91c076bf643706f6
      effect: extend
      targets: [REQ-001, REQ-003, REQ-004, REQ-006, REQ-007, REQ-011]
      reason: Apply the baseline across profiles and distinguish early MVP controls from production recovery obligations.
    - current_contract:
        path: standards/profiles/software.md
        locator: "# Software Profile"
        digest: d5aa8fba9f96902fbb01e01865bff8ee9a92f0ca7e61a5fd6b3ac55d83dc804b
      effect: extend
      targets: [REQ-001, REQ-005, REQ-011]
      reason: A project managing a CMS and mailing list needs IaC even without a database. Preserve production obligations when the service goes live.
    - source:
        change: resolve-internal-domain
        requirement: REQ-002
        scenarios: [2, 3, 4, 5]
        requirements_digest: feac668bc7054afd545e086fb77ac5cc847cfa079337302e9e8f976c16d380f7
      current_contract:
        path: validators/standards/README.md
        locator: "# Standards validation"
        digest: 856ab872e0bbf7e5272e9ddbbba157a6d5a3b3b440067b454ef3dc16c6ab8cbd
      effect: extend
      targets: [REQ-001, REQ-011]
      reason: Include the applicable policy exactly once and preserve rejection of invalid contexts and locks.
    - source:
        change: local-pre-pr-validation
        requirement: REQ-001
        scenarios: [1, 3]
        requirements_digest: f119a1d57a92f9580bb86c7dc0d10a0f06abc2a244e3929e43d368792457d28f
      current_contract:
        path: standards/core/testing.md
        locator: "# Testing Standard"
        digest: b9ecbeb9625d90fdb280b799b2c5987d091268a7a78268692c20903d50ad70e5
      effect: preserve
      targets: [REQ-008, REQ-009, REQ-010]
      reason: Preserve local-only execution in private consumers on every plan. Verify zero scheduled jobs and review conflicting workflows through maintenance.
    - source:
        change: local-pre-pr-validation
        requirement: REQ-001
        scenarios: [2]
        requirements_digest: f119a1d57a92f9580bb86c7dc0d10a0f06abc2a244e3929e43d368792457d28f
      current_contract:
        path: standards/core/testing.md
        locator: "# Testing Standard"
        digest: b9ecbeb9625d90fdb280b799b2c5987d091268a7a78268692c20903d50ad70e5
      effect: preserve
      targets: [REQ-009]
      reason: Preserve public validation without duplicate runs for the same reviewed inputs.
    - source:
        change: local-pre-pr-validation
        requirement: REQ-004
        scenarios: [1, 2, 3]
        requirements_digest: f119a1d57a92f9580bb86c7dc0d10a0f06abc2a244e3929e43d368792457d28f
      current_contract:
        path: docs/decisions/0024-private-local-pre-pr-validation.md
        locator: "## Decision"
        digest: 26c037052e09633b96d8b2289036fa9e165793fcbf8e794249ed08c30f39c722
      effect: preserve
      targets: [REQ-008, REQ-009]
      reason: Keep local candidate replay, current head and target binding and independent evidence under ADR-0024.
    - source:
        change: consolidate-sdd-workflow
        requirement: REQ-002
        scenarios: [1, 2]
        requirements_digest: 04a4f00939eeabdabe21e739a419f80f29ca80aa7801c6b6c03d43ace415694a
      current_contract:
        path: sdd/process.md
        locator: "## Human gates"
        digest: 31b26b2e4ba66299cd20d1f20a42d4928ac771a635556a18b20a649fbc7c5bf1
      effect: preserve
      targets: [REQ-008]
      reason: Separate approval of each plan revision from authority to implement, publish or alter infrastructure.
    - source:
        change: sdd-acceptance-regression
        requirement: REQ-001
        scenarios: [1, 2, 3]
        requirements_digest: 9da4509621ec9914ecd5f78b6334b6512bf85822fdde33e829ccddc7e3dd9cbe
      current_contract:
        path: sdd/process.md
        locator: "## Acceptance, regression and evidence"
        digest: 31b26b2e4ba66299cd20d1f20a42d4928ac771a635556a18b20a649fbc7c5bf1
      effect: extend
      targets: [REQ-008, REQ-009]
      reason: Cover applicable infrastructure scenarios and retain existing regression checks through the current dossier.
    - current_contract:
        path: standards/core/security.md
        locator: "# Security Standard"
        digest: e854aa3434dcd732e8ffeeae54f97a72a698abe5a97f4cffc053579a42878e0c
      effect: preserve
      targets: [REQ-003, REQ-004, REQ-005, REQ-009]
      reason: Protect operational data and restrict the authority of untrusted inputs, tools and agents.
    - source:
        change: dependency-management-standards
        requirement: REQ-002
        scenarios: [1, 2]
        requirements_digest: ebf96936da199c60791445de61cf3bab2bd6f9db61b97e430bf909435d867ef1
      current_contract:
        path: standards/core/dependencies.md
        locator: "## Resolution"
        digest: 2f300aae6f8b1457dc5fb4946b94e4c6ddad221b8cdfb80cf17da182ac3d69f8
      effect: preserve
      targets: [REQ-001, REQ-009]
      reason: Keep package checks when adding separate Terraform tool, module and provider provenance checks.
    - source:
        change: database-migration-standards
        requirement: REQ-004
        scenarios: [1, 2, 3]
        requirements_digest: 21442d2e73b4b36be214bd983eeb9bb3a28c8c03ee367605e783065a962dd088
      current_contract:
        path: standards/core/database-migrations.md
        locator: "# Database migrations"
        digest: 9d8812f52676763721ab8cb4c2b009710d439faaa20825df5f85afb1405fc938
      effect: preserve
      targets: [REQ-005, REQ-006, REQ-007]
      reason: Maintain native service histories and compatibility during rollout, rollback and recovery.
    - current_contract:
        path: standards/core/observability.md
        locator: "# Observability Standard"
        digest: a1dbb2936bda6eec0a7d42d4af2e910cb0f1b8e3a08f6f3fb7d8af71f6e83096
      effect: extend
      targets: [REQ-006, REQ-007, REQ-011]
      reason: Make service health and recovery objectives measurable in consumer exercises.
    - source:
        change: automated-test-execution
        requirement: REQ-006
        scenarios: [1, 4]
        requirements_digest: 63fc678f2c350f828a5ce5e2e3e077f60e3d51d1cbd4d57c04fe5ad4665755a5
      current_contract:
        path: standards/core/testing.md
        locator: "# Testing Standard"
        digest: b9ecbeb9625d90fdb280b799b2c5987d091268a7a78268692c20903d50ad70e5
      effect: extend
      targets: [REQ-008, REQ-009, REQ-010, REQ-011]
      reason: Exercise changed Skill decisions against synthetic projects and retain independent evidence of behavior.
    - source:
        change: documentation-standards
        requirement: REQ-003
        scenarios: [1, 2]
        requirements_digest: 954f55763c73101dd53362385eb82caa825988639ac7eda624b213a8cdf31437
      current_contract:
        path: standards/core/language.md
        locator: "## Translation requirements"
        digest: 9ac7d50050021daa1c9afb6f3c4fb193a6d597b1fbdaf5f95216cbc70ad630af
      effect: preserve
      targets: [REQ-010]
      reason: Align public instructions in all supported languages and keep internal technical references in English.
review:
  revision: 4
  state: approved
  blockers: []
  upstream: {}
  approval:
    source: "Developer reply in the Issue #25 Codex conversation after presentation of Proposal and Requirements R4"
    quote: "Aprovo a Proposal e os Requirements R4 da Issue #25. Avance para o Design técnico R2, mantendo somente as ADRs 0029 e 0030."
    revision: 4
    digest: 8cdde8f7d84f62cec195543e9149000ef6c474d4bf4ae432ee702c33b7fc511f
---

# Proposal

## Context and problem

Versat provisioned legacy Azure services by hand. A developer restoring one elsewhere may have the application code but lack the network rules, identities, data recovery steps or deployment sequence known to the original operator. The issue asks for a repeatable, reviewable recovery path. The maintainer selected Terraform for this proposal after comparing alternatives.

## Expected outcome

For a service with recovery obligations, a developer unfamiliar with the service can start from a reviewed revision, provision an isolated target without portal configuration, restore representative data and prove the service works. Reviewers can see what would change, what was tested and what remains unverified. A second run without external changes proposes no unintended updates. An early MVP can demonstrate its actual Terraform footprint in development alone, including a CMS and a mailing list without a database.

## Scope

Adopt Terraform with HCL for infrastructure owned by Versat consumer projects across profiles. Deliver the governing Standards, applicable Skill behavior, SDD guidance, composable consumer assets, deterministic checks and a runnable reference consumer. Separate a lean MVP example from a production recovery example for Azure, AWS and Google Cloud. Consumers own credentials, actual deployment, data and operational proof.

| Area | Expected impact |
| --- | --- |
| Standards and templates | Resolve applicability through `standards/index.yaml`. Align the infrastructure and software profiles with the shared ownership rule. Apply the core security, testing, dependency, migration, observability and documentation obligations. Extend the composed base only where applicable. |
| `project-bootstrap` and `project-maintenance` | Obtain owner confirmation of operational stage at creation or explicit adoption. Review ownership and validation routing. Preserve custom checks and pins. Defer Terraform onboarding and legacy infrastructure migration tooling to the separate work item. |
| `versat-sdd` | Route infrastructure changes through the existing stages. Carry infrastructure impact, phase-specific obligations and evidence through planning, implementation, validation and closure. |
| `architecture-review` and `project-audit` | Review tradeoffs, trust boundaries and recovery. Distinguish a failed control from a missing observation and a verified result. Audit remains read-only. |
| `project-release` | Check intended use and target against the reviewed stage before claiming release readiness. Publishing a version alone neither changes stage nor authorizes a deployment. |
| Validation and documentation | Extend the consumer validation entry point. Update the architecture overview, SDD guide, template instructions, project validation guide and localized adoption guidance. Give developers a reproducible example, operators a recovery exercise and reviewers a way to check evidence. |

## Out of scope

- REQ-002 from R1, including new-project Terraform setup, maintenance migration diffs, Azure inventory reconciliation, import and adoption checks. The separate internal issue tracks the full scope.
- Migrating or provisioning an actual product, modifying tenant permissions, running production experiments or purchasing a cloud service.
- Selecting a CMS, search engine or migration date. Google Cloud is a candidate destination. AWS remains a supported target.
- Mandating Kubernetes for every product, a hosted Terraform service, a second IaC engine or a particular GitOps, scanning or monitoring vendor. Evaluate complementary tools against observable requirements.
- Publishing a release, updating pinned consumers automatically or replacing their native data migration and deployment mechanisms.

## Work tracking

[Issue #25](https://github.com/versat-labs/versat-ai-harness/issues/25) is the work item. The deferred REQ-002 is recorded in the private Governance backlog, with a reference back to this issue. Its delivery is independent of this change. No Shortcut Story is associated with this plan. The stable change ID is `terraform-consumer-iac`. The local branch is `codex/25-terraform-iac`. Corporate adoption requires a governed PR, code-owner review and required checks.

## Impact and risks

- **Accidental replacement or exposure.** Reject unapproved destructive changes and protect plans, state and backups.
- **False portability.** A common service contract still requires provider-specific networking, identity, costs and operational tests. Record integration gaps and retain the old environment until recovery and cutover checks succeed.
- **False confidence.** Passing a mock test cannot establish availability, data integrity or cloud readiness. Keep those observations separate and attributable. Missing evidence must remain visible.
- **Policy drift.** Keep normative content in Standards, workflow in SDD, capability routing in Skills and deterministic decisions in validators. Preserve existing technical and human review boundaries. Keep ADR-0024 unchanged. Review Terraform and lifecycle tradeoffs without adding billing checks or new execution routes. Preserve exact pins.

## Current contract baseline

At `ceb4934` (Harness source version `0.7.0`), the infrastructure profile requires reviewed IaC, state, access, rollback, backups, recovery and drift documentation. The software profile requires production infrastructure and recovery documentation. The infrastructure template extends base with `infra`, tests and runbooks. The index has no Terraform entry. The manifest accepts technology names and `scripts/testing/provider.py` verifies the resolved selection and lock. No Terraform-specific validation or recovery example covers this issue.

The Testing Standard and ADR-0024 require local-only validation in private GitHub projects regardless of plan. Under ADR-0026, `schemas/project.schema.yaml` v2 rejects unknown project fields and has no product stage. Plan a versioned manifest change, shared base template, compatible provider validation, documented migration and rollback. Verify existing pins remain usable. Stage governs obligations within the selected Standards independently of validation routing.

The maintained suites under `tests/execution/` cover provider selection, CI, private candidate replay, migration rehearsals and supervised evaluations. `tests/validators/test_sdd_v3.py` checks impact, coverage and evidence. Retain those checks and exercise the new consumer behavior independently. No active or archived dossier already defines this Terraform change.

## Decisions for this review

1. Terraform follows infrastructure responsibility regardless of profile or database use. Managing a CMS or mailing list qualifies. Merely consuming an API owned elsewhere does not transfer that responsibility.
2. The product owner confirms `project.lifecycle_stage` in `.versat/project.yaml`. A development-only MVP can defer operational controls under REQ-011. A live MVP and a service being phased out retain production protections. Reassess before a change in use, target or commitments and whenever evidence conflicts.
3. Apply the [Testing Standard](../../../standards/core/testing.md) and [ADR-0024](../../../docs/decisions/0024-private-local-pre-pr-validation.md) unchanged. Every private GitHub consumer runs Harness validation locally, including paid plans. No opt-in, Actions fallback or external dispatcher is permitted. Public consumers may retain hosted checks. Internal consumers keep their existing execution contract.
4. Consumer teams retain all real provisioning and credentials. Reference checks use safe examples. Product owners define applicable availability, recovery and cost targets in the approved specification.

## Proposal acceptance criterion

A reviewer can distinguish deferred infrastructure adoption from manifest migration, verify the stage decision and its reassessment triggers, identify what an MVP must demonstrate before first production use and verify that private validation remains exclusively local on every plan. Every active obligation identifies who proves it and which evidence depends on a live target.

## Planning review

R2 deferred REQ-002. R3 defined the operational stage and was approved by the developer. The following record is historical.

- Source: Developer reply in the Issue #25 Codex conversation after presentation of Proposal and Requirements R3
- Approval: “Aprovo a Proposal e os Requirements R3 da Issue #25. Avance para o Design técnico e a elaboração das ADRs necessárias, incluindo a revisão da ADR-0024.”
- Approved R3 digest: `e8c0bedb418a8bdd2b1ef009d0af48f81d39624511d86cf10a5ea918e7e3a2e8`
- Design R1: `superseded`, never approved. Its digest was `a3fa7dd9100e3cc75fa75f8b8622e6ac417149a3a78f7ae69b60a0ec944da54e`. The draft depended on withdrawn ADR-0031 and cannot authorize Tasks or implementation.

The developer subsequently requested keeping ADR-0024 unchanged and withdrawing the private paid-plan exception. R4 restored the two retained private-validation scenarios. The developer approved Proposal and Requirements R4 together and authorized Design R2 with only ADR-0029 and ADR-0030. This approval does not authorize implementation.
