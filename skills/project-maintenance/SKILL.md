---
name: project-maintenance
description: Bring an existing Versat repository forward by updating Harness artifacts, resolved Standards, templates or metadata through a reviewable migration. Use for upgrades and drift remediation, not new-project creation.
---

# Project Maintenance

## Workflow

1. Locate the installed Plugin root two directories above this file and establish its exact Harness version from [VERSION](../../VERSION).
2. Establish the target project's current Harness version, identity, lockfile and local deviations.
3. Identify the explicit target release; never migrate to an unspecified `latest`.
4. Read the target [changelog](../../CHANGELOG.md) and migration-relevant ADRs from the matching Plugin package.
5. Compute a reviewable diff for Standards snapshots, Skills, templates and metadata using the matching [template migration guidance](../../project-templates/README.md). Classify existing artifacts before relocating them; distinguish consumer content from Plugin exports and application source.
6. Preserve valid project-specific content and surface conflicts instead of overwriting them. For validation adoption, follow the optional validation section of the same template guide, retaining custom test wrappers and a reviewed rollback.
7. For public GitHub targets, compare actual settings with the exact target release's index-resolved security contract using the [security verification procedure](../../docs/guides/public-repository-security.md). Stage reviewable configuration differences and preserve stronger compatible controls, required checks, ownership conflicts and custom content. The renderer and verifier do not apply GitHub changes; use a separate administrative operation only within actual authorization, then rerun live verification. Inspect mode and `public_ready`, retaining failed or unavailable remediation as an explicit gap. Supplied snapshots and local migration work do not establish current remote readiness.
8. Run profile-specific validation and summarize behavior changes, including affected capability references and executor loading. Record integration checks that could not be performed instead of treating package validation as consumer readiness.

Remote updates and Pull Requests require authorization. A successful migration records the exact target version and leaves no hidden local rewrite.

Apply the index-resolved Testing Standard and the [visibility-specific composition procedure](../../project-templates/artifacts/validation/README.md#compose-by-visibility). Use the declared repository visibility and compare it with the actual target before reporting verified setup. Keep unknown remote facts explicit.

When reviewing product communication, compare the current overview or maintained equivalent with the [base prompts](../../project-templates/base/specs/product/overview.md#product-communication). Propose only missing or changed decisions. Preserve other content and pins. Surface inconsistent procedures for owner review before recommending the affected action. Consult the [publication guide](../../docs/user-docs/guides/publish-product-documentation.md).

When adopting product releases, compare the current exact provider and validation wrapper with the [product release procedure](../../scripts/release/README.md). Preserve custom suites. Review the contract and provider pin together, retaining their previous versions for rollback.

## Operating context

Compare the pinned and target project schemas and resolve both indexes. Request owner confirmation for missing operational context. Present an explicit migration and rollback covering manifest, lock, custom checks, prior ownership and workflow conflicts. Inspect inherited jobs and protections separately.
