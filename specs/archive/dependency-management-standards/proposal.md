---
sdd_version: 3
change: dependency-management-standards
status: proposed
owner: Versat
summary: Automate package resolution checks, vulnerability assessment and update proposals in the existing developer workflow.
risk: high
impact:
  state: assessed
  summary: Extend package checks while retaining exact Standards selection, existing validation routes, library compatibility, publication review and user guidance.
  items:
    - source:
        change: resolve-internal-domain
        requirement: REQ-002
        scenarios: [2, 3, 5]
        requirements_digest: feac668bc7054afd545e086fb77ac5cc847cfa079337302e9e8f976c16d380f7
      current_contract:
        path: validators/standards/README.md
        locator: "# Standards validation"
        digest: 856ab872e0bbf7e5272e9ddbbba157a6d5a3b3b440067b454ef3dc16c6ab8cbd
      effect: extend
      targets: [REQ-001]
      reason: Resolve the new obligations once through the same index and verify the exact Standards lock before execution.
    - current_contract:
        path: standards/technologies/python.md
        locator: "# Python Standard"
        digest: 1de5c4e31cfe5c0612441068c4171865272fbb010e1e12bfdb0d9abe6163a929
      effect: extend
      targets: [REQ-002]
      reason: Demonstrate reproducible resolution and conflict detection for a real Python dependency graph.
    - current_contract:
        path: standards/profiles/library.md
        locator: "# Library Profile"
        digest: c06c2f76751f293ecf25b5970b5480c6cb716e7abd22d8935e78c7ba5b353195
      effect: preserve
      targets: [REQ-002]
      reason: Separate library consumer constraints from locked build inputs and retain compatibility and migration obligations.
    - current_contract:
        path: standards/core/security.md
        locator: "# Security Standard"
        digest: e854aa3434dcd732e8ffeeae54f97a72a698abe5a97f4cffc053579a42878e0c
      effect: extend
      targets: [REQ-002, REQ-004, REQ-005]
      reason: Make dependency provenance and findings actionable under least privilege and confidential reporting.
    - source:
        change: portfolio-licensing-policy
        requirement: REQ-002
        scenarios: [1, 2]
        requirements_digest: 62a65c23002c671422bffc464765f3ed5aa537a2a26d8950cbd343000ba4dee8
      current_contract:
        path: standards/core/licensing-publication.md
        locator: "## Component evidence"
        digest: 71c58205d5932aecddaa333d792a4cfa2b1dd61fac5e0054dace97e8db1b9762
      effect: preserve
      targets: [REQ-004]
      reason: A clean dependency report leaves rights, notice and distribution decisions with their existing reviewers.
    - source:
        change: automated-test-execution
        requirement: REQ-003
        scenarios: [1, 2, 3, 4]
        requirements_digest: 63fc678f2c350f828a5ce5e2e3e077f60e3d51d1cbd4d57c04fe5ad4665755a5
      current_contract:
        path: standards/core/testing.md
        locator: "## Explicit execution and coverage"
        digest: b9ecbeb9625d90fdb280b799b2c5987d091268a7a78268692c20903d50ad70e5
      effect: extend
      targets: [REQ-001, REQ-002, REQ-004]
      reason: Include explicit dependency checks in full validation without losing required suites or executing instructions during inspection.
    - source:
        change: local-pre-pr-validation
        requirement: REQ-001
        scenarios: [1, 2, 3]
        requirements_digest: f119a1d57a92f9580bb86c7dc0d10a0f06abc2a244e3929e43d368792457d28f
      current_contract:
        path: project-templates/artifacts/validation/README.md
        locator: "## Compose by visibility"
        digest: bafd77f5ab4ea22f5127451590af8eb4d00f22d72e8e8127710ee6a8d54c2cd5
      effect: preserve
      targets: [REQ-001, REQ-005]
      reason: Scheduled monitoring and PR checks must respect existing private, public and internal execution boundaries.
    - source:
        change: documentation-standards
        requirement: REQ-002
        scenarios: [1, 2]
        requirements_digest: 954f55763c73101dd53362385eb82caa825988639ac7eda624b213a8cdf31437
      current_contract:
        path: standards/core/documentation.md
        locator: "## Feature documentation"
        digest: fb1f5f3947eae4435b452b9c737108c03a998f91ebadab2a9fabe844dec29991
      effect: preserve
      targets: [REQ-001, REQ-002, REQ-005]
      reason: Verify first use, expected results and recovery against the supported example in each published language.
review:
  revision: 2
  state: approved
  blockers: []
  upstream: {}
  approval:
    source: "Developer reply in the issue #31 Codex conversation after the Gate 1 R2 presentation"
    quote: "Aprovo a Proposta e os Requisitos R2 da Issue #31. Avance para o Design técnico."
    revision: 2
    digest: 722af72a5e8aed296aa81263a514f10babf0a93e1ffa416d7ed0f364d8c1e242
---

# Proposal

## Context and problem

A developer updates a framework through the project's package manager. The change can introduce a transitive version conflict or a vulnerable package even when the direct version looks safe. Reviewing a second inventory by hand would add work and could miss the same problem.

## Expected outcome

The developer runs the usual validation command. It checks the resolved packages and explains any conflict, new security exposure or missing evidence with a corrective action. Reviewers see these results alongside existing checks. Maintainers can opt into grouped update proposals between changes.

## Scope

- Apply a common policy through the existing Standards index wherever projects manage application, library, build or test dependencies. Use native manifests, locks and tools. Supply executable Python coverage for the Harness validation dependencies and a representative consumer.
- Automate reproducibility, conflict and vulnerability checks through the existing validation path. Compare the proposed graph with the trusted base to distinguish introduced risk from existing findings.
- Provide one working example of recurring update proposals. Recommend monitoring and grouping compatible updates. Teams retain their choice of service and cadence.
- During implementation, update the applicable Standards, validation asset instructions, `docs/guides/project-validation.md` and changelog. Extend existing validation and maintenance guides under `docs/user-docs/guides/` in English, Portuguese and Spanish where usage changes. Show developers how to fix a failed check and maintainers how to adopt or revert the integration. Keep affected architecture documentation current.

## Out of scope

- A second package inventory, mandatory per-PR forms, separate reporting pipeline, new approval stage or universal dependency analyzer.
- New rules for SemVer, dependency injection, messaging, contract testing or architecture review. Existing Standards govern affected public contracts and boundaries. Teams should use native cycle diagnostics where available.
- Mandatory vendor selection, native integrations for every ecosystem, automatic merge or deployment, activation of remote services, releases or automatic upgrades of existing consumers.

## Work tracking

[GitHub issue #31](https://github.com/versat-labs/versat-ai-harness/issues/31) tracks this change. No Shortcut Story is associated. Branch `codex/31-dependency-management-standards` starts at `810dde7` (Harness 0.7.0). Policy delivery requires a PR, CODEOWNERS review and required checks.

## Impact and risks

A blanket block on inherited findings could delay unrelated fixes. An unreliable comparison could hide a new exposure. Use equivalent advisory data for both revisions, retain stronger controls and never infer a clean result from incomplete evidence. Any exception must be narrowly scoped, authorized and time-limited under existing governance. Keep private package details within authorized systems.

The [migration precedent in PR #83](https://github.com/versat-labs/versat-ai-harness/pull/83) illustrates how a shared Standard can apply conditionally. A project without managed dependencies needs no package-specific assets. Migration history and database execution remain outside this change.

## Current contract baseline

- `scripts/testing/provider.py` verifies the Standards lock. Package resolution uses different inputs. The Python Standard already requires reproducible resolution and the library profile permits a reviewed compatibility strategy.
- `requirements-validation.txt` pins three direct tools. The workflow installs them without a complete transitive lock. The default package validation path lacks a dedicated dependency scan and the repository contains no recurring package update configuration. External service settings are unverified.
- `validators/testing/candidate.py` checks declared lock digests. The maintained consumer, runner and private candidate tests in `tests/execution/` cover provider selection, execution and evidence freshness. They do not verify the complete resolved graph or advisory coverage.
- Existing coding, release, licensing and testing obligations remain in force. No effective Standard is retired.

## Proposal acceptance criterion

A routine package update can pass through the existing workflow without extra paperwork. A conflicting update or newly introduced high-risk finding produces an actionable block. A maintainer can enable recurring proposals independently of PR validation.

## Planning review

R1 was presented without approval (digest `bab176ec9df8043e98cc1821efd1014ee09dfe9ceda05b8f7322e14be0260f1b`). The developer requested a leaner R2 in the issue #31 planning conversation. R2 retains the four package requirement IDs. R1's REQ-003 left scope, and REQ-006 and REQ-007 were folded into the remaining acceptance criteria. The developer approved Proposal and Requirements R2 together and authorized Design.
