---
sdd_version: 3
change: trilingual-user-facing-content
status: archived
owner: Versat AI Harness maintainers
summary: Help developers deliver product interfaces and user documentation in English, Spanish and Portuguese and catch translation gaps on push.
risk: medium
impact:
  state: assessed
  summary: Extend the existing language policy and Markdown sibling convention with reusable authoring guidance and automated coverage checks. Preserve artifact-specific language rules.
  items:
    - current_contract: &language
        path: standards/core/language.md
        locator: "## Translation requirements"
        digest: 9ac7d50050021daa1c9afb6f3c4fb193a6d597b1fbdaf5f95216cbc70ad630af
      effect: extend
      targets: [REQ-001, REQ-002, REQ-004]
      reason: Apply the product UI obligation to user-visible messages and expose gaps during development and CI.
    - source:
        change: harness-user-documentation
        requirement: REQ-005
        scenarios: [1, 2, 3]
        requirements_digest: d37584fff5b035004dcb6fb020f9099f1411ef7cd612ae667c7e1ffc21595773
      current_contract: *language
      effect: extend
      targets: [REQ-001, REQ-003]
      reason: Generalize the established Markdown naming convention and retain localized navigation and human review of meaning.
    - source:
        change: align-language-standard
        requirement: REQ-002
        scenarios: [1]
        requirements_digest: cdc97969d81fcdebe2e470e01d4bec5299f1aae1fef041c41ea2e658a93d50e3
      current_contract:
        path: standards/core/language.md
        locator: "## Required language by artifact"
        digest: 9ac7d50050021daa1c9afb6f3c4fb193a6d597b1fbdaf5f95216cbc70ad630af
      effect: preserve
      targets: [REQ-001, REQ-004]
      reason: The internal PR template and other internal artifacts retain their assigned language.
review:
  revision: 1
  state: approved
  blockers: []
  upstream: {}
  approval:
    source: Developer reply in the issue 26 Codex conversation after reviewing Proposal and Requirements R1.
    quote: "Aprovo a Proposta e os Requisitos R1. Pode avançar para o Design."
    revision: 1
    digest: 5cbe3b48bacda3783cd1630f024e0be91e643ef1ddf7db64cc6f42f68df00923
---

# Proposal

## Problem and expected outcome

A Versat developer adding a button or publishing a guide already owes users an English source and Spanish and Portuguese translations. Today a developer can follow the repository's validation instructions and still miss a locale. With this change, they can author all three versions, reproduce a missing-translation failure locally and identify the same omission from a GitHub Actions run on the pushed revision.

## Current contract and scope

[ADR-0010](../../../docs/decisions/0010-refine-language-policy.md) assigns language policy to the [Language Standard](../../../standards/core/language.md). The Harness already publishes localized Markdown, including its quickstart and guides. The [Harness workflow](../../../.github/workflows/validate.yml) runs quality checks on branch pushes. The [consumer workflow reference](../../../project-templates/artifacts/validation/python/.github/workflows/validate.yml) runs adopted project suites. Neither defines a general-purpose check for missing UI messages or localized documents.

Cover the Harness's own maintained user documentation and projects adopting this capability at an exact Harness revision. Give developers one worked UI example and one document example, including correction of a failing check. Apply the standard by audience and retain project-native UI localization conventions. Existing consumers adopt through their normal reviewed update.

## Boundaries and risks

Mechanical checks can catch missing files, empty messages and mismatched placeholders. A reviewer still needs to judge meaning, particularly after an English edit that leaves the structure intact. A project with no UI needs a truthful inapplicable result for UI and independent coverage for any published guides. Runtime language-selection UX, machine translation services, new plugin manifest fields, and rollout to other repositories are outside this change.

## Work tracking and review

[GitHub issue #26](https://github.com/versat-labs/versat-ai-harness/issues/26) is the work item. No Shortcut Story is associated with this proposal. Gate 1 covers this proposal and the [acceptance scenarios](requirements.md) together.
