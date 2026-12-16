---
sdd_version: 3
change: resolve-internal-domain
requirements:
  - id: REQ-001
    statement: Project identity and bootstrap MUST work for every profile without a business domain.
    acceptance:
      - The active schema and base template omit project.domain. Each composed profile validates with the remaining required identity fields and technologies.
      - Given a brief for a shared library or a product spanning several business areas, bootstrap reuses supplied context, asks for missing required information and produces the product overview and identity without requesting, inferring or writing a domain.
      - Private, internal and public remain valid visibility values with their existing behavior. Removing another required field or adding an unsupported property still fails validation.
  - id: REQ-002
    statement: The provider MUST verify exactly the distinct Standards selected by core, profile, technologies and criticality.
    acceptance:
      - The active index has no domain layer. No business-area Standards remain in the active catalog or appear in newly resolved locks.
      - Using the shipped base manifest unchanged and a matching exact lock against a clean provider, verification exits 0 and reports pass with exactly the expected paths.
      - Across supported profiles and criticalities, core includes the agent artifact and public security policies. Selecting Python and FastAPI together includes their applicable paths once each. Empty technology lists also resolve correctly.
      - Invalid profiles, technologies or criticalities yield exit 2 and an unverified result identifying the invalid context.
      - Unresolved or mismatched pins, a dirty provider, missing, extra or duplicate paths and incorrect Standard versions or digests each yield exit 2 and an unverified result before suite execution.
  - id: REQ-003
    statement: Existing consumers MUST be able to review, adopt and reverse the breaking change explicitly.
    acceptance:
      - The new provider reports an obsolete project.domain field or a stale domain path in an otherwise current lock as unverified with exit 2. Each diagnostic identifies the incompatible input and points to corrective action.
      - A representative legacy consumer can remove the field, preserve unrelated project settings, pin the new provider and regenerate a matching lock. Verification succeeds without any domain entry.
      - A consumer remaining on its previous exact provider retains its original files and behavior. Restoring the previous provider, manifest and lock together after a migration restores the prior verification result.
  - id: REQ-004
    statement: Maintainers MUST be able to identify the policy impact and follow the revised contract in the supported documentation.
    acceptance:
      - Migration guidance accounts for the rules formerly selected for finance, marketing, sales and customer success. It explains how to review each applicable obligation and retain it in project specifications or policies without imposing it on all profiles.
      - A successor ADR explicitly supersedes ADR-0003. The architecture, Standards and validator references, maintained examples and Unreleased changelog describe the revised selection and compatibility boundary consistently.
      - English, Portuguese and Spanish user guidance agrees on bootstrap inputs, exact adoption, handling legacy manifests and locks, and rollback. New project instructions require no business classification.
---

# Requirements

## Actors and context

Developers initialize projects from the shared template. Maintainers decide when to adopt a reviewed provider revision. Reviewers need to see which obligations leave the shared Standards catalog and how affected projects can preserve them.

## Functional requirements

Business context remains useful in product discovery and project requirements. It has no role in provider selection. The same four layers apply to every profile, including hybrid projects.

## Non-functional requirements

Preserve provider provenance, the existing JSON result and exit code conventions, template composition, current validation suites and visibility-specific controls. Keep release adoption explicit and versioned.

## Acceptance scenarios

Exercise the actual base manifest and its hidden files. Derive expected paths from the four applicable index layers, including overlapping selections. The historical count of 12 is an observation only. Retain coverage in the consumer, security and Skill fixtures and distinguish successful verification from successful suite execution.

## Constraints and assumptions

The proposed compatibility boundary is the adopting provider revision. The prior manifest and lock remain valid with their matching prior provider. Use a controlled fixture for migration and rollback. No consumer repository or published release changes as part of this work.
