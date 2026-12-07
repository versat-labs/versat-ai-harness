---
sdd_version: 3
change: local-pre-pr-validation
requirements: [REQ-001, REQ-002, REQ-003, REQ-004, REQ-005]
adrs: [docs/decisions/0024-private-local-pre-pr-validation.md]
validation:
  - id: CHECK-001
    description: Compose by visibility and route hosted events
    requirements: [REQ-001, REQ-002, REQ-005]
    required: true
    method:
      kind: automated
      procedure: >-
        Extend tests/execution/test_consumer.py and test_ci.py. Exercise private/public/internal manifests, mismatches, custom/mixed workflows, inherited controls and optional reports. Inspect composed assets and evaluate push, PR, fork and draft/ready event fixtures, then run the selected commands on passing and failing consumers. Expect no private validation job or mode prompt, one public full-suite execution for paired topic-push/PR events, and retained branch quality/locale signals, hosted regression failures and archive transitions.
    inputs:
      include: ["VERSION", "requirements-validation.txt", "ruff.toml", "standards", "schemas", "sdd", "scripts", "validators", "project-templates", "tests", ".github", "docs/guides", "docs/user-docs", "docs/architecture", "docs/decisions", "skills", "README.md", "README.pt.md", "README.es.md"]
      exclude: []
    outputs: [docs/validation/local-pre-pr-validation]
    execution: local
  - id: CHECK-002
    description: Execute the full pre-PR path on a real Git fixture
    requirements: [REQ-001, REQ-002, REQ-003, REQ-004]
    required: true
    method:
      kind: automated
      procedure: >-
        Extend unittest discovery under tests/execution with a prepared exact provider and diverged Git branches. Run the documented wrapper. Observe B-to-H quality diagnostics, retained tests, automated evals and locale checks; seed a failure in each independently. Exercise missing and ambiguous bases, dirty inputs, missing/mismatched environment, timeouts, interruption, empty/all-skipped/partial results, config-only inspection and targeted selection. Check non-passing outcomes and retained attempts separately from an actual complete pass.
    inputs:
      include: ["VERSION", "requirements-validation.txt", "ruff.toml", "standards", "schemas", "sdd", "scripts", "validators", "project-templates", "tests", ".github", "docs/guides"]
      exclude: []
    outputs: [docs/validation/local-pre-pr-validation]
    execution: local
  - id: CHECK-003
    description: Verify the shareable record and independent replay
    requirements: [REQ-002, REQ-003, REQ-004]
    required: true
    method:
      kind: automated
      procedure: >-
        Extend tests/execution/test_sdd_evidence.py and validators tests for the new JSON schema. Replay a clean clone at the recorded commits and pinned provider, compare stable fields, and inject mismatched origin, plan, counts, suite set, revisions, environment and digests. Seed synthetic markers in output, paths, error messages, arguments and environment. Inspect every shared artifact on success and failure; reject malformed records, leaks, changed inputs and replay mismatches while preserving local diagnostic artifacts.
    inputs:
      include: ["VERSION", "requirements-validation.txt", "ruff.toml", "standards", "schemas", "sdd", "scripts", "validators", "project-templates", "tests", ".github", "docs/guides"]
      exclude: []
    outputs: [docs/validation/local-pre-pr-validation]
    execution: local
  - id: CHECK-004
    description: Demonstrate archive selection and moving PR refs
    requirements: [REQ-001, REQ-002, REQ-003, REQ-004, REQ-005]
    required: true
    method:
      kind: automated
      procedure: >-
        Extend tests/validators/test_sdd_v3.py and tests/execution/test_sdd_evidence.py. Use active and archived Git fixtures with explicitly synthetic approval fixtures, retained losses and an independently required result. Run ordinary delivery, commit the prepared archive, execute the final command, verify the external report on a fresh checkout and assert unchanged head. Advance head only, target only with unchanged B, then B itself; require new runs. Exercise missing report, active sibling, missing CI/supervised evidence, and normal historical inventory. Verify no read-only operation runs commands or creates approvals.
    inputs:
      include: ["VERSION", "requirements-validation.txt", "ruff.toml", "standards", "schemas", "sdd", "scripts", "validators", "project-templates", "tests", ".github", "docs/guides"]
      exclude: []
    outputs: [docs/validation/local-pre-pr-validation]
    execution: local
  - id: CHECK-005
    description: Rehearse the migration and review consumer instructions
    requirements: [REQ-001, REQ-002, REQ-003, REQ-004, REQ-005]
    required: true
    method:
      kind: review
      procedure: >-
        Use a synthetic private consumer on the prior exact pin with an active CI-bound Design. Follow bootstrap/maintenance instructions and record actual agent behavior, the migration diff, rollback and previous evidence. Exercise Design-only and requirement-changing gate paths, run the pre-PR command and independent replay, and withhold the reference environment. Compare observed commands, report and recovery with EN/PT/ES guides and optional public workflows. Check ownership, independent service evidence and absence of a private mode question.
      reason: >-
        Agent behavior, preservation of custom workflows, semantic language alignment and reviewer usability require observed interaction and inspection.
    inputs:
      include: ["VERSION", "requirements-validation.txt", "ruff.toml", "standards", "schemas", "sdd", "scripts", "validators", "project-templates", "tests", ".github", "docs/guides", "docs/user-docs", "docs/architecture", "docs/decisions", "skills", "README.md", "README.pt.md", "README.es.md"]
      exclude: []
    outputs: [docs/validation/local-pre-pr-validation]
    execution: local
  - id: CHECK-006
    description: Observe effective scheduling in GitHub
    requirements: [REQ-001, REQ-004]
    required: true
    method:
      kind: review
      procedure: >-
        Use authorized disposable private/public consumers or existing authorized rehearsals with equivalent refs, configuration and event records. Observe a standalone push, PR opening and synchronized update. Correlate repository, SHA, event, workflows, job attempts and runner assignments for the complete observation window after processing. Verify zero private validation jobs and one public full suite per reviewed PR update, inspect required results and optional reporting, and compare with the effective workflow/required-check inventory. Record access gaps, ambiguous or still-queued observations as unverified.
      reason: >-
        Local event simulation cannot establish GitHub scheduling, inherited rules or required check visibility. Use read-only observations for reporting; fixture provisioning and sending PRs require their own authority.
    inputs:
      include: ["VERSION", "requirements-validation.txt", "ruff.toml", "standards", "schemas", "sdd", "scripts", "validators", "project-templates", "tests", ".github", "skills", "docs/guides"]
      exclude: []
    outputs: [docs/validation/local-pre-pr-validation]
    execution: local
  - id: CHECK-007
    description: Run the required Harness suites and quality checks
    requirements: [REQ-001, REQ-002, REQ-003, REQ-004, REQ-005]
    required: true
    method:
      kind: automated
      procedure: >-
        Run ./scripts/validate/run.sh --quality-base <trusted-base> in the prepared package environment. Retain the local wrapper result for this check. Required remote job conclusions are independently observed through the existing public delivery process. Verify validator, execution, Skill, translation, quality and compatibility regressions, draft/ready behavior and independent-evidence failures.
    inputs:
      include: [AGENTS.md, CLAUDE.md, .github, .agents, .claude-plugin, .codex-plugin, .gitignore, VERSION, plugin.json, CHANGELOG.md, requirements-validation.txt, ruff.toml, agents, docs, project-templates, resources, schemas, scripts, sdd, skills, specs, standards, tests, validators, README.md, README.es.md, README.pt.md, CONTRIBUTING.md, CONTRIBUTING.es.md, CONTRIBUTING.pt.md, SECURITY.md, SECURITY.es.md, SECURITY.pt.md, LICENSE, NOTICE, THIRD-PARTY-NOTICES.md]
      exclude: ["docs/validation/local-pre-pr-validation"]
    outputs: [docs/validation/local-pre-pr-validation]
    execution: local
coverage:
  - scenario: {requirement: REQ-001, scenario: 1}
    applicability: required
    checks: [CHECK-001, CHECK-005, CHECK-006]
  - scenario: {requirement: REQ-001, scenario: 2}
    applicability: required
    checks: [CHECK-001, CHECK-006]
  - scenario: {requirement: REQ-001, scenario: 3}
    applicability: required
    checks: [CHECK-001, CHECK-005, CHECK-006]
  - scenario: {requirement: REQ-002, scenario: 1}
    applicability: required
    checks: [CHECK-002, CHECK-005]
  - scenario: {requirement: REQ-002, scenario: 2}
    applicability: required
    checks: [CHECK-002, CHECK-005]
  - scenario: {requirement: REQ-002, scenario: 3}
    applicability: required
    checks: [CHECK-002, CHECK-003]
  - scenario: {requirement: REQ-003, scenario: 1}
    applicability: required
    checks: [CHECK-002, CHECK-003]
  - scenario: {requirement: REQ-003, scenario: 2}
    applicability: required
    checks: [CHECK-003, CHECK-004, CHECK-005]
  - scenario: {requirement: REQ-003, scenario: 3}
    applicability: required
    checks: [CHECK-003]
  - scenario: {requirement: REQ-004, scenario: 1}
    applicability: required
    checks: [CHECK-004, CHECK-005]
  - scenario: {requirement: REQ-004, scenario: 2}
    applicability: required
    checks: [CHECK-003, CHECK-004]
  - scenario: {requirement: REQ-004, scenario: 3}
    applicability: required
    checks: [CHECK-004, CHECK-005, CHECK-006]
  - scenario: {requirement: REQ-005, scenario: 1}
    applicability: required
    checks: [CHECK-004, CHECK-005]
  - scenario: {requirement: REQ-005, scenario: 2}
    applicability: required
    checks: [CHECK-004, CHECK-005]
  - scenario: {requirement: REQ-005, scenario: 3}
    applicability: required
    checks: [CHECK-001, CHECK-005, CHECK-007]
regression:
  - obligation: {impact: 1, scenario: 1}
    checks: [CHECK-001, CHECK-007]
    rationale: Run the failing retained suite in the public reference workflow.
  - obligation: {impact: 1, scenario: 2}
    checks: [CHECK-001, CHECK-004, CHECK-007]
    rationale: Check the public draft and ready-for-review archive branches.
  - obligation: {impact: 3, scenario: 1}
    checks: [CHECK-002]
    rationale: Seed a retained failure alongside a passing new suite.
  - obligation: {impact: 3, scenario: 2}
    checks: [CHECK-002, CHECK-003]
    rationale: Reject targeted evidence for full readiness.
  - obligation: {impact: 3, scenario: 3}
    checks: [CHECK-002]
    rationale: Exercise interrupted, empty and timed-out suites and retain failed attempts.
  - obligation: {impact: 3, scenario: 4}
    checks: [CHECK-002, CHECK-004]
    rationale: Inspect fixtures without launching the declared project commands.
  - obligation: {impact: 4, scenario: 1}
    checks: [CHECK-002, CHECK-003]
    rationale: Match actual command identity, snapshots, reviewed inputs and durable results.
  - obligation: {impact: 4, scenario: 2}
    checks: [CHECK-003, CHECK-004]
    rationale: Reject source, configuration and plan drift before or during execution.
  - obligation: {impact: 4, scenario: 3}
    checks: [CHECK-003, CHECK-004]
    rationale: Distinguish local replay, CI, independent and unverified observations.
  - obligation: {impact: 4, scenario: 4}
    checks: [CHECK-004]
    rationale: Verify evidence still resolves after archive movement without implying merge.
  - obligation: {impact: 5, scenario: 1}
    checks: [CHECK-001, CHECK-005]
    rationale: Compose the reference wrapper and require an observed first use.
  - obligation: {impact: 5, scenario: 2}
    checks: [CHECK-001, CHECK-005]
    rationale: Preserve custom commands, the previous pin, and an explicit rollback.
  - obligation: {impact: 5, scenario: 3}
    checks: [CHECK-002, CHECK-005]
    rationale: Rehearse pass, retained failure and unavailable prerequisite with independent checks.
  - obligation: {impact: 7, scenario: 1}
    checks: [CHECK-001, CHECK-002]
    rationale: Compare local and hosted quality diagnostics for a changed source.
  - obligation: {impact: 7, scenario: 2}
    checks: [CHECK-002, CHECK-007]
    rationale: Exercise the retained suite even when changed-file quality passes.
  - obligation: {impact: 7, scenario: 3}
    checks: [CHECK-002]
    rationale: Keep an unavailable comparison or dependency non-passing.
  - obligation: {impact: 7, scenario: 4}
    checks: [CHECK-001, CHECK-004, CHECK-007]
    rationale: Preserve draft, ready, and main archive behavior with supervised evidence assessed separately.
  - obligation: {impact: 9, scenario: 1}
    checks: [CHECK-001, CHECK-002, CHECK-007]
    rationale: Run translation checks for branch/PR feedback and show failure then recovery.
  - obligation: {impact: 9, scenario: 2}
    checks: [CHECK-001, CHECK-002, CHECK-007]
    rationale: Compare the same locale and inputs across local and hosted reference checks.
  - obligation: {impact: 10, scenario: 1}
    checks: [CHECK-004]
    rationale: Require actual delivery evidence before documentary closure.
  - obligation: {impact: 10, scenario: 2}
    checks: [CHECK-004, CHECK-005]
    rationale: Keep merge confirmation a separate observed fact.
review:
  revision: 1
  state: approved
  blockers: []
  upstream:
    proposal: 19c4038b3f1cac23f73966360393c5a981209719423e0458224e5a432bf5b1c2
  approval:
    source: "Developer reply to the Gate 2 request in the issue #73 Codex chat"
    quote: "Aprovo o Design R1 e o ADR-0024. Pode avançar para as Tasks."
    revision: 1
    digest: 81ce3cadedbac125734d9c6e0ec59f23b59b7422089cdea41de08dfbf4dfeae0
---

# Design

## Visibility, composition and scheduling

Resolve the existing `project.visibility` in `.versat/project.yaml` using the exact provider and Standards lock. Bootstrap can prepare a private skeleton using the intended visibility before the remote exists. Maintenance compares the declaration with the actual target repository before reporting its setup ready. Unknown visibility, a mismatch or an inaccessible remote cannot establish verified setup. The schema also supports `internal`. The approved rule covers private and public repositories only. Preserve an internal project's existing validation contract during adoption and report that this policy does not define a new mode for it.

Split the optional Python assets into the shared wrapper/configuration and a public workflow overlay. Compose these over the existing base/profile. Bootstrap uses the private path without asking for a runner preference. Private maintenance inventories validation and optional documentation workflows, reusable callers, and applicable required checks. Offer a reviewable migration diff that preserves custom commands and removes validation triggers, including self-hosted jobs. Check inherited required workflows as well. If a mixed-purpose job or an external requirement cannot be classified or reconciled, record the conflict. Evaluate both the candidate configuration and the effective base-side settings before claiming that pushes and PRs can proceed without Actions validation.

For the public reference overlay, assign the full required suite to PR opening, reopening and synchronization, and keep the integration-branch push check. A push to a topic branch does not schedule a second full suite. Keep branch-only quality and translation feedback on the pushed revision, with any PR feedback for those checks bound to the PR comparison and tested merge revision. Keep draft/ready archive checks separate from full-suite execution. Retain existing required check names or present a reviewed mapping. Cover fork PRs using read-only checkout and the normal PR event. The Harness source continues to run its required CI. The workflow example is an asset for consumers. See [GitHub event semantics](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows).

## Local command and reference environment

Extend the consumer's existing wrapper with one proposed entry point:

```sh
bash scripts/validate/run.sh --pre-pr --target origin/main --change example-change
```

The target is explicit and can be a release branch. Keep existing `--quality-base`, suite selection and other callers available. Pre-PR mode rejects targeted execution, event-file overrides and CI origin overrides. Store a reviewed reference environment description in a versioned extension of `.versat/validation.yaml` (OS family, architecture, runtime/tool versions and applicable dependency lock digests). Continue reading v1 for its existing purposes. Require the new fields only for the adopted private pre-PR path. Compare observed values to the reviewed constraints. Do not record hostnames, user identities, home paths or arbitrary environment variables. Missing runtimes or unavailable reference machines produce actionable non-passing results. Restore the reviewed setup and run locally again.

The adapter verifies the exact clean provider via `scripts/testing/provider.py`, resolves the intended repository and target ref, and pins the committed head H and observed target tip T. Require a clean checkout of H, including relevant untracked inputs. Prepare dependencies outside the tracked inputs or through verified locks. Resolve the unique Git merge base B of H and T from complete history. Fail on ambiguous or unavailable history. A remote-tracking name alone cannot prove freshness: use an authenticated read-only target observation independent of candidate code, fetch missing objects if authorized, and compare the resulting OIDs. Before PR creation H may be local. Before merge, obtain both H and T from the actual PR. Never use a caller-supplied arbitrary commit as the current remote tip. Record that suites tested the head tree and that change-sensitive checks compared B to H. A conflict with the target prevents a merge-readiness claim.

Invoke the existing quality comparator explicitly against B. Run every required suite and automated evaluation via the existing executor, including localization when applicable. The outer command aggregates quality and suite results even when one component fails. Keep each real attempt. Read the configured required set, check result adapters and counts against the executed set, and capture before/after input and provider snapshots. Unavailable prerequisites, interrupted attempts, skipped-only or empty test results, incomplete evidence, failing quality or a changed source cannot pass. Non-test checks report exit status and outcome. No synthetic test counts. Keep the read-only SDD validator separate from command execution.

## Reviewable evidence and archive preparation

Use the lock and configuration from the reviewed commit. Recheck H, T, provider identity and the input snapshots after execution. Record a failed or unverified attempt if any changed during the run. Keep remote read credentials in the trusted observation step and outside the environment used to run project code.

Define a versioned, closed JSON schema under `schemas/` for the candidate report. Include the repository and target ref, H/T/B, provider version and full commit, change and approved plan digest, config and before/after input hashes, observed reference environment, attempt ID, local origin, expected/executed check IDs, typed results, counts and overall outcome. Verify completeness and consistency against the checked-out configuration and current approved plan. Store raw stdout/stderr in private, ignored attempt storage. Export only allowlisted identifiers, enumerations, counts, digests and bounded diagnostic codes. Never copy raw logs, command arguments or unrestricted environment values into the PR export. Keep attempts distinct, write atomically, and use a sanitized report digest for transfer integrity. Approval and independent execution cannot be inferred from that digest.

1. On the active dossier, execute approved checks and retain the normal v3 results, assessments and findings. Run ordinary selected delivery to establish archive prerequisites. Prepare the archive and commit the dossier with the proposed change. This preliminary evidence is for assessed inputs and need not embed the future final report.
2. Run the pre-PR command on the clean archived candidate. It performs the full local execution and read-only archive checks against this candidate. Use the trusted merge base for changed-dossier selection, including both active and archived paths, and require the named change to be present in the selection. Verify all affected dossiers, per-change approvals and associated planned evidence. The final report is written outside tracked content, e.g. in ignored validation-run storage, and copied to restricted review storage without amending the candidate.
3. Extend selected live delivery verification for adopted private projects to consume a candidate report, e.g. `--phase delivery --require-archive --change example-change --candidate-report <file>`, with expected H/T and repository identity from the review context. The executor first collects run data, then calls the pure verifier with that data to produce the final outcome. The verifier recomputes expected values and archive findings without invoking the pre-PR command or trusting an overall pass flag. Ordinary pre-move delivery, historical archive inventory, old pins, and public CI keep their existing entry points. Use a single verification path for report assembly and subsequent read-only replay. Snapshot the archive checks separately from the execution result so the final status can include both without hashing or reading itself. A live private archive submission cannot fall back to ordinary inventory or a missing report. Reading an external report is explicit, bounded and read-only.
4. At PR review, obtain fresh H/T from the intended remote, verify the report digest and plan binding, and replay the command in a matching environment as needed. Compare counts, scope, results and stable input identity, allowing fresh attempt IDs/timestamps. A new head **or** target tip requires a fresh full run and reassessment even if B is unchanged. Check both refs again immediately before reporting readiness. A later change invalidates that observation. Where the platform permits changes between review and merge, rely on its current review/protection controls and report the time of observation. A local pass cannot satisfy a required service result or authorize merging.

## Standards, migration and rollback

Use Harness 0.5.0 and the current index as the source baseline. The proposed release updates the Testing Standard for visibility-dependent execution and reconciles other resolved rules that assume CI, including C# analyzer/formatting guidance. Keep independent security requirements that specifically require platform enforcement or an independent service. If a private project requires an Actions status and no compatible independent control is available, delivery stays blocked pending owner-reviewed reconciliation. Do not remove a rule, fabricate a green status or fall back to Actions. SDD owns planning, evidence and delivery semantics. Skills consume those contracts. The Python adapter owns explicit execution and pure validators own comparisons.

For an active private project with a CI-bound Design, inventory its workflows, required status contexts and pinned provider. Present a reviewed diff including exact release, reference environment, required suites, workflow composition and the prior version/configuration for rollback. Preserve the previous approval quote, revision, digest and CI run references. If only check execution changes, reopen Design, supersede Tasks, approve the revised Design, then revise and approve Tasks. If the requirements themselves promise CI, reopen Proposal/Requirements first. Rerun checks bound to the changed plan or inputs and the full candidate run against current H/T. A prior CI pass remains associated with its original plan. Rollback restores the earlier pin and reviewed configuration together and reassesses readiness under that contract. Document these steps in the technical validation guide and the maintained bootstrap, maintenance, validation and GitHub delivery guides in English, Portuguese and Spanish.

## Alternatives and validation boundaries

ADR-0024 explains the choice of visibility-driven composition and an external final report, including the costs of replay and alternatives considered. Impact items 2, 6 and 8 intentionally replace mandatory CI for private automated work. CHECK-002 and CHECK-003 exercise equivalent full local coverage and reject targeted/incomplete evidence. CHECK-004 retains independent evidence and archive obligations. Public hosted suites and source CI remain required. Structural tests and fixture event evaluation provide local observations. For the supervised part of CHECK-005 use fresh synthetic bootstrap and maintenance sessions, one initial attempt each, capped at 15 minutes per session. Retain all attempts, generated files, prompts and available observations with synthetic data only. An independent reviewer inspects generated workflows and replays the commands. Runtime or observation gaps remain unverified.

Actual scheduling is verified separately using observed events and jobs, including pagination and attempt records where applicable. See the [GitHub workflow runs API](https://docs.github.com/en/rest/actions/workflow-runs). No fixture or missing access counts as an observed remote pass.

## Planning review

The developer approved Design R1 and ADR-0024 together in the issue #73 Codex chat and authorized preparation of Tasks.
