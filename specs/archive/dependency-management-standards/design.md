---
sdd_version: 3
change: dependency-management-standards
requirements: [REQ-001, REQ-002, REQ-004, REQ-005]
adrs: [docs/decisions/0028-dependency-validation.md]
validation:
  - id: CHECK-001
    description: Exercise policy discovery, resolution failures, advisory comparison and full validation integration.
    requirements: [REQ-001, REQ-002, REQ-004, REQ-005]
    required: true
    method:
      kind: automated
      procedure: >-
        Run ./scripts/validate/run.sh --quality-base origin/main against a fetched trusted target with prepared
        Python 3.11 tooling and current advisory access. Require the full package run, including the new
        deterministic dependency tests, quality, localization, SDD and existing execution suites to pass.
        Check the offline cases below with synthetic observations, seeded failures and exit codes.
        Record the actual target, inputs, observation time and suite counts. A fixture pass cannot replace a current scan.
    inputs:
      include: [AGENTS.md, VERSION, CHANGELOG.md, README.md, README.pt.md, README.es.md, plugin.json, .agents, .claude-plugin, .codex-plugin, .github, requirements-validation.in, requirements-validation.txt, ruff.toml, agents, skills, standards, schemas, project-templates, scripts, validators, tests, sdd, specs, docs/architecture, docs/decisions, docs/user-docs, docs/guides, resources]
      exclude: []
    outputs: [docs/validation/dependency-management-standards]
    execution: local
  - id: CHECK-002
    description: Replay real Python resolution, adoption, recovery and optional update generation.
    requirements: [REQ-001, REQ-002, REQ-004, REQ-005]
    required: true
    method:
      kind: automated
      procedure: >-
        Run the proposed python tests/execution/check_dependency_adoption.py --base origin/main from a clean
        reviewed provider. Compare two fresh installations per reference target, exercise the consumer wrapper,
        run a scheduled proposal twice with a fixed wheel source and advisory data, and restore the prior consumer.
        Require graph and hash equality, an idempotent grouped proposal, isolated breaking changes, actionable
        conflict and security outcomes, no remote writes and byte-identical rollback. Repeat on Linux and macOS.
    inputs:
      include: [VERSION, .github, requirements-validation.in, requirements-validation.txt, ruff.toml, standards, schemas, project-templates, scripts, validators, tests, sdd, docs/guides, docs/user-docs]
      exclude: []
    outputs: [docs/validation/dependency-management-standards]
    execution: local
  - id: CHECK-003
    description: Verify the real advisory integration and review evidence boundaries.
    requirements: [REQ-001, REQ-004, REQ-005]
    required: true
    method:
      kind: manual
      reason: Fixtures cannot establish current service access, response coverage or appropriate handling of restricted evidence.
      procedure: >-
        From the trusted reference environment run the proposed python scripts/dependencies/check.py --root .
        --base origin/main on the Harness and on the public-package example. Reconcile a reviewed known
        affected version and a fixed version against the same live source using the procedure below.
        Require a current complete observation, correct classification and redacted output. Inspect restricted
        detail and the permitted recipients. Verify that no remote write or monitoring claim occurs.
    inputs:
      include: [VERSION, .github, requirements-validation.in, requirements-validation.txt, scripts, validators, schemas, tests, project-templates, standards, docs/guides, docs/user-docs]
      exclude: []
    outputs: [docs/validation/dependency-management-standards]
    execution: local
  - id: CHECK-004
    description: Review policy scope, developer workflow, compatibility, publication limits and translated guidance.
    requirements: [REQ-001, REQ-002, REQ-004, REQ-005]
    required: true
    method:
      kind: review
      reason: Automated checks cannot judge equivalent instructions, policy authority, license clearance or operational usability.
      procedure: >-
        Follow the adoption, update, failure, monitoring and rollback examples below in English, Portuguese
        and Spanish with the reference project. Compare observed outcomes, links and recovery with CHECK-002.
        Review the Standard, architecture, ADR, guides, Unreleased entry and distribution cases against the
        existing contracts. Require one ordinary validation path, no extra sign-off, explicit limits and no
        inference of licensing approval, effective monitoring or publication from local success.
    inputs:
      include: [VERSION, CHANGELOG.md, README.md, README.pt.md, README.es.md, requirements-validation.in, requirements-validation.txt, standards, .github, docs/architecture, docs/decisions, docs/guides, docs/user-docs, project-templates, scripts, validators, schemas, tests]
      exclude: []
    outputs: [docs/validation/dependency-management-standards]
    execution: local
coverage:
  - {scenario: {requirement: REQ-001, scenario: 1}, applicability: required, checks: [CHECK-001]}
  - {scenario: {requirement: REQ-001, scenario: 2}, applicability: required, checks: [CHECK-001, CHECK-002]}
  - {scenario: {requirement: REQ-001, scenario: 3}, applicability: required, checks: [CHECK-001, CHECK-002]}
  - {scenario: {requirement: REQ-001, scenario: 4}, applicability: required, checks: [CHECK-001, CHECK-004]}
  - {scenario: {requirement: REQ-002, scenario: 1}, applicability: required, checks: [CHECK-002]}
  - {scenario: {requirement: REQ-002, scenario: 2}, applicability: required, checks: [CHECK-001, CHECK-002]}
  - {scenario: {requirement: REQ-002, scenario: 3}, applicability: required, checks: [CHECK-001, CHECK-004]}
  - {scenario: {requirement: REQ-002, scenario: 4}, applicability: required, checks: [CHECK-002, CHECK-004]}
  - {scenario: {requirement: REQ-004, scenario: 1}, applicability: required, checks: [CHECK-001, CHECK-003]}
  - {scenario: {requirement: REQ-004, scenario: 2}, applicability: required, checks: [CHECK-001, CHECK-003]}
  - {scenario: {requirement: REQ-004, scenario: 3}, applicability: required, checks: [CHECK-001, CHECK-003]}
  - {scenario: {requirement: REQ-004, scenario: 4}, applicability: required, checks: [CHECK-001, CHECK-004]}
  - {scenario: {requirement: REQ-004, scenario: 5}, applicability: required, checks: [CHECK-001, CHECK-003, CHECK-004]}
  - {scenario: {requirement: REQ-005, scenario: 1}, applicability: required, checks: [CHECK-001, CHECK-002]}
  - {scenario: {requirement: REQ-005, scenario: 2}, applicability: required, checks: [CHECK-002, CHECK-004]}
  - {scenario: {requirement: REQ-005, scenario: 3}, applicability: required, checks: [CHECK-001, CHECK-002]}
regression:
  - obligation: {impact: 1, scenario: 2}
    checks: [CHECK-001]
    rationale: Verify the base manifest with a clean exact provider and the expanded lock.
  - obligation: {impact: 1, scenario: 3}
    checks: [CHECK-001]
    rationale: Check all profiles and criticalities, empty technology lists and overlapping Python and FastAPI selections.
  - obligation: {impact: 1, scenario: 5}
    checks: [CHECK-001]
    rationale: Reject dirty providers, invalid pins, paths, versions and digests before project execution.
  - obligation: {impact: 2, scenario: 0}
    checks: [CHECK-002]
    rationale: Reproduce the complete Python build from native reviewed inputs.
  - obligation: {impact: 3, scenario: 0}
    checks: [CHECK-001, CHECK-004]
    rationale: Retain library ranges, tested compatibility and existing migration decisions.
  - obligation: {impact: 4, scenario: 0}
    checks: [CHECK-001, CHECK-003]
    rationale: Verify source restrictions, provenance, least privilege and safe disclosure.
  - obligation: {impact: 5, scenario: 1}
    checks: [CHECK-004]
    rationale: Reconcile versions and dependencies with the separate component rights and notices review.
  - obligation: {impact: 5, scenario: 2}
    checks: [CHECK-004]
    rationale: Defer distribution when grants, compatibility, evidence or authority are unresolved even with a clean scan.
  - obligation: {impact: 6, scenario: 1}
    checks: [CHECK-001]
    rationale: Seed a failing maintained regression alongside a passing dependency check and require both outcomes.
  - obligation: {impact: 6, scenario: 2}
    checks: [CHECK-001]
    rationale: Targeted success remains partial and cannot replace full validation.
  - obligation: {impact: 6, scenario: 3}
    checks: [CHECK-001]
    rationale: Preserve interrupted attempts and reject timeouts, nonzero exits and empty test suites.
  - obligation: {impact: 6, scenario: 4}
    checks: [CHECK-001]
    rationale: Keep inspect and SDD validation free of command execution and network requests.
  - obligation: {impact: 7, scenario: 1}
    checks: [CHECK-001, CHECK-002]
    rationale: Private composition and push or PR event tests must schedule zero project validation jobs.
  - obligation: {impact: 7, scenario: 2}
    checks: [CHECK-001]
    rationale: Ensure public reference PR and push triggers avoid duplicate full runs for a single reviewed input.
  - obligation: {impact: 7, scenario: 3}
    checks: [CHECK-002, CHECK-004]
    rationale: Identify legacy Actions conflicts and unresolved statuses while retaining custom checks and rollback.
  - obligation: {impact: 8, scenario: 1}
    checks: [CHECK-004]
    rationale: Exercise documented prerequisites, first use, results, limitations and recovery for each audience.
  - obligation: {impact: 8, scenario: 2}
    checks: [CHECK-002, CHECK-004]
    rationale: Compare examples in all supported languages with observed runs and record unavailable verification.
review:
  revision: 1
  state: approved
  blockers: []
  upstream:
    proposal: 722af72a5e8aed296aa81263a514f10babf0a93e1ffa416d7ed0f364d8c1e242
  approval:
    source: "Developer reply in the issue #31 Codex conversation after presentation of Design R1 and ADR-0028"
    quote: "Aprovo o Design técnico R1 e a ADR-0028 da Issue #31. Avance para as Tasks."
    revision: 1
    digest: 9a80fc6f9b4f559b1c17464f0aa033381b81fba5a96a3c9fae17f17c0dfb74e7
---

# Design

## Current state

[Issue #31](https://github.com/versat-labs/versat-ai-harness/issues/31) uses the approved [R2 requirements](requirements.md). The design baseline is Harness 0.7.0 at `810dde7`. The [index](../../../standards/index.yaml) resolves core, profile, technologies and criticality. Apply the resolved Security, Testing, Coding, Git, Documentation, Language, Licensing and Publication, and Contribution rules, plus applicable profile and technology guidance. Keep the security and agent policies selected across profiles. Preserve the independent database migration entry already added to main by PR #83 when integrating.

The provider verifies Standards files. The private pre-PR command checks reference lock digests. Neither constructs the package graph. The Harness currently installs three direct pins from `requirements-validation.txt`. Its previous transitive versions cannot be inferred from that file.

## Proposed design

[ADR-0028](../../../docs/decisions/0028-dependency-validation.md) separates native execution, observations and decisions. Everything below describes proposed behavior unless explicitly marked existing.

For an ordinary update the developer changes native package inputs, regenerates the lock with the existing manager and runs the existing full validation command. It prints a short outcome and recovery action alongside the usual results. No second inventory, mandatory bot, new PR field or extra sign-off is involved.

| Responsibility | Proposed location | Contract |
| --- | --- | --- |
| Common policy | `standards/core/dependencies.md` through `core.always` | Conditional obligations, risk treatment and evidence limits. Technology files can refine resolution. |
| Collection | `scripts/dependencies/check.py` and Python adapter | Resolve the trusted base, inspect both sets of native files, run controlled tools and collect advisories. No working tree writes. |
| Decision | `validators/dependencies/` | Pure evaluation of normalized inputs, scope coverage, risk, exceptions and freshness. No subprocesses or network. |
| Delivery | Existing package command, consumer wrapper and pre-PR adapter | Aggregate mandatory results and retain independent failures. Keep SDD inspection read-only. |
| Maintenance | Optional example in `project-templates/artifacts/validation/dependencies/` | Generate a local proposal separately from read-only validation. |

### REQ-001 — Discovery and execution

Enumerate repository-relative tracked files at the trusted target and candidate, including staged additions and current tracked edits locally. Check nonignored untracked manifest candidates locally and direct the developer to stage them before claiming complete coverage. Reject traversal, symlinks and case collisions. Never descend into Git internals, the installed provider checkout or generated run directories. Ignore fixtures only through reviewed, narrowly scoped exclusions. A project cannot suppress an existing root through an exclusion added by its own PR.

Recognize `requirements.in` and `requirements-<name>.in` paired by stem with `.txt` in any project directory. Also detect standalone requirements files, dependency-bearing `pyproject.toml`, npm, NuGet, Maven and Dart manifests and orphan locks. Dispatch an existing reviewed equivalent native check where configured. Otherwise identify the uncovered path as unverified. Only ambiguous ownership or overlapping inputs need a reviewed path binding. A tool-only Python configuration declares no package set. No packages on either side means no package tooling, configuration or monitor is needed. A deleted set still participates in the comparison. Discovery cannot prove absence of arbitrary unrecognized formats.

Use the existing `--quality-base` for a local comparison and the validated GitHub event base for CI. Check PR merge inputs against the event target, following `validators/quality/validate.py`. Keep the private target tip distinct from the merge base used by quality checks. Resolve complete Git IDs before reading files. Reject missing objects, changed targets and incomplete history. A local self-comparison is diagnostic only. Hash selected paths and contents before and after evaluation and reject mutations.

- **Harness.** Add one full dependency assessment to `scripts/validate/run.sh` locally. In `.github/workflows/validate.yml`, run the same assessment once per PR or default-branch push in the existing validation workflow. Keep structural tests offline after setup, preserve the archive guard and existing quality and localization jobs. Branch feedback cannot claim final readiness.
- **Consumers.** Compose the integration over the existing Python validation assets. After exact provider verification, the full wrapper runs the same check alongside quality and the complete required suites. Preserve the existing public PR event selection and default-branch coverage. Internal projects retain their execution contract. Targeted runs and inspection never establish full readiness.
- **Private projects.** Use `scripts/testing/pre_pr.py` on the reviewed local reference environment only. Bind the check to observed head, target tip and reference locks, then recheck refs and input digests. No Actions fallback. Validate independent service evidence separately and leave readiness pending on conflicts.

### REQ-002 — Reproducible Python resolution

Move the three direct tools to `requirements-validation.in`. Keep `requirements-validation.txt` as the installation entry point, generated with all active transitive pins and SHA-256 hashes. Apply the same pattern to a representative consumer. Support CPython 3.11 on Linux and macOS for the initial reference. Evaluate environment markers per target. Include compatible wheel hashes across supported platforms and reject an uncovered target. Library distribution metadata keeps its supported ranges.

Use a pinned [uv compiler](https://docs.astral.sh/uv/pip/compile/) during explicit regeneration only. Record exact tool versions and trusted artifact origins during implementation. Routine verification uses prepared Python tooling, a trusted wheel source and [pip hash checking](https://pip.pypa.io/en/stable/topics/secure-installs/). Permit normalized names, version constraints, supported markers and hashes. Reject source builds, editable installs, embedded index directives, direct URLs and nested includes in this bounded adapter. Unsupported valid syntax requires equivalent native coverage. Do not execute project build hooks.

1. Check the source policy and parse the direct requirements and hash-locked file as data. Validate their relationship for the selected target. In a disposable directory use a sanitized pip environment and only approved wheels. Use `--no-index --find-links` with a prepared trusted wheelhouse for offline replay. Verify wheel origin and hash against the approved source during preparation.
2. Run `python -m pip install --dry-run --ignore-installed --only-binary=:all: --require-hashes --report <temporary-file> -r <validated-lock>` with the approved source restrictions. Read the [installation report](https://pip.pypa.io/en/stable/reference/installation-report/) and build edges from applicable wheel metadata using pinned Python packaging utilities. Check active direct constraints, marker and extras propagation, transitive constraints, reachability, versions, hashes and source identity. Reject missing or surplus active packages and conflicting pins. Never treat successful resolution of the lock alone as proof of manifest agreement.
3. Keep one graph per root and target. Retain a deterministic path to each finding, terminating on visited nodes. A changed supported public contract still runs its existing compatibility suite. Native cycle diagnostics remain recommended. Reference tests alone repeat clean installation to prove reproducibility.

When adopting from the current direct-only Harness file, capture a trusted resolution of the unchanged base in the reviewed reference environment before migration. Bind its artifact identities and dependency edges to the base commit, manifest digest, target and source. Use an independently retained installation record where available. A reconstruction describes the observed resolution at adoption only. If the base cannot be established, report unverified and restore the inputs or recover trusted evidence. Do not assume an empty graph or copy the candidate as its own baseline.

### REQ-004 — One observation for both revisions

The reference source is the [GitHub global advisories API](https://docs.github.com/en/rest/security-advisories/global-advisories). For packages authorized for public lookup, collect active reviewed advisories for the `pip` ecosystem using the exact package and version filter. This covers reviewed vulnerabilities. Malware detection, unpublished findings and unreviewed advisories are outside the reference feed's coverage. Retain any stricter project sources.

Query each distinct name and version in the union once per observation, including unchanged packages. Follow validated same-origin pagination. Record explicit empty responses, source, UTC observation window, covered keys, response digest and advisory IDs. Share the result for matching keys across both graphs. Never compare two unrelated scans. The API is a live observation without snapshot isolation. Reject conflicting records, truncated pagination, timeouts and rate limits as incomplete. Bound collection to five minutes, with per-request timeouts, response size limits and no silent retries.

Reuse a complete observation for at most **24 hours** from the oldest successful lookup, subject to stricter project limits. Require the same source, policy, target and covered version set. Invalidate on known advisory changes. Keep the cache in trusted storage outside project inputs. Never restore an untrusted PR cache into a trusted run. Refresh expired or incomplete data. Future timestamps, failed required refreshes and unavailable evidence are unverified. This limit is a proposed operational default for review.

Normalize the feed's low, medium, high and critical levels to low, moderate, high and critical. Unknown or contradictory severity requires review and prevents a verified pass. Match by advisory ID, ecosystem, normalized package name, resolved version, approved source, relative package root and build target. A different version or a new affected scope counts as introduced. A changed parent path alone within the same scope preserves the finding. Retain a path for diagnosis.

| Observation | Result in the existing workflow |
| --- | --- |
| No previous managed graph, confirmed by trusted history | Assess all candidate packages as introduced. |
| Available update alone, low or moderate finding | Show the update or follow-up in existing output. Preserve stricter project decisions. |
| Exact finding present on both sides | Show inherited risk and mitigation to the responsible team. Retain existing blocks. |
| New high or critical finding | Fail by default, even if a fix is unavailable. Show the dependency path, advisory and first applicable fix or mitigation when known. |
| Exception allowed by existing policy | Apply only a trusted decision with matching scope, authorized issuer, rationale, mitigation and future expiry. Recheck at delivery. Keep the finding visible. |
| Missing required graph, stale or invalid evidence | Mark unverified with recovery. Never downgrade an independent failure. |

By default no exception source is enabled. Existing organizational controls may provide a read-only decision via a trusted adapter. The trusted provider verifies origin and authority separately from shape validation. PR-supplied waivers, environment toggles and self-asserted approval fields confer no authority. An absent, expired or invalid exception leaves the original block intact. A waiver cannot cure an incomplete scan.

### REQ-005 — Optional maintenance

Provide a runnable `propose.py` example and a weekly scheduler example in the optional asset directory. Run from a trusted checkout using a separately provisioned, pinned uv executable. A team can instead use its existing service. Do not install or activate a scheduler during bootstrap.

The example reads the same native inputs, identifies newer versions from the approved source, prioritizes security fixes and uses a disposable copy for generation. Group compatible patch and minor updates within one package set, separate major and uncertain pre-1.0 upgrades, and respect project ranges. Update a direct pin only in the proposed change. Use targeted compilation with hashes to refresh transitive pins. Reject unrelated changes, including provider references. Show conflicting constraints instead of emitting a broken group. Repeat runs on identical inputs produce the same proposed diff or no change.

Return a local patch for review and the normal validation outcome for the candidate. Never merge, push, publish or deploy. A new proposal goes through the ordinary PR process. A scheduler may only run where that project's validation is authorized. Disabling the schedule leaves the required checks in place. During setup, maintenance or audit, report configured, disabled or unverified. Only an observed successful run for the current configuration within its expected interval establishes active monitoring. No monitor-status assertion is required in daily PRs.

## Boundaries and contracts

The proposed adapter returns exit 0 for complete acceptable results or verified absence of applicable inputs, 1 for violations, and 2 for unavailable verification. Record all applicable causes, with failure taking precedence over unverified in the aggregate. A missing mandatory check cannot pass. Preserve prior attempts and run independent suites even on a dependency failure when safe. The existing wrapper may aggregate both nonzero outcomes into overall failure while retaining the cause.

Use the current attempt directory and command summary. Extend the existing private change and release candidate schemas with a bounded `dependencies` member for managed projects. Include outcome, base and candidate graph digests, input digest, target, policy and source identifiers, observation digest, coverage counts, observed time and earliest expiry including any exception. Bind discovered manifests, locks and source configuration to the input scope. Recompute discovery and binding during verification in `validators/testing/candidate.py`. Require the member for managed projects, reject omission, mismatched inputs, stale observations and unresolved results. Keep the current report shape for projects with no package sets. Apply the change to both report variants at exact provider adoption. An older verifier cannot certify the new contract.

Do not add an SDD schema, new report file, Skill or execution permission. The reference uses the existing provider and validation configuration, preserving custom suites. Include the adapter and policy in provider source snapshots and the affected package inputs in suite scopes. Generated caches and evidence stay outside those inputs.

## Data, security and permissions

- Load source restrictions, provider identity and exception authority from trusted configuration. A candidate may propose changes for review but cannot grant itself access. Run bounded argv commands without shell interpolation or project-selected executables. Reject unsafe paths, untrusted redirects and malformed records.
- Use prepared tooling and trusted setup before processing candidate files. Never run candidate installers with privileged credentials. Public lookups are permitted only for authorized public coordinates. For private names use a permitted internal mirror or equivalent local feed. Without one, report unverified before making any public request.
- Keep raw graphs, URLs with private identifiers, credentials and response payloads out of shared summaries. Authorized users can inspect the package path, advisory reference, available fix and restricted attempt details locally. Do not export raw evidence to public logs. Require existing independent license, security and release review.

## Operations and observability

Show the affected check, outcome, coverage, observation age and next action. Restore missing tools or trusted history, refresh expired data, or regenerate the native lock explicitly and rerun the full command. Preserve errors across retries. Distinguish unavailable infrastructure from a version conflict. The validator never edits the inputs to make a check pass.

## Migration, rollout and rollback

1. Integrate with current main before implementation. Preserve ADR-0027 and its index entry. Add ADR-0028 to the decision index once accepted. Update the architecture overview, validation assets, technical guide and Unreleased note with implementation.
2. Establish the trusted pre-change resolution, then migrate the Harness and synthetic Python consumer. Validate package coverage, feed access and failure cases before requiring checks. Verify both supported reference targets. Keep old releases and locks unchanged.
3. Consumers explicitly adopt a release containing the change with its exact version and commit. Recompute the Standards lock, merge existing validation and source settings, retain custom suites, and verify visibility before replacing any workflow. Do not activate monitoring implicitly.
4. To roll back, restore the previous reviewed provider, Standards lock, package inputs, environment, wrapper and matching report verifier together. Disable any separately adopted scheduler through its normal controls. Recheck required protections and unresolved risk. A rollback cannot erase previous observations or waive stronger controls.

## Alternatives considered

Native tools preserve ecosystem semantics. A universal resolver would duplicate them. A second mandatory hosted service would conflict with local-only projects. A full rescan per revision would let advisory changes distort attribution. The current design trades a bounded cache and a trusted target for consistent comparison. See ADR-0028 for the decision and its costs.

## Validation plan

All four checks are required local evidence for this change. The existing public workflow still runs its required CI jobs on the reviewed revision. Observe those results separately before merge. No pre-merge local check attests to remote enforcement. Store only sanitized observations under `docs/validation/dependency-management-standards/`. Record the exact provider, target, reference environment, tools and external observation identity. Keep temporary environments, wheels, raw attempts and caches outside the checkout. Rerun affected checks after relevant input or advisory changes.

**CHECK-001 — Maintained suites.** Extend existing `tests/execution/test_consumer.py`, `test_ci.py`, `test_runner.py` and `test_private_candidate.py` and add proposed `tests/validators/test_dependencies.py` and `tests/execution/test_dependencies.py` under current discovery. Keep deterministic tests offline with a fixed clock, temporary Git repositories, local wheels and synthetic advisory responses.

- Verify exact path selection, duplicates and invalid locks across the profile matrix. Exercise no inputs, nested and multiple package sets, source restrictions, orphan locks, unsafe paths, unsupported formats and inspection with a sentinel executable that must never run.
- Inject constraint drift, extra pins, missing wheels, tampered hashes, transitive conflicts and a failing compatibility test alongside a passing dependency result. Verify read-only behavior and all required suite outcomes. Test empty suites, targeted runs, interruption, retries and refusal of partial results.
- Exercise direct and transitive findings, a new root, changed version, unchanged inherited risk, absent fix, unknown severity, missing baseline, confirmed empty base, stricter blocks, trusted and forged exceptions and expiry at the boundary. Test complete pagination, empty pages, stale data at and beyond 24 hours, changed inputs, redaction and zero outbound requests for unauthorized names.
- Exercise both private candidate variants with changed refs, omitted fields, stale evidence and custom checks. Check public workflow event selection, required results on a seeded failure and zero private validation jobs. Confirm inspection, SDD and disabled monitoring never invoke the update example.

**CHECK-002 — Rehearsal.** Use disposable projects with a clean pinned provider and prepared wheels. On each target compare two isolated installations of the Harness tools and consumer, including normalized versions, source identities, hashes and transitive edges. Change one direct pin, induce a conflict, restore consistency and rerun the ordinary wrapper. Confirm a library retains supported public ranges. Exercise grouped, major, security and unsatisfiable proposals twice with a fixed source. Confirm the protected checkout and provider pin remain unchanged. Rehearse public and private adoption, including a conflicting legacy Actions configuration, unresolved status and retained custom checks. Compare rollback bytes with the saved starting state.

**CHECK-003 — Current observations.** Use only public test coordinates approved for lookup. Select a published reviewed advisory with a known affected version and a fixed version from the same source. Use their metadata without installing the affected package. Verify the advisory ID, severity, affected version, path and remediation in restricted results. Compare fixed-to-affected, affected-to-affected and affected-to-fixed graphs using the same observation. Require the corresponding introduced, inherited and resolved dispositions. Use a high or critical case to verify the block. Check timestamps, coverage and redaction. A missing live service leaves this check unverified.

**CHECK-004 — Human review.** Follow the existing validation and maintenance guides in EN, PT and ES through setup, successful update, diagnostic, correction, optional monitor configuration and rollback. Check examples against actual CHECK-002 output. Verify discoverability, publication limits, exact adoption, no new owner form or sign-off and no duplicate policy in Skills. Review a library contract change and a routine patch separately. Reconcile the actual direct and transitive component versions with rights, grants, assets, copied code, notices and distribution scope. A synthetic missing grant, incompatible term, sensitive component or absent reviewer must defer publication with an owner and next step. Record pending external publication and operation separately.

## Planning review

The developer approved Design R1 and ADR-0028 together against Proposal and Requirements R2 and authorized Tasks planning. The reviewed ADR file had SHA-256 `fe9ff0d30a63c4023059a1cdf848584175a4e71bff4d105087325965a8ec78e8` before the acceptance record was added.
