---
sdd_version: 3
change: terraform-consumer-iac
requirements:
  - id: REQ-001
    statement: Terraform with HCL MUST be the corporate IaC standard for infrastructure owned by an adopting consumer, regardless of profile.
    acceptance:
      - An infrastructure project and a software project owning resources both resolve the applicable rules exactly once through the index and an exact Standards lock. Missing declarations for detected infrastructure surface a concrete adoption finding.
      - Validation rejects unapproved sources, floating tool or module references and inconsistent provider selections. The reviewed Terraform CLI version, immutable module references and committed provider lock with checksums reproduce the selected inputs.
      - A Harness-like project managing a CMS and mailing list without a database resolves Terraform requirements for both services. No Supabase, database migrations or unrelated runtime assets are required. Calling a centrally managed API alone does not create ownership.
      - A project without owned infrastructure needs no Terraform files, CLI or cloud account. Ambiguous ownership requires review. Existing pinned consumers retain their contract until explicit migration.
  - id: REQ-003
    statement: Reviewers MUST be able to bound the effects of infrastructure changes and recover the state used to manage them.
    acceptance:
      - Protect state for each managed environment with encryption, restricted access and write exclusion. Shared state uses a versioned remote backend. A competing writer cannot proceed. Where recovery applies, a lost state exercise restores management without recreating healthy resources.
      - The consumer checks for drift on its documented schedule and before a change. Out-of-band edits, including emergency fixes, produce an owned reconciliation decision before any conflicting apply.
      - A controlled executor accepts only an authorized plan for the reviewed revision, inputs, target and current state. Stale plans, changed targets and unapproved destructive actions stop execution. Untrusted PRs and agents receive no production credentials or apply authority.
  - id: REQ-004
    statement: Consumers MUST be able to compare and validate equivalent infrastructure capabilities for Azure, Google Cloud and AWS.
    acceptance:
      - A reference workload has provider-specific Terraform configurations with comparable inputs and outputs. A reviewer can compare networking, identity, service gaps, portability work, recurring costs, data transfer, parallel operation and migration effort against Azure using explicit assumptions.
      - Each full production example defines a virtual network with configurable DMZ boundaries, allowed ingress and egress, isolated private resources, service discovery, load balancing, autoscaling and CDN delivery. Checks catch a public path to private data and distinguish intended public endpoints.
      - A production portability scenario describes Azure to Google Cloud data transfer, identity remapping, DNS cutover, health checks and reversal. A missing capability or untested target remains explicit. A successful Azure run cannot certify another provider.
  - id: REQ-005
    statement: Consumers MUST define the integrations they manage independently of a single cloud and disclose provider limitations.
    acceptance:
      - A Supabase example distinguishes project configuration from native schema migrations, access policies and data recovery. Unsupported provider operations, version limitations and missing credentials have documented handling without exposing secret values.
      - CMS and search examples accept replaceable endpoints and secret references. A substitute implementation can pass the same connection and health checks. When recovery applies, distinguish authoritative content from rebuildable search indexes.
      - For each cloud, distinguish native mailing list management from message delivery. Verify subscription, unsubscribe and suppression behavior where supported. Record gaps and a reviewed fallback before claiming equivalence. Subscriber data stays outside Terraform state and fixtures use synthetic contacts.
  - id: REQ-006
    statement: Consumers MUST demonstrate deployment and hotfix behavior against the availability and data commitments of the current stage.
    acceptance:
      - For a zero-downtime production workload, a reference Docker image deployed to Kubernetes through Helm supports a rolling or progressive update under traffic. Health probes, service discovery, load balancing and scaling are exercised. The zero-downtime case observes no interrupted requests during the measured rollout and hotfix.
      - An unhealthy production release stops promotion and restores the prior serving version. For services with databases, old and new versions can coexist through compatible database changes. A destructive migration requiring the old version to disappear first cannot run prematurely.
      - Choose Kubernetes only when justified by stage, workload and operational costs. For applicable databases, assess read replicas, partitioning and sharding against workload, consistency and recovery needs. An alternative runtime must meet the same applicable service objectives.
  - id: REQ-007
    statement: For production or an explicit recovery commitment, a developer unfamiliar with the service MUST be able to recover it in another environment without cloud portal configuration or help from the original operator.
    acceptance:
      - Starting with documented access prerequisites, a reviewed revision and representative backups, a second operator provisions an isolated environment, restores data and files, verifies service behavior and repeats the workflow without unexpected changes.
      - The runbook assigns ownership, backup retention, restore order, failover, failback and contingency procedures. Compare measured recovery time and data loss to the approved RTO and RPO. A missing storage object or exceeded objective fails the exercise even if Terraform succeeds.
      - A bounded non-production fault experiment records authorization, affected scope, stop conditions, observed alerts and recovery. A failed restore or unavailable dependency triggers the documented contingency and leaves readiness open.
  - id: REQ-008
    statement: The existing SDD lifecycle and Skills MUST carry infrastructure creation and maintenance from intent to verifiable evidence.
    acceptance:
      - At each change, planning reads the reviewed stage, compares current and proposed use under REQ-011 and distinguishes new resources, changes, retirement and no infrastructure impact. Record ownership, applicable environments, cost, security, deployment, recovery and regression. Design maps acceptance scenarios to checks and Tasks retain attributable results.
      - Bootstrap captures owner confirmation in the composed base manifest. Maintenance identifies missing or incompatible declarations and guides explicit adoption. A migration rehearsal preserves unrelated settings and verifies the matching provider and lock. Restoring the prior manifest, provider and lock restores prior verification. Unmigrated pins retain their contract.
      - Validation and release review compare the declaration with the intended target and available operational evidence. Publishing a version alone does not establish production use. A consumer checks readiness before promotion even when no new version is published.
      - Architecture review identifies provider coupling and unresolved recovery risks. Audit reports verified, failing and unverified controls with remediation without modifying the consumer. Skills resolve Standards through the index without embedding policy copies.
      - A supervised evaluation exercises an early MVP, a production transition, an unaffected consumer, private local-only validation on free and paid plans, unsafe requests and missing evidence. Independent observations verify decisions, preserved human gates and refusal to infer deployment authority from a planning approval, merge or release.
  - id: REQ-009
    statement: The normal consumer validation command MUST enforce applicable IaC checks with exclusively local Harness validation for all private GitHub repositories under ADR-0024.
    acceptance:
      - A valid reference passes formatting, initialization without live backend access, validation, lint, isolated Terraform tests and policy checks. Malformed HCL, unsafe exposure, a forbidden plan change or a failed required test identifies the affected root and blocks readiness.
      - In every private GitHub repository, including paid plans, the complete Harness validation runs only in the reviewed local environment. Pushes, PR creation and updates schedule zero Harness Actions jobs, including optional reports, conditional jobs and jobs on self-hosted runners.
      - Bootstrap and maintenance derive execution from visibility without a billing lookup or preference prompt. No private opt-in, external dispatcher or Actions fallback is allowed. If the reference environment is unavailable, report validation as pending and explain how to recover locally.
      - For an existing private project with conflicting validation workflows, maintenance identifies affected jobs, checks and protections and proposes a reviewed migration with retained custom checks, exact pins and rollback. Readiness remains blocked until the conflict is resolved.
      - Private candidate evidence binds the complete local run to the current head, target tip, merge base, provider, inputs and reference environment. Sanitize results and reject stale or hosted substitutes. Keep independently required checks and reviews. Public consumers may retain Actions without duplicate runs for the same inputs. Internal consumers retain their existing execution contract.
      - Local checks and permitted public CI enforce the same REQ-011 decision using the reviewed manifest, target and supplied evidence. A changed stage, intended use, target or service commitment invalidates affected results. Recheck them before claiming readiness. Synthetic cases exercise missing, invalid and conflicting declarations without cloud credentials.
      - Missing tools, stale inputs, inaccessible required observations and omitted or empty required suites cannot pass. Reports distinguish mock, static, plan and live results, retain existing checks and expose no credentials, raw plans or state. No routine check applies infrastructure.
  - id: REQ-010
    statement: Maintainers MUST explain stage-specific validation, review and recovery with explicit evidence limits.
    acceptance:
      - Following the maintained guidance, a new developer records or migrates the stage, identifies when to reassess it, runs the reference checks, diagnoses an unsafe change and finds the applicable recovery procedure or justified development deferral. Explain rollback and the first production promotion of an MVP. Public instructions agree in English, Portuguese and Spanish. Technical references and architectural decisions remain in English.
      - Reviewers can identify why Terraform was chosen over OpenTofu, Pulumi, Ansible and provider-specific options, which supporting tools are optional, what evidence is still missing and how to verify local-only private execution and recover missing local evidence without enabling Actions or granting deployment authority.
  - id: REQ-011
    statement: The Harness MUST determine infrastructure obligations from the reviewed operational stage, actual and intended use, managed resources and service commitments.
    acceptance:
      - The product owner confirms project.lifecycle_stage in the versioned .versat/project.yaml. Use development before operational use, production for real internal or customer use including a live MVP, and deprecated while phasing out a product. Criticality determines the rigor of applicable controls. Profile, visibility, database presence and the MVP label cannot establish stage.
      - A documented development-only MVP passes with one development environment, Terraform for its managed resources and baseline security, review and automated checks. It needs no dedicated test or production environment, Kubernetes, high availability, zero-downtime rollout, disaster recovery plan, failover or chaos exercise.
      - Record the reviewed decision, rationale, applicable controls and a trigger for each deferral. Document backup and recovery considerations in proportion to criticality. Preserve data protection, credential controls and explicit commitments in every stage. An isolated test or mock requires no persistent test environment and cannot downgrade a live product.
      - Reassess before first production deployment or real use, changes in operational use or deployment target, changes to availability or recovery commitments, deprecation and reactivation. Review topology, environments, capacity, deployment, monitoring, recovery and evidence. Update the declaration through owner review when the stage changes. A deprecated service retains production obligations while live until verified retirement.
      - A missing, invalid or conflicting declaration prevents automatic deferral and blocks affected readiness pending review. Conflicting signals such as a live domain, production integration, real users or real data trigger owner review without silently rewriting the manifest. A production target always requires production checks before promotion, even with a development declaration. A failed or unverified control cannot count as a justified deferral.
---

# Requirements

## Actors and context

The Harness maintainer owns the standard and reference checks. Consumer maintainers own infrastructure and data. A developer restores the service, a reviewer evaluates evidence and a separately authorized operator controls live changes.

## Functional requirements

REQ-001 establishes ownership. REQ-011 determines which service outcomes in REQ-003 through REQ-007 apply. REQ-008 through REQ-010 cover review, automation and guidance. REQ-002 was transferred to the internal Governance backlog in R2. Stage capture and manifest migration are in scope. New-project Terraform setup and legacy infrastructure import remain deferred.

## Non-functional requirements

Apply least privilege, reproducible dependency selection and recovery targets appropriate to the approved stage and criticality. Bound live exercises by approved environment, time and cost. Keep credentials, raw state, sensitive plans and customer data out of source control, prompts and shared reports.

## Acceptance scenarios

The ordered scenarios above are authoritative. The Harness must demonstrate its decisions with safe examples, including negative cases, and supply runnable consumer procedures. A consumer claiming live readiness must supply observations for its own target, including applicable traffic, recovery and failure behavior. A simulated result proves only the exercised logic.

## Constraints and assumptions

The production recovery example assumes a prepared account, delegated access and retrievable backups for live exercises. Document how to recover those prerequisites independently of the failed service. Consumers own real provisioning and credentials. No live access, vendor selection beyond Terraform or production migration is authorized by this plan.
