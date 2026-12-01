# ADR-0022 — Check translation coverage at the product boundary

- Status: Accepted with Design R1
- Change: `trilingual-user-facing-content`, [issue #26](https://github.com/versat-labs/versat-ai-harness/issues/26)
- Related decisions: [language policy](0010-refine-language-policy.md), [portable package](0011-root-portable-plugin-package.md), [explicit test execution](0015-explicit-test-execution-and-skill-evaluations.md)

## Context

The Harness contains English technical specifications, a Spanish internal PR template and trilingual user guides. File extension alone cannot identify the audience. In product code, English fallback can hide missing locale entries even when the UI renders successfully.

## Decision

Each project identifies published Markdown directories and individual public documents in its reviewed validation entry point. A read-only provider command checks all document families within that scope on every run. The project's existing UI resource system owns locale selection, message formatting and rendering. Provide a reference check for flat JSON catalogs with named fields. Projects with other catalog grammars enforce the same observations through their required native suites.

Run the same project checks locally and on branch pushes and PRs. Reviewers assess scope when publication locations change, look for UI text that bypasses localization, and compare meaning in the three languages when the English source changes. The Language Standard owns the policy. The project runner owns execution.

## Alternatives and consequences

A repository-wide Markdown scan would classify internal artifacts as published user material. A list of existing translated files would miss a new guide without siblings. Declared publication directories discover new pages automatically and require review when a new publication directory is added.

A universal catalog schema would require applications to convert resources and could discard native plural or interpolation rules. Framework-specific checks retain those rules, at the cost of verifying each project's integration during adoption. A machine translation or language-identification service would add external dependencies without establishing that a localized instruction produces the same outcome.
