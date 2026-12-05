---
sdd_version: 3
change: ignore-python-generated-files
status: proposed
owner: Versat AI Harness maintainers
summary: Ignore local Python environments and bytecode caches in the Harness repository.
risk: low
impact:
  state: assessed
  summary: The root ignore rules govern local Git status. Preserve existing exclusions while adding Python-generated directories; the README already documents creation of .venv and its instructions remain valid. No related archived requirement governing these ignore rules was found.
  items:
    - current_contract:
        change: ignore-python-generated-files
        artifact: proposal
        locator: "## Current contract baseline"
      effect: extend
      targets: [REQ-001, REQ-002]
      reason: Add Python-generated directory exclusions while preserving existing root ignore rules.
review:
  revision: 2
  state: approved
  blockers: []
  upstream: {}
  approval:
    source: Developer reply in the Codex chat for PR 71 after Gate 1 R2 presentation.
    quote: "Aprovo a Proposta e os Requisitos da revisão 2. Pode atualizar o Design."
    revision: 2
    digest: 9da9cb456c7610cd3fc88a6a77e1b515fe357db1166c845635418cecf06b9206
---

# Proposal

## Context and problem

The README instructs maintainers to create `.venv` at the repository root for local validation. The baseline root `.gitignore` does not exclude it or Python `__pycache__` directories. Consequently, generated dependencies and bytecode appear as untracked files and can overwhelm the changes view. PR #71 already contains a proposed fix, but its CI requires a reviewed SDD delivery dossier.

## Expected outcome and scope

Developers using this Harness checkout can create the documented Python environment and run Python code without these generated directories appearing as untracked files. Update the root ignore rules and record the change in the changelog. Preserve existing ignore rules and tracked files. This affects local Git behavior, not consumer templates or Python execution.

The existing README setup remains accurate; no additional user guide is needed for this internal configuration change. The changelog informs maintainers of the change.

## Out of scope

Deleting local files, changing dependencies, modifying consumer templates or changing SDD enforcement.

## Work tracking

[PR #71](https://github.com/versat-labs/versat-ai-harness/pull/71) contains the existing implementation. No Shortcut Story is associated.

## Impact and risks

The new patterns can also hide untracked directories with these names elsewhere in the checkout. Tracked files remain tracked. Validate representative nested paths and existing exclusions; do not remove generated files.

## Current contract baseline

At base commit `3dbab1280d2b4ce7647826a5359dbc687a00f94f`, the root `.gitignore` excludes `.DS_Store`, `.env`, `.env.*` except `.env.example`, `.idea/`, `.vscode/`, `*.log`, `coverage/`, `dist/`, `build/` and `tmp/`. It does not exclude `.venv/` or `__pycache__/`. The README documents `python3 -m venv .venv` for local validation.

## Proposal acceptance criterion

The requested generated directories no longer appear as untracked files, existing exclusions remain effective, and the delivery is documented and validated under the repository's process.

## Planning review

The developer approved Proposal and Requirements R1 in the Codex chat: "Aprovo a Proposta e os Requisitos da revisão 1. Pode seguir para o Design." The approved R1 digest was `23c81197d54dae5384b5af8f5f9572d68c00da2a863b08b6b6b8e3dcb24443a4`.

R2 removes a circular acceptance criterion: the selected delivery guard requires completed acceptance assessments before it can pass. The maintained suite remains an acceptance scenario; the delivery guard and remote checks remain mandatory later checkpoints under the SDD process, not prerequisites to their own evidence record.
