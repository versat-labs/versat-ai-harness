# ADR-0029 — Use Terraform for infrastructure owned by consumer projects

- Status: Accepted with Design R2
- Decision evidence: The developer replied “Sim” to the joint approval request for Design R2 and ADR-0029 and ADR-0030 in the issue #25 Codex conversation.
- Change: [Issue #25](https://github.com/versat-labs/versat-ai-harness/issues/25), approved Proposal and Requirements R4
- Related decisions: [ADR-0011](0011-root-portable-plugin-package.md), [ADR-0015](0015-explicit-test-execution-and-skill-evaluations.md), [ADR-0027](0027-engine-independent-database-migrations.md), [ADR-0028](0028-dependency-validation.md)

## Context

A manually configured service can be difficult to restore even when the team has the application code. The infrastructure profile requires IaC, yet a software or documentation team can own a CMS, domain or mailing list without a database. A profile check alone misses those resources. A tool installed on an agent cannot establish who owns the resource or authorize a change.

## Decision

Use Terraform CLI and HCL across owning profiles. Resolve the ownership rule through the core index and Terraform-specific controls through the declared technology. Compare the reviewed inventory with tracked configuration and its trusted baseline. Require an owner to resolve gaps. Projects consuming another team's endpoint do not need a local Terraform installation solely for that dependency.

Share capability contracts and tests. Implement resources in cloud-specific modules. Isolate state by owner and target. Keep the CLI version and verified distribution, module revisions and provider selections reproducible. The [Terraform dependency lock](https://developer.hashicorp.com/terraform/language/files/dependency-lock) covers providers. Independently verify module sources and immutable content.

Separate three authorities.

1. Harness validators evaluate declarations and normalized observations deterministically.
2. Explicit test adapters exercise the checked-in configurations with isolated tools and mock providers. [Terraform tests](https://developer.hashicorp.com/terraform/language/tests) default to applying changes, so the routine path admits only explicit plan runs with complete mock coverage and no cloud access.
3. Consumers control privileged inspection, drift resolution, real plans, credentials, approval, execution and operational exercises. An approved PR, package validation or successful release cannot authorize those operations.

The Harness provides working reference configurations and procedures. Service owners demonstrate availability and recovery at the actual destination. Keep native data migrations under ADR-0027. Protect [saved plans](https://developer.hashicorp.com/terraform/cli/commands/plan) like state and expose only sanitized summaries.

## Alternatives and consequences

- OpenTofu is a credible alternative where open governance or native state encryption matters. Standardizing two executors would double the compatibility, plan and state verification burden. A future switch needs a reviewed migration and interoperability tests.
- Pulumi supports reusable general-purpose code. HCL gives the Harness a narrower configuration surface for reproducible checks across projects.
- Ansible can complement machine configuration. A common proposed-change and state contract across clouds is the primary need here. CloudFormation and Bicep would each bind the main workflow to one provider.
- A single configurable cloud module would hide meaningful differences in identity, networking, cost and managed services. Provider-specific modules cost more to maintain but allow independent testing and cutover decisions.

No hosted Terraform service, production import, Kubernetes installation or new privileged Harness service follows from this decision. Terraform onboarding and legacy Azure migration remain deferred under REQ-002.
