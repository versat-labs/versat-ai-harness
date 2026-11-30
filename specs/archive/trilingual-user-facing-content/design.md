---
sdd_version: 3
change: trilingual-user-facing-content
requirements: [REQ-001, REQ-002, REQ-003, REQ-004]
adrs: [ADR-0010, ADR-0015, ADR-0022]
validation:
  - id: CHECK-001
    description: Exercise the provider CLI and render a representative localized UI from actual catalogs.
    requirements: [REQ-001, REQ-002, REQ-003, REQ-004]
    required: true
    method:
      kind: automated
      procedure: >-
        Run python -m unittest discover -s tests/validators -p test_localization.py (proposed).
        Use temporary copies of the maintained example. Assert the visible label and interpolated message in
        each rendered locale. Remove an es key and a pt key separately with fallback enabled, blank a value,
        corrupt a catalog and change a placeholder. Assert failure, locale and key or offending file.
        Add, empty, remove, rename and restore Markdown siblings inside a published directory and for an
        individual root document. Assert the expected findings, clear result after repair, no finding
        for the internal PR template/SDD artifact and an error for missing or unreadable configured inputs.
    inputs:
      include: [validators/localization, tests/validators/test_localization.py, tests/fixtures/localization, standards/core/language.md]
      exclude: []
    outputs: &outputs [docs/validation/trilingual-user-facing-content]
    execution: local
  - id: CHECK-002
    description: Follow the published guide and compare the translated actions and resulting UI.
    requirements: [REQ-001, REQ-002, REQ-003]
    required: true
    method:
      kind: review
      reason: Correct meaning, audience and text bypassing localization require reading the guidance and observing its use.
      procedure: >-
        Starting at the quickstart in each language, follow the guide in a disposable example. Switch locales,
        compare label and formatted message, break and repair one catalog entry and one document sibling.
        Follow language switches, localized user links and labeled English-only technical links.
        Compare changed instructions, prerequisites and outcomes against English. Walk a sample English
        meaning change with equivalent existing PT wording, and a UI diff containing a literal label.
        Record the two locale review decisions and demonstrate where the UI review catches the literal.
        Inspect the real published families and compare the classification of the internal PR template and SDD files.
    inputs:
      include: [README.md, README.es.md, README.pt.md, CONTRIBUTING.md, CONTRIBUTING.es.md, CONTRIBUTING.pt.md, SECURITY.md, SECURITY.es.md, SECURITY.pt.md, docs/product, docs/user-docs, docs/releases, docs/guides, standards, sdd, .github/pull_request_template.md, scripts/validate, validators/localization, tests/fixtures/localization, project-templates/artifacts/validation]
      exclude: []
    outputs: *outputs
    execution: local
  - id: CHECK-003
    description: Verify project and workflow integration and retain the full package suite.
    requirements: [REQ-003, REQ-004]
    required: true
    method:
      kind: automated
      procedure: >-
        Run ./scripts/validate/run.sh --quality-base origin/main. Extend tests/execution/test_ci.py to check
        push and PR routing and execute the actual validation step in disposable checkouts with valid, broken
        and repaired resources. Compare local and workflow command findings and exit status. Exercise the
        reference consumer through provider verification and full validation with both localization and an
        independently failing existing suite. Also run a docs-only consumer, check its explicit UI status and
        break a configured docs source. Expect the corresponding failure and preservation of all required suites.
    inputs: &package
      include: [.github, .agents, .claude-plugin, .codex-plugin, AGENTS.md, CLAUDE.md, VERSION, plugin.json, CHANGELOG.md, README.md, README.es.md, README.pt.md, CONTRIBUTING.md, CONTRIBUTING.es.md, CONTRIBUTING.pt.md, SECURITY.md, SECURITY.es.md, SECURITY.pt.md, docs/product, docs/user-docs, docs/releases, docs/architecture, docs/decisions, docs/guides, skills, agents, resources, schemas, standards, project-templates, validators, tests, scripts, sdd, specs, requirements-validation.txt, ruff.toml]
      exclude: []
    outputs: *outputs
    execution: local
  - id: CHECK-004
    description: Observe translation check results for a real branch push and PR in GitHub Actions.
    requirements: [REQ-004]
    required: true
    method:
      kind: automated
      procedure: >-
        On an authorized test branch or disposable integration repository containing the candidate workflow,
        observe a push with no open PR and a missing sibling. Inspect the run event, checked-out revision,
        locale, path and failing status. Observe the correction pass and a PR run exposing the translation
        result. Record event, tested SHA, run links and outcomes. Local workflow replay is CHECK-003 only.
    inputs: *package
    outputs: *outputs
    execution: ci
coverage:
  - {scenario: {requirement: REQ-001, scenario: 1}, applicability: required, checks: [CHECK-002]}
  - {scenario: {requirement: REQ-001, scenario: 2}, applicability: required, checks: [CHECK-002]}
  - {scenario: {requirement: REQ-001, scenario: 3}, applicability: required, checks: [CHECK-001, CHECK-002]}
  - {scenario: {requirement: REQ-002, scenario: 1}, applicability: required, checks: [CHECK-001, CHECK-002]}
  - {scenario: {requirement: REQ-002, scenario: 2}, applicability: required, checks: [CHECK-001]}
  - {scenario: {requirement: REQ-002, scenario: 3}, applicability: required, checks: [CHECK-002]}
  - {scenario: {requirement: REQ-003, scenario: 1}, applicability: required, checks: [CHECK-001]}
  - {scenario: {requirement: REQ-003, scenario: 2}, applicability: required, checks: [CHECK-001]}
  - {scenario: {requirement: REQ-003, scenario: 3}, applicability: required, checks: [CHECK-002]}
  - {scenario: {requirement: REQ-004, scenario: 1}, applicability: required, checks: [CHECK-003, CHECK-004]}
  - {scenario: {requirement: REQ-004, scenario: 2}, applicability: required, checks: [CHECK-003, CHECK-004]}
  - {scenario: {requirement: REQ-004, scenario: 3}, applicability: required, checks: [CHECK-001, CHECK-003]}
  - {scenario: {requirement: REQ-004, scenario: 4}, applicability: required, checks: [CHECK-003]}
regression:
  - {obligation: {impact: 1, scenario: 0}, checks: [CHECK-001, CHECK-002], rationale: Verify real messages in all locales and retain review of user-visible literals.}
  - {obligation: {impact: 2, scenario: 1}, checks: [CHECK-001, CHECK-003], rationale: Check both Markdown siblings for all current published families and newly added guides.}
  - {obligation: {impact: 2, scenario: 2}, checks: [CHECK-002], rationale: Follow equivalent localized pages and labeled English technical references.}
  - {obligation: {impact: 2, scenario: 3}, checks: [CHECK-002], rationale: Compare commands and operational meaning in the three languages after source edits.}
  - {obligation: {impact: 3, scenario: 1}, checks: [CHECK-001, CHECK-002], rationale: Keep the internal PR template in Spanish and outside the published document scope.}
review:
  revision: 1
  state: approved
  blockers: []
  upstream:
    proposal: 5cbe3b48bacda3783cd1630f024e0be91e643ef1ddf7db64cc6f42f68df00923
  approval:
    source: Developer reply in the issue 26 Codex conversation after reviewing Design R1 and ADR-0022.
    quote: "Aprovo o Design R1 e o ADR-0022. Pode avançar para o planejamento das tarefas."
    revision: 1
    digest: 458f6d1e58fd44dc7a7dafb89dd6093a0f5220540ad43ed9f65095e69f260922
---

# Design

## Scope and project ownership

The Harness 0.5.0 Language Standard already defines the audience and locales. The proposed [ADR-0022](../../../docs/decisions/0022-translation-coverage.md) places scope selection in the project's reviewed validation entry point and mechanical checks in the provider. Use the Language, Documentation, Testing, Coding, Security and Git Standards resolved through the [index](../../../standards/index.yaml). The user guide supplies examples and links back to the canonical policy.

## Markdown discovery

Add a read-only CLI under `validators/localization/validate.py`. The proposed `docs` subcommand accepts a project root, repeated publication directories and individual English document paths. For the Harness, declare `docs/user-docs/` and `docs/product/`, plus the root README, CONTRIBUTING and SECURITY documents. Include the reader-facing release note linked by the README as an individual family. Technical READMEs, changelog engineering records, internal playbooks, PR templates, SDD records and evidence directories fall outside these publication locations. Review new publication locations alongside the user-facing navigation that introduces them.

Scan all Markdown files under each declared directory. Group by parent and basename after removing the final locale suffix. Check the English, Spanish and Portuguese members of every group, including groups discovered solely from a translated file. Support dots in document names. For an individual file, validate the named family even if all members are missing. Reject missing, unreadable or unexpectedly empty declared directories and blank files. A coordinated rename inside a published directory passes. Moving a declared individual document includes updating its path in the same change.

## UI resources and authoring

The reference `ui` subcommand takes explicit English, Spanish and Portuguese catalog paths. File names remain project-owned. For the flat JSON reference, read raw UTF-8 string maps, reject malformed or duplicate keys, and compare each English key against both locales before runtime fallback. Each required value must contain text and have the same set of named replacement fields as English. The example supports simple `{name}` fields and escaped literal braces. Unsupported format syntax produces a diagnostic. A small rendered interface uses the same catalogs, locale selection and formatting path that the guide exercises. Tests inspect its visible label and formatted message in each language.

For a project with plural rules, ICU messages or other catalog formats, use its framework's parser and formatter in a required project test. Apply the same checks to raw locale entries and exercise a representative rendered screen. Preserve existing resource names, locale variants and runtime fallback. A project with no product UI reports UI as inapplicable from its reviewed entry point and still runs applicable document checks. For new or changed screens, the guide asks reviewers to inspect visible and accessible labels, validation messages and errors for literals outside localization. A changed English instruction prompts review of both translations. A brief note in the existing PR review can explain why an existing translation is still accurate.

## Local and CI execution

Keep the Harness family declaration in one script under `scripts/validate/`. Call it from the ordinary local package command and the existing push/PR quality job as a separately named step. The structural job has a PR/main-only condition and cannot provide feature-branch coverage. Use the checked-out tree for a full scoped scan, including the first push of a new branch. Keep the existing quality and archive checks with their respective baselines. Emit deterministic, repository-relative diagnostics with locale and document path or catalog/key, per-surface status and nonzero exit on error. Paths stay inside the selected root. The validator reads files without executing project code or sending content to external services.

For an adopting consumer, provide a worked integration over the existing [optional validation assets](../../../project-templates/artifacts/validation/README.md). The checked-in project command holds its own audience-specific paths and invokes its verified exact provider. Register the checks alongside required suites in full validation, using the existing exit-status adapter for a structural check and native test reporting for rendering tests. Include selected sources, wrapper and fixtures in the consumer's validation inputs. Existing native project pipelines can use the same provider CLI. Keep the shared base template free of example UI, mandatory publication directories and empty locale files.

## Documentation, adoption and validation

Add a localized authoring guide under `docs/user-docs/guides/` and link it from the three quickstarts. Use one maintained example with synthetic messages and documents for both the walkthrough and regression tests. Demonstrate the initial pass, a deliberate omission, its diagnostic and the repair. Review navigation and meaning in English, Spanish and Portuguese. An author can verify the intended result without interpreting a catalog diff.

Consumers adopt through a reviewed provider update. Preserve their previous provider pin, project command, required suites and workflow together for rollback. The implementation updates the architecture overview and Unreleased changelog. This plan requires no translation service, data migration or deployment.

CHECK-001 and the localization cases in CHECK-003 are proposed additions to existing test discovery. CHECK-002 covers meaning, navigation and literal UI text. CHECK-004 requires an actual GitHub Actions observation in an authorized context. If external execution is unavailable, record it as unverified. The Gate 2 decision covers the design and proposed ADR.
