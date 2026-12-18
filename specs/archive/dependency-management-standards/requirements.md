---
sdd_version: 3
change: dependency-management-standards
requirements:
  - id: REQ-001
    statement: The Harness MUST apply dependency management through existing Standards resolution and project validation wherever packages are managed.
    acceptance:
      - The exact provider resolves the common policy once across profiles and overlapping technologies. Missing or mismatched locked Standards prevent execution. A project without managed packages needs no package inventory, tools or additional sign-off.
      - In a project with multiple supported manifests, validation discovers the package sets from native inputs and uses additional configuration only for ambiguous scope. A detected unsupported format or unavailable required tool leaves affected coverage unverified with recovery guidance.
      - The normal validation command includes required dependency checks. The Harness and a public reference consumer retaining CI expose results through existing PR checks. Private adopters use the reviewed local candidate path exclusively. Internal projects keep their execution contract and independent controls remain required.
      - A routine update adds no manual checklist, separate report or approval step. A targeted pass cannot override missing or failed required suites. Inspection executes no project commands and retries preserve previous outcomes.
  - id: REQ-002
    statement: Developers MUST be able to reproduce direct and transitive package versions and detect incompatible resolution using native tools.
    acceptance:
      - For the Harness validation tools and a Python consumer, a reference test reproduces package identities, versions and sources in two clean environments for the same target. Routine validation checks the manifest against the lock or equivalent without requiring two installations per PR.
      - A missing required lock, drift, unapproved package source or conflicting constraint fails with the affected input and a corrective action. Validation leaves reviewed inputs unchanged. A consistent update passes the resolution check.
      - A library can retain supported consumer ranges while reproducing its build. When a public contract changes, existing compatibility checks still apply and a failed required check blocks delivery.
      - Following the existing English, Portuguese or Spanish guide, a developer can validate an update, diagnose a conflict and verify the correction. A maintainer can adopt or restore the exact provider, locks and validation configuration together while preserving custom checks.
  - id: REQ-004
    statement: Automated vulnerability checks MUST cover resolved direct and transitive packages and distinguish introduced risk from existing findings.
    acceptance:
      - A current scan identifies the assessed inputs, advisory source, observation time and coverage. A newer version alone is informational. Low and moderate findings surface for follow-up through existing channels without a new mandatory ticket per finding.
      - A high or critical finding introduced by the candidate blocks delivery by default. Authorized reviewers can identify the package, dependency path, version, advisory and available fix or mitigation. Absence of a fix grants no waiver.
      - A matching pre-existing finding remains visible for risk-based treatment by the responsible team. It does not introduce a blanket block on unrelated changes. Existing blocks and stricter project controls still apply.
      - Where existing policy permits an exception, only an authorized, justified, unexpired decision covering the affected scope and mitigation can change the blocking outcome. An expired, missing or out-of-scope decision leaves the block in force.
      - A missing required comparison, incomplete graph, unknown severity, stale advisory data or unusable scan leaves the affected result unverified and prevents readiness. A retry must assess current inputs. Shared results omit private data and a clean scan grants no licensing or publication clearance.
  - id: REQ-005
    statement: The Harness MUST provide a working example of automated maintenance that teams can adopt with their preferred tooling.
    acceptance:
      - A recurring update example produces a reviewable change to native package inputs, groups compatible updates where supported and highlights security fixes and major upgrades. Proposed changes follow the same checks as human updates. Conflicts identify the constraint for the maintainer.
      - A maintainer can configure or disable the example using existing maintenance guidance. Bootstrap, maintenance or audit distinguishes configured monitoring from verified operation. A disabled or unobservable monitor cannot be reported as active. Routine PRs require no proof of monitor status.
      - Declining optional monitoring leaves required resolution and security checks active. The example respects repository visibility and never silently changes the provider pin, merges a proposal or deploys a product.
---

# Requirements

## Actors and context

Developers use their existing package manager. Reviewers use the existing PR evidence. Maintainers choose compatible automation and handle outstanding findings through existing ownership and review channels.

## Functional requirements

The four requirements above cover applicability, reproducible resolution, security and automated maintenance. A package lock describes project dependencies. The Standards lock selects the exact Harness policy. Neither substitutes for the other.

## Non-functional requirements

Keep the reference regression suite reproducible offline after setup with synthetic observations. Distinguish those results from current advisory checks and observed service operation. Untrusted PRs receive no privileged credentials. Only authorized systems may receive private package data.

## Acceptance scenarios

For the risk comparison, assess the trusted target and candidate for the same supported environment against the same current advisory data. A finding is inherited only when the same advisory affects the same package version in the same scope on the target. A newly affected package set counts as introduced. On first adoption with no prior managed graph, assess the entire candidate as new. If a prior graph exists but cannot be verified, the required comparison is unverified.

## Constraints and assumptions

Python is the first executable reference. Other ecosystems may use equivalent native controls. Recurring monitoring is recommended and vendor choice is optional. The existing Testing Standard governs required suites and evidence. Design will define supported inputs, comparison details, advisory freshness and severity mapping, and the example integration.
