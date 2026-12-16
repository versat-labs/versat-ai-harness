---
sdd_version: 3
change: resolve-internal-domain
status: accepted
owner: Versat
summary: Remove business domains from project identity and Standards selection across all Harness profiles.
risk: high
impact:
  state: assessed
  summary: Retire domain-based selection while preserving product discovery, all other Standards layers, exact provider verification and explicit adoption.
  items:
    - current_contract:
        path: docs/architecture/overview.md
        locator: "## Context model"
        digest: d2114596f1c973694a53228833e136ae0850fa2519b0831727f473b355395746
      effect: supersede
      targets: [REQ-001, REQ-002, REQ-003, REQ-004]
      reason: Replace the single mandatory business classification in ADR-0003 with a four-layer resolution contract and an explicit migration path.
    - current_contract:
        path: standards/index.yaml
        locator: "domains:"
        digest: b36217a812c28ea17b3149847b829fcb877ef47ff1ffd11d34b4ab160c1dbbb7
      effect: supersede
      targets: [REQ-002, REQ-003, REQ-004]
      reason: Retire all four domain selections and account for their rules during migration. Reject leftover domain entries at the new provider revision.
    - source:
        change: bootstrap-product-context
        requirement: REQ-001
        scenarios: [1]
        requirements_digest: 995b643f7cd2bf40832a4afb1f9e984fec31bd1450b392db9fea3c3af42f8cf3
      current_contract:
        path: docs/user-docs/guides/project-bootstrap.md
        locator: "## Try it"
        digest: 5e94abf484ba4e1f8ecc957d7889738c5a1715a19f8831df372e706ea0dc0209
      effect: preserve
      targets: [REQ-001]
      reason: Reuse supplied briefs and collect missing identity and product information without requesting a classification.
    - source:
        change: agent-project-layout
        requirement: REQ-002
        scenarios: [1]
        requirements_digest: cfc7fb408ae20e8c42f54b12ea1175d4daa8bc79c6d2691e839953b668d05d4b
      current_contract:
        path: standards/index.yaml
        locator: "core/agent-artifacts.md"
        digest: b36217a812c28ea17b3149847b829fcb877ef47ff1ffd11d34b4ab160c1dbbb7
      effect: preserve
      targets: [REQ-002]
      reason: All profiles continue to receive the shared artifact contract.
    - source:
        change: coding-standards
        requirement: REQ-004
        scenarios: [1]
        requirements_digest: 1c77bcc4510738b9f23f37ee1a33268e3bdc220db3f83b2f88474d5d8b998bbc
      current_contract:
        path: docs/guides/project-validation.md
        locator: "## Prerequisites and adoption"
        digest: e20ed30f6c29e4ce21937fffb7362a82259a88c33fb27a69bd7de78935988ad6
      effect: preserve
      targets: [REQ-002, REQ-003]
      reason: Keep exact provider checks and observable success and failure in the Python reference integration.
review:
  revision: 2
  state: approved
  blockers: []
  upstream: {}
  approval:
    source: "Developer reply in the issue #77 conversation following the Gate 1 revision 2 review"
    quote: "Aprovo a revisão 2 da proposta e dos requisitos. Avance para o Design."
    revision: 2
    digest: 52c19113289295adfdbeb0c4460701e2f4e3f6c0163fc6ec53a46e1594e91f23
---

# Remove business domains from the Harness

## Context and problem

The Harness asks every project to select one business area. A shared library may serve none of the listed areas. An ERP may span several. Selecting one category in either case can give maintainers a misleading picture of the rules that apply.

## Expected outcome

Teams can initialize and verify projects without choosing a business domain. The Harness selects Standards from core, profile, technologies and criticality. Teams can still describe customers, business processes and obligations in product documentation and specifications.

## Scope

- Remove the field from project identity and bootstrap. Retire the domain layer from the index, active Standards, provider resolution and lock expectations.
- Update maintained fixtures, tests and examples. Keep the shared base and preserve profile composition, product discovery, visibility rules and security checks.
- Give maintainers a migration and rollback procedure. Account for the controls previously selected by the four domain documents.
- Record a successor to ADR-0003, update the architecture and validator references, align user guidance in English, Portuguese and Spanish, and announce the breaking change under Unreleased.

## Out of scope

Publishing a version, upgrading real consumers, changing repository visibility or replacing domains with another classification system. Historical decisions, archived evidence and old releases retain their original context.

## Work tracking

[GitHub issue #77](https://github.com/versat-labs/versat-ai-harness/issues/77). No Shortcut Story was supplied. The original change ID remains stable for traceability.

## Impact and risks

Existing manifests require a domain and existing locks can include a domain document. Silently dropping those entries could conceal a change in obligations. The proposed migration rejects stale inputs at the new provider and lets maintainers review the affected rules before adopting the change. Existing projects can keep their exact provider until ready.

The four documents cover financial approvals and auditability, marketing claims and consent, sales outreach and commitments, and customer data and escalation. Migration guidance must help teams identify where applicable rules remain covered. Moving every rule into core would impose unrelated requirements on other projects.

## Current contract baseline

On clean Harness 0.6.0 at `0e8c64ffa1897aa1142f74fb769edd802872a90a`, the copied base manifest and an exact lock for 12 distinct Standards yielded exit 2 with `Unknown Standards context: domains/internal`. Switching to `finance` failed with those 12 paths and passed after adding its domain Standard. This exercise used the raw template and did not run guided bootstrap.

The schema requires `project.domain`. The provider reads it directly. Maintained consumer, security and Skill fixtures include finance or marketing selections. The template's unresolved lock independently requires an exact pin.

## Proposal acceptance criterion

A new project can verify its exact provider without declaring a business area. An existing project can review the removed rules, adopt the new contract explicitly and revert the migration if needed.

## Planning review

Revision 1 proposed recognizing `internal` and received no approval. The developer approved Proposal and Requirements revision 2 together and requested Design.
