# Managed dependencies

This Standard applies to managed application, library, build and test packages.
A project without managed packages needs no dependency inventory, tooling or sign-off.

## Resolution

- Use the ecosystem's package manager and reviewed sources. Builds MUST reproduce direct and transitive versions per supported target from a reviewed lock or equivalent. Library consumers can retain supported ranges.
- Full project validation MUST detect manifest drift, missing or conflicting versions and unauthorized sources. Discover native inputs. Bind ambiguous roots or equivalent native checks through reviewed configuration. Report uncovered package sets as unverified.
- Retain applicable contract tests and review dependency direction under the existing Coding and profile Standards. Use native cycle diagnostics where available.

## Security

- Assess both the trusted target and candidate against the same current advisories for all resolved versions. Compare advisory, ecosystem, normalized name, version, source, package root and target. Confirm absence of prior packages before treating a whole project as new.
- Introduced high and critical findings MUST block by default, even without a fix. Keep inherited findings visible with mitigation and preserve stricter controls. A newer version alone is informational. Surface low and moderate findings for follow-up.
- Reuse complete observations for at most 24 hours from the oldest lookup. Invalidate on relevant changes. Unknown severity, incomplete coverage or unavailable required evidence MUST prevent readiness.
- Where existing policy allows exceptions, require a trusted, authorized decision covering the exact risk, justification, mitigation and expiry. Recheck at delivery. Exceptions cannot cure missing evidence.
- Restrict identifiers and details to authorized systems. Preserve separate publication, licensing and security decisions.

## Adoption

Use the existing [Testing Standard](testing.md) execution route and evidence. Teams SHOULD monitor updates and group compatible changes. Tool choice is optional. Automated proposals follow normal validation and review. Never silently update providers or deploy. See the [reference integration](../../docs/guides/project-validation.md#managed-dependencies).
