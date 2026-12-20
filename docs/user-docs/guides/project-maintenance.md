# Maintain an existing project

[English](project-maintenance.md) | [Português](project-maintenance.pt.md) | [Español](project-maintenance.es.md)

Use maintenance for upgrades or drift in an existing repository. Supply the current identity/lockfile, explicit target release, local deviations and maintained validation commands.

## Try it

Example request; replace the change ID or supply the actual project inputs:

```text
Use $project-maintenance to compare this repository with the exact target Harness release I supplied. Preserve local changes, present migration conflicts and a rollback plan, and do not publish remote changes.
```

## Expected result

Expect a reviewable difference covering Standards snapshots, templates, capability references and metadata. Classify consumer artifacts before relocating them. Preserve custom wrappers and tests. Validate against the target provider; record the exact adopted version and integration results.

## Recovery and limits

If no target is supplied, resolve it before modifying pins; never use latest. Surface conflicts instead of overwriting them. Roll back configuration and provider references together, then run the restored original suite.

## Upgrade to project schema 3

Keep the previous provider and files until you decide to upgrade. A project pinned to the old version can continue using it.

1. Verify the previous checkout and save its exact version, commit, manifest, lock, snapshots and workflow pins. Review the controls below against actual project activities. Record where each applicable obligation is covered in project specifications or policies. Resolve gaps before switching.
2. Ask the owner to confirm `project.lifecycle_stage`. Use `development` before real use, `production` for live use including an internal MVP, and `deprecated` while phasing out. Keep production controls until verified retirement. Preserve independent criticality. In one reviewed change, pin the target release and full commit. Set `schema_version: 3` in `.versat/project.yaml`, remove `project.domain` and preserve all other settings. Keep `internal` if it is the repository visibility.
3. Regenerate the entire `.versat/standards.lock` in format 1. From the target version 2 index, include core, profile, all declared technologies and criticality. Record each distinct path once with its version and SHA-256 digest. Update snapshots and workflow pins together.
4. From the clean target checkout, run `python scripts/testing/provider.py --root <consumer>`. Exit 0 confirms the selection. If exit 2 names the old field, revisit step 2. For a stale `domains/` path, repeat step 3. Run the project's full validation for its visibility. To roll back, restore the previous provider and all saved files together and rerun verification and the original suite.

### Controls to review before upgrading

- **Finance** — Keep calculations reproducible and independently reviewable. Require human approval for material transactions and external submissions. Retain audit records of inputs, rules, actor and outcome according to policy.
- **Marketing** — Use approved sources for claims and brand assets. Record destination, audience, owner and correction or rollback procedure for publication. Respect consent and retention for personal data.
- **Sales** — Preserve source, owner and access classification for customer and opportunity data. Apply approval, consent and rate limits to outreach. Trace commitments to approved terms.
- **Customer success** — Restrict access to customer context and retain it only as needed. Define escalation criteria and owners for automated responses. Keep customer commitments traceable.

## Public GitHub security

Use the exact provider's [security procedure](../../guides/public-repository-security.md). Stage assets with `python scripts/bootstrap/public_security.py --output /tmp/public-security-staging`, then run `python validators/security/validate.py --repository owner/repository --live --output /tmp/public-security-report.json` from that provider. Add `--project-root /absolute/consumer` for an installed consumer with a matching exact lock. Review configuration differences and preserve stronger checks and ownership conflicts; only authorized administrative operations apply them.

A public-ready result requires a complete fresh live pass with `public_ready: true`. A local skeleton, policy check, saved snapshot or exit 0 alone is insufficient. Missing permissions or observations remain unverified. Audit does not authorize edits; maintenance verifies authorized remediation and never selects `latest` silently. One eligible code owner's approval satisfies the baseline even when both owners received review requests. External contributors use forks and PRs; no administrative credentials are exposed to fork CI. Release publication and adoption remain separate.

## Private and public validation

For a private repository already using Actions, review the exact provider pin, custom commands, optional and inherited workflows, protections and rollback together. If only the approved CI check changes, reopen Design and then Tasks. If Requirements promise CI, reopen them first. Keep previous approvals and CI records, then rerun the revised local plan.

[Technical procedure](../../guides/project-validation.md#private-pre-pr-validation)

## Optional updates

Try the [proposal example](../../guides/project-validation.md#managed-dependencies) in a clean checkout. Review the local patch and full validation outcome. Group compatible updates, isolate major or pre-1.0 changes and address security fixes first. If resolution fails, review constraints and approved wheels before retrying.

To enable weekly checks, adapt the inactive `weekly.cron.example` in an authorized local scheduler. Confirm a successful run with the current settings within the last scheduled interval before claiming active monitoring. Remove the job to disable it. Required checks continue. To roll back adoption, restore the previous exact provider, Standards lock, manifests, package locks, environment, wrapper and matching report verifier together. Rerun validation and check existing protections.

## Review communication settings

Compare the approved blog and mailing procedures with `specs/product/overview.md` or its equivalent. Keep the owner and audience for each. If the CMS is confirmed absent and email works, propose [Markdown and email](publish-product-documentation.md). If mailing instructions disagree, ask the owner to reconcile them before sending. Review only the necessary edits. Preserve service configuration and exact pins. Restore the prior reviewed references if adoption fails.

## References

- [Skill (English)](../../../skills/project-maintenance/SKILL.md)
- [Changelog (English)](../../../CHANGELOG.md)
- [Migration (English)](../../../project-templates/README.md)

[Quickstart](../quickstart.md) · [Harness](../../../README.md)
