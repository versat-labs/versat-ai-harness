---
sdd_version: 3
change: ignore-sdd-container-gitkeep
status: archived
owner: Versat AI Harness maintainers
summary: Exclude the two SDD container markers from baseline dossier selection.
risk: low
impact:
  state: assessed
  summary: The shared selector supplies both archive-only baseline validation and the submission guard. A marker currently produces a spurious ID in either selection when its container is in scope.
  items:
    - source:
        change: coding-standards
        requirement: REQ-003
        scenarios: [4]
        requirements_digest: 1c77bcc4510738b9f23f37ee1a33268e3bdc220db3f83b2f88474d5d8b998bbc
      current_contract:
        path: sdd/metadata.md
        locator: "## PR archive guard"
        digest: 788c3a0ae8ac265a66546d3dddbf35e2c0c81bfa932940f3e5eae34990a0a064
      effect: preserve
      targets: [REQ-001, REQ-002]
      reason: Filtering container markers must retain the existing selection scope and delivery checks for real dossiers in draft and submission workflows.
review:
  revision: 1
  state: approved
  blockers: []
  upstream: {}
  approval:
    source: Developer reply in the Codex chat for GitHub issue 46 after Gate 1 R1 presentation.
    quote: Aprovo a Proposta e os Requisitos da revisão 1. Pode seguir para o Design.
    revision: 1
    digest: 39f7b0addc10d55e2e48f08e7749da31dda3717d6e98d2b84e6ce52e54052bf2
---

# Proposal

## Problem and scope

Developers keep empty SDD containers in Git with a file named `.gitkeep`. In Harness 0.4.0, a delivery check can pass for a prepared archive and then fail when the developer adds a baseline to the same command. The validator reports a missing dossier named `.gitkeep`. A local Git fixture reproduced the selection error at `c17ae38`. Staging `specs/changes/.gitkeep` alongside `specs/archive/example/proposal.md` selected both `.gitkeep` and `example`.

Exclude the exact files `specs/changes/.gitkeep` and `specs/archive/.gitkeep` from affected dossier selection. The main regression risk is ignoring a marker at another depth. A marker inside a dossier provides a legitimate changed path for that dossier. CLI options, archive eligibility, input hashing and the treatment of other filenames are outside the change.

## Current contract

The selector reads both Git diff paths and untracked paths. It retains removed paths and both sides of renames. Archive-only validation restricts selection to the archive container. The submission guard considers both containers and combines baseline IDs with any explicit change ID. Existing guard tests in `tests/validators/test_sdd_v3.py` cover prepared, active and deleted dossiers and empty selections.

## Work tracking

The reproduction and expected behavior come from [GitHub issue #46](https://github.com/versat-labs/versat-ai-harness/issues/46). The issue references no Shortcut Story.
