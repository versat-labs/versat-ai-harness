# Bootstrap a project

[English](project-bootstrap.md) | [Português](project-bootstrap.pt.md) | [Español](project-bootstrap.es.md)

Use bootstrap for a new or empty project. Supply its purpose, owner, profile, visibility, criticality, technologies and exact Harness provider. Existing repositories with content use maintenance instead.

Bootstrap writes a version 3 project manifest and a version 1 lock. Keep business context in the product overview. The provider selects core, profile, technology and criticality rules. For older projects, follow the [migration guide](project-maintenance.md#upgrade-to-project-schema-3).

## Try it

Example request; replace the change ID or supply the actual project inputs:

```text
Use $project-bootstrap for this empty repository. Reuse the supplied product brief, ask about missing identity, and present a reviewable skeleton and product context. Do not create remote repositories or PRs.
```

## Expected result

Expect a composed base/profile skeleton, specs/product/overview.md with evidence gaps, .versat/project.yaml, an exact .versat/standards.lock and a project-bootstrap SDD change. The provider index resolves Standards; users do not choose a subset of mandatory policy. Review product assumptions before treating them as requirements.

## Recovery and limits

An empty scaffold does not prove a usable application. Record unavailable runtime checks and avoid empty guides or fictional runnable steps. Conflicting existing content means stop and classify the repository before composing templates.

## Public GitHub security

Use the exact provider's [security procedure](../../guides/public-repository-security.md). Stage assets with `python scripts/bootstrap/public_security.py --output /tmp/public-security-staging`, then run `python validators/security/validate.py --repository owner/repository --live --output /tmp/public-security-report.json` from that provider. Add `--project-root /absolute/consumer` for an installed consumer with a matching exact lock. Review configuration differences and preserve stronger checks and ownership conflicts; only authorized administrative operations apply them.

A public-ready result requires a complete fresh live pass with `public_ready: true`. A local skeleton, policy check, saved snapshot or exit 0 alone is insufficient. Missing permissions or observations remain unverified. Audit does not authorize edits; maintenance verifies authorized remediation and never selects `latest` silently. One eligible code owner's approval satisfies the baseline even when both owners received review requests. External contributors use forks and PRs; no administrative credentials are exposed to fork CI. Release publication and adoption remain separate.

## Private and public validation

Read the project visibility before composing validation assets. For a private repository, install the shared wrapper and configure the reviewed local machine. Skip all Actions validation workflows and the runner preference question. For a public repository, the public overlay supplies hosted PR validation. Confirm remote visibility before reporting setup ready.

[Technical procedure](../../guides/project-validation.md#private-pre-pr-validation)

## Who publishes product news?

In `specs/product/overview.md`, record the blog CMS and mailing list separately. Reuse the brief or link to the approved procedure. Name each service, audience and owner without addresses or credentials. For example, Marketing runs the blog for operators while Support still needs to confirm mailing access. Ask Support for the procedure and leave mailing pending. Confirmed absence enables the [alternatives](publish-product-documentation.md). Review the draft before adoption. No service is configured.

## References

- [Skill (English)](../../../skills/project-bootstrap/SKILL.md)
- [Templates (English)](../../../project-templates/README.md)
- [Project schema (English)](../../../schemas/project.schema.yaml)

[Quickstart](../quickstart.md) · [Harness](../../../README.md)

## Operating stage

Ask the owner to confirm `project.lifecycle_stage`. Use `development` before real use, `production` for live use including an internal MVP, and `deprecated` while phasing out. Keep production controls until verified retirement. Preserve independent criticality.

A site that manages a CMS and a mailing list declares `terraform` even without a database. Record ownership and deferred checks with reasons and triggers. One development environment can suffice. Calling another team's service alone requires no Terraform. Reassess on changes to use, target or commitments.
