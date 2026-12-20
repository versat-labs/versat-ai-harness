# Project validation

Use this guide to adopt quality checks and explicit test execution in a consumer project. Run `./scripts/validate/run.sh --quality-base origin/main` to validate the Harness source itself. Consumer validation requires a reviewed provider revision containing the integration.

## Prerequisites and adoption

This provider expects project manifest v3 and Standards index v2. Resolve the distinct union of core, profile, declared technologies and criticality. The lock still uses version 1. If verification flags `project.domain` or a stale `domains/` entry, [review the previous rules and migrate](../user-docs/guides/project-maintenance.md#upgrade-to-project-schema-3) before retrying. The provider leaves both files untouched.

Use Python 3.11 on Linux or macOS and a virtual environment with the selected provider's `requirements-validation.txt` installed. Provision application dependencies separately. The executor never installs dependencies. Windows process cancellation is currently unverified and execution is rejected.

1. Select a reviewed exact Harness version and full Git commit containing this feature. Supply a clean local checkout at that commit; set `VERSAT_HARNESS_ROOT` to its absolute path. No fallback to `latest` occurs.
2. Keep the project's `.versat/project.yaml` and `.versat/standards.lock` consistent with that checkout. Resolve Standards through `standards/index.yaml`; record each selected path, version and SHA-256 digest. The wrapper checks identity schemas, index resolution, version, commit, clean provider state and Standard digests before execution. A Plugin installation without verifiable Git provenance is not sufficient for this wrapper.
3. Follow [template composition](../../project-templates/README.md), adding the optional [Python validation assets](../../project-templates/artifacts/validation/README.md) over the existing base/profile. Include hidden files. Review conflicts instead of overwriting existing wrappers, CI or configurations. Preserve custom framework commands by adding a report adapter when needed.
4. Configure `.versat/validation.yaml` with every required suite, maintained tests and actual source/configuration inputs. Add meaningful project tests. The reference assets deliberately contain no placeholder passing tests.
5. Inspect and run from the consumer root. Select the dependency environment's interpreter explicitly:

```bash
export VERSAT_HARNESS_ROOT=/absolute/path/to/reviewed-harness
export PYTHON=/absolute/path/to/validation-venv/bin/python
"$PYTHON" "$VERSAT_HARNESS_ROOT/scripts/testing/provider.py" --root .
"$PYTHON" "$VERSAT_HARNESS_ROOT/scripts/testing/run.py" inspect --root .
bash scripts/validate/run.sh --quality-base origin/main
```

`inspect` checks configuration and command prerequisites without executing project commands. A missing identity, mismatched pin or unavailable executable must be fixed before a usable consumer run. For Harness development fixtures only, invoking `scripts/testing/run.py` directly records the provider source digest without asserting a released clean installation. Do not describe those fixtures as a deployed consumer.

## Coding conventions and changelog

Review the [Coding and Changelog Standard](../../standards/core/coding.md) and the applicable technology Standard. Reviewers assess SOLID, clarity and note accuracy. Ruff checks lint and formatting for complete added, modified and renamed Python files using the pinned dependency and the project's `ruff.toml`. The command checks the tracked working tree, including staged additions and tracked edits without a commit. Stage new files before checking. Review any formatter exclusions with their rationale.

Local full validation needs an explicit comparison revision. Use a fetched `origin/main` for integration review or `HEAD` for edits relative to the current commit. Replace `origin/main` if your project uses a different base. For a quality-only diagnostic, use `bash "$VERSAT_HARNESS_ROOT/scripts/validate/quality.sh" --root . --base origin/main` with the same interpreter. For a missing Ruff or base error, install the pinned dependencies or fetch the required history and rerun. A format diagnostic identifies files to format and recheck. Neither check writes changes.

A change limited to a planning dossier under `specs/changes/` is exempt from an Unreleased entry. A change to application behavior under `src/` requires a new bullet under `## [Unreleased]` in `CHANGELOG.md`. Updating a prior release entry alone fails. The check reports its classification and any missing entry.

## Configuration

[The schema](../../schemas/validation.schema.yaml) is authoritative for version 1. The Python reference uses:

```yaml
schema_version: 1
required_suites: [unit]
suites:
  - id: unit
    kind: tests
    argv: ['{python}', '-m', unittest, discover, '-s', tests]
    cwd: .
    timeout_seconds: 300
    result: unittest
inputs:
  include: [.versat/validation.yaml, .versat/standards.lock, .versat/project.yaml, scripts, src, tests]
  exclude: []
```

Commands are argument arrays, executed without implicit shell expansion. Only whole arguments `{python}`, `{harness_root}` and `{report}` are substituted. Paths are project-relative, without traversal, symlinks or special files. Review the complete input scope, including imported helpers, fixtures and dependency lockfiles; the executor detects known command files outside the scope, but cannot discover every transitive dependency. Keep outputs outside reviewed inputs or explicitly exclude their stable directory. The default is `.versat/validation-runs/`.

`kind: tests` requires `unittest` or `json-v1`. A custom framework wrapper writes the fresh `{report}` file according to [the count schema](../../schemas/validation-result.schema.yaml): `schema_version`, `collected`, `executed`, `skipped`, `failed`, `errors`. Collected equals executed plus skipped; failures and errors count distinct executed cases. Empty/all-skipped discovery, malformed counts, assertions or a nonzero command exit fail. A passing exit alone is reserved for `kind: check`, `result: exit-code`, such as lint or a schema check. Reports are producer claims; review the adapter and assertions.

The executor inherits only basic process environment (PATH, locale and temporary-directory settings), plus explicit noncredential `environment` names. Credential-like names are rejected. It does not inject service credentials or provide general service orchestration. Do not place secrets in arguments or output; retained logs are capped, not secret-redacted. Configure application checks requiring other capabilities through a reviewed integration.

## Full, targeted and SDD runs

The full project wrapper runs the quality check and all `required_suites` independently. The JSON report describes the suites. Check the quality diagnostics and final wrapper exit status for the aggregate outcome. During development, `bash scripts/validate/run.sh --suite unit` is targeted even when it selects the only required suite. Targeted success never claims full readiness and cannot export SDD evidence. Independent required suites still execute after an assertion failure; cancellation stops the attempt. No automatic retries occur.

For an approved automated SDD v3 check with matching inputs, execution context and stable outputs:

```bash
bash scripts/validate/run.sh --quality-base origin/main --change example-change --check CHECK-001
```

The full attempt exports `sdd-result.json` containing the Tasks plan digest and one observed result. Review it before recording it in Tasks. The executor does not edit the dossier, approve plans, complete tasks, assess scenarios or resolve findings. A manual check cannot be exported as automated execution. CI uses `--execution ci` only for checks approved in that context.

Each attempt has a unique directory with `result.json`, per-suite bounded stdout/stderr, structured counts and, when eligible, the SDD fragment. The terminal reports its path. Exit codes are 0 pass, 1 failure, 2 unavailable/unverified. A `running` file without finalization is incomplete, never passing. A timeout/interruption terminates the process group. Configuration, provider or input changes during execution prevent fresh success and SDD export. Preserve failed attempts; an explicit rerun creates another directory.

Successful full validation means the quality check and configured suites passed. Assess new behavior, retained regressions, errors and boundaries against actual assertions. Add missing coverage; reuse adequate tests. A new happy-path test cannot replace retained checks. Apply the index-resolved Testing Standard for manual checks and reviewed retirement. See [SDD usage](../../sdd/README.md).

## CI and rollback

For a public consumer, adapt the separate public workflow overlay to existing project authentication and framework setup. Replace its explicit commit placeholder with the reviewed provider commit; do not add broad credentials or an unpinned fallback. CI runs the complete wrapper. Give the project checkout full Git history and pass the GitHub event file through `VERSAT_QUALITY_EVENT`. The base is the PR base for its merge revision, the previous tip for an existing branch push, or the merge base against the remote default branch for a new branch. A first single root commit on the default branch can use an empty-tree comparison. A multi-commit push checks its final revision. Missing history fails the quality check. The Harness keeps structural and archive checks scoped to PRs and main pushes. Check the remote ruleset before relying on required-check enforcement. The Harness source also has separate [supervised Skill evaluations](skill-evaluations.md).

Before adoption, retain the original wrapper, Ruff and suite configuration, CI and lockfile in the reviewable Git change. Roll back those files and the provider reference together; rerun the restored original suite. Do not delete maintained regressions or failed evidence to make adoption appear successful. Source changes alone neither publish a release nor migrate consumers.

## Documentation reporting

Open the PR's **Checks** tab, select the documentation report, and open its details to see the job summary. It identifies the tested Git revisions and checks for readable, nonempty English, Portuguese and Spanish Markdown files in changed guide sets. Its scope covers `docs/user-docs/`, the product reader overview, and the known legacy quickstart paths. The report also lists what reviewers need to judge, including navigation, factual accuracy, feature rationale, translation meaning and publication access.

To see the same output locally, commit the snapshot to compare and run the following from the target repository. Use an available base revision.

```sh
bash /path/to/exact-harness/scripts/validate/documentation.sh --root . --base origin/main
```

For optional GitHub adoption, review and copy the [workflow example](../../project-templates/artifacts/validation/documentation/.github/workflows/documentation-report.yml). Replace the placeholder with the reviewed full commit from `.versat/standards.lock`. The example verifies the provider and its selected Standards before comparing the consumer repository. Use a separately reviewed checkout integration if the provider requires private access. A fork run with unavailable access remains unverified. Return to the failed step and verify access, the pin and the comparison history before retrying.

Policy row failures remain advisory. An unavailable comparison or runner failure is visible in the optional check. A summary does not establish semantic compliance or satisfy the required suites. To roll back, remove the optional workflow or restore the reviewed prior integration and its matching lockfile. Use normal repository review for either change.

## Private pre-PR validation

Use the private path when the exact provider implements ADR-0024. Read `project.visibility` from the existing manifest. Compose the shared Python assets only. Confirm the intended GitHub repository actually reports private visibility before declaring the configuration ready. Leave internal repositories on their existing validation contract. Public consumers may compose the public overlay.

Use a clean Linux or macOS reference checkout. Install reviewed dependencies, including Python 3.11, the pinned Ruff version, Git and the authenticated read-only GitHub CLI. Set `PYTHON` and `VERSAT_HARNESS_ROOT` as above. In the existing suite configuration set `schema_version: 2` and add the following example, substituting the exact reviewed values from the reference machine. List relevant dependency locks and their SHA-256 values under `locks`. Retain the complete required suite list, its adapters and the inputs of each project command. The ordinary wrapper continues to accept existing v1 configurations.

```yaml
reference_environment:
  system: Darwin
  architecture: arm64
  python: '3.11.9'
  ruff: '0.14.14'
  locks: {}  # Add each applicable dependency lock and its reviewed digest.
```

Ignore `/.versat/validation-runs/` in the project. Keep this path out of version control and exclude it explicitly if a configured input directory contains it. Review credentials, ignored dependencies and tool setup before running project commands on the reference machine. The runner uses the permissions of the invoking user. A reviewer should inspect untrusted changes before executing them. Use only a credential-free GitHub remote URL and grant the trusted observation step read access to repository metadata, refs and PRs.

1. Run all checks in the approved local plan, supply the actual per-check results, assessments and independent evidence, and run ordinary selected delivery validation. Prepare the archive and commit the candidate, including that dossier.
2. Fetch the complete target history. From the clean archived candidate run `bash scripts/validate/run.sh --pre-pr --target origin/main --change example-change`. Replace the target and change ID as appropriate. The command reads the target tip from GitHub, runs required suites and compares quality against the unique merge base. On success it prints the candidate report path and its SHA-256. Keep raw logs and private diagnostics in local attempt storage. Share only the reviewed candidate JSON and its digest through a restricted attachment or approved artifact store. This leaves the tested head unchanged.
3. At review, check out the PR head and compare the transferred digest. Run `bash scripts/validate/run.sh --pre-pr --target origin/main --change example-change --pr 42 --candidate-report /path/to/candidate.json`. It reads current PR refs, checks the archive and verifies the supplied record. To reproduce execution, omit `--candidate-report` on a matching reference machine. Compare revisions, stable inputs, suite counts and outcomes across the two runs. Attempt IDs differ.
4. When either tip moves, fetch and run the entire command again. Restore a missing runtime, dependency lock, target history or reference machine before retrying. Unknown mergeability, failed checks, incomplete runs and missing required service evidence leave readiness pending. Keep independent evidence with the approved check. Review current refs and service results again immediately before merge.

### Migrate a private change already approved for CI

Suppose a private repository at its prior exact pin has Design R1 and Tasks R1 approved for a required CI unit suite. Maintenance inventories every workflow (including reusable callers, documentation reporting and self-hosted jobs), organization-required workflows, branch protections, check names, custom commands, the old pin and config. Review the proposed local wrapper, v2 reference environment and exact new provider as one diff. Retain accepted approval quotes/digests and the original CI run reference in review history. Record any conflicting service requirement for authorized reconciliation. Keep migration pending if the effective rules cannot be observed.

If Requirements promise the tested behavior only, reopen Design as R2, record the prior approval and supersede Tasks. Approve the local execution mapping, update Tasks against the new Design digest and obtain renewed approval. If Requirements promise CI by name, reopen Proposal/Requirements first and revisit Design and Tasks in order. Execute the affected checks under the current plan, then run the final archived candidate as above. The previous CI run remains evidence for its original revision. To roll back, restore the previous exact pin, wrapper, workflows and suite configuration together and reassess under the restored contract.

## Database migrations

For services subject to the [migration Standard](../../standards/core/database-migrations.md), verify an exact provider containing the [history check](../../validators/migrations/README.md). Regenerate the lock with the shared core path through review. Keep any applicable technology rules. For an engine outside the catalog use the existing valid technology list. A stateless project has no further setup.

1. Inventory each independently deployed service and store scope, including shared infrastructure. Record its owner and how to recognize and initialize its baseline. Verify existing installations against native history before registration. Preserve earlier records. For the first registration use `--adopt` directly with a trusted prior commit. Verify the committed baseline before switching to the recurring example below.
2. Adapt [orders.json](../../tests/fixtures/migrations/orders.json), commit the native inputs and recovery plan, and merge the [example suites](../../tests/fixtures/migrations/validation.yaml) into `.versat/validation.yaml`. Keep existing required suites, visibility settings and private v2 reference environment. Place the [example wrapper](../../tests/fixtures/migrations/check_orders.py) at `scripts/check_orders.py`. Repeat for each owned scope. Keep the provider outside the source tree or use the reviewed ignored provider checkout. Ignore generated validation output. Ensure the candidate is clean.
3. Supply real application tests under `rehearsals/` and include all test, tool, dependency, migration, inventory and recovery inputs in the reviewed scope. The [disposable examples](../../tests/execution/test_migration_rehearsal.py) illustrate a column and a nested field. Replace their test-only execution logic with your actual tool and isolated engine. Do not run deployment commands in project validation.
4. Set `BASE_OID` from trusted comparison metadata and `CANDIDATE_OID` to the exact checked-out candidate. Pass `ORDERS_CHANGED=yes` for a declared migration-dependent change, or `no` only after reviewing application changes independently of the history diff. Export these three nonsecret variables to the existing validation job or local reference session. Missing context stops the example. For private pre-PR runs use the verified merge base and head. For public PR merge candidates compare with the trusted target. Internal projects retain their existing procedure.

```sh
export BASE_OID CANDIDATE_OID ORDERS_CHANGED
"$PYTHON" "$VERSAT_HARNESS_ROOT/scripts/testing/provider.py" --root .
"$PYTHON" "$VERSAT_HARNESS_ROOT/scripts/testing/run.py" inspect --root .
```

Run the full wrapper in the appropriate [validation environment](#private-pre-pr-validation). The history check reports a structural decision in `orders-history/stdout.txt`. Check its service and both revisions against trusted inputs. Retain a complete comparison report separately if runner logs truncate. The rehearsal suite reports actual test counts. Keep the declared scope, comparison identities, provider, engine and tool versions with the result. Environment settings alone are outside the input digest. Verify each required scenario actually ran, including when a framework reports some skips. Preserve independent checks and restricted evidence. A targeted pass cannot promote a release.

### Operating the release

Repeat the comparison against the last approved service release and bind the rehearsal to the exact release inputs. Verify provenance and digests or an attested build mapping. Under exclusive access, recheck the physical target, authority, recognized baseline and the native record of applied IDs and digests. Verify completed work and automatically apply only the remaining ordered suffix. Persist each attempt before writing and verify postconditions before advancement. Stop if authority is lost. Hold dependent rollout on unknown or divergent state. Reacquire exclusion and inspect actual effects before retrying.

Keep the old address readable while both versions run. Reconcile old-only writes and changed or deleted records during bounded backfill. Verify application rollback with new writes. Retire dependent clients and rollback versions before any later removal. Check recovery rehearsal, release-specific authorization and reconciliation again at removal. Record stop limits, alert owner, recovery time and tolerable data loss in each recovery plan. Beyond the rollback boundary, correct forward or restore and replay intervening writes. Log safe attempt identifiers, outcomes and authorization references in restricted storage. Reverting the provider, lock and wrapper together restores the integration only. Preserve history and equivalent controls or suspend promotion.

## Managed dependencies

The [shared Standard](../../standards/core/dependencies.md) applies when the project manages packages. Verify an exact provider including [ADR-0028](../decisions/0028-dependency-validation.md), refresh the Standards lock and merge the updated wrapper with existing commands. Keep the previous combination for rollback. Projects with no managed inputs need no package inventory or monitor.

### Python setup

Use CPython 3.11 with the provider's hash-locked `requirements-validation.txt`. Prepare the interpreter and approved wheels separately. Keep application dependencies in their own environment. The reference compiler is uv 0.13.10. Only explicit regeneration edits the lock. For the Harness substitute `requirements-validation` for `requirements` in this example.

```sh
uv pip compile --no-config --no-header --no-annotate --generate-hashes --only-binary :all: --python-version 3.11.4 requirements.in -o requirements.txt
git add -- requirements.in requirements.txt
bash scripts/validate/run.sh --quality-base origin/main
```

Review sources and supported wheel hashes before installing. Add every native input and source configuration to the existing suite input scope. For private projects also include the reviewed lock digests in the reference environment and use the [local pre-PR path](#private-pre-pr-validation). The wrapper checks each pair named `requirements.in` or `requirements-<name>.in` with its adjacent `.txt`. It detects standalone locks and other known formats such as npm, Maven, NuGet and Dart. A detected unsupported input needs reviewed equivalent coverage. A new package set is introduced only when the trusted target confirms its absence. For first adoption from an existing unpaired manifest, establish the trusted baseline before switching. The Harness migration includes a separate [resolution](../../validators/dependencies/ff9a98f.pins) restricted to the original manifest at `ff9a98f`. It describes adoption, without claiming historical installations.

### Trust and recovery

Set `VERSAT_DEPENDENCY_POLICY` in the trusted launcher to an absolute, externally controlled JSON file outside the project. Use owner-only write access. For an example containing only public PyYAML, use `{"public":["pyyaml"]}`. Include the normalized names of all authorized direct and transitive public packages. Consumers start with no public lookup authorization. The Harness defaults to its reviewed validation tools. Keep the file and its provisioning outside candidate control. A project file, proposed workflow or submitted report cannot authenticate a decision.

Set `VERSAT_WHEELS` to a trusted absolute wheelhouse outside the checkout for local verification. Populate it from approved sources, including both revisions. Without it the reference resolves against PyPI. Use the Python adapter only for approved public packages. For private packages, custom formats or private mirrors configure the equivalent check below. The reference rejects embedded indexes, source builds, nested includes, editable installs and direct URLs.

The GitHub reviewed advisory query uses package metadata spellings alongside normalized names. It excludes unreviewed advisories and malware. To reuse complete responses set `VERSAT_ADVISORY_CACHE` to an owner-only directory outside the checkout. Never share writable caches across trust boundaries. Refresh on advisory changes with `VERSAT_REFRESH_ADVISORIES=1`. Incomplete pagination, rate limits, unknown severity, source errors or expiry at 24 hours prevent a current pass. Restore authorized access or refresh the trusted data and rerun. A missing trusted base requires complete Git history.

For an authorized local diagnosis run the following command. Keep detailed output restricted. Exit 0 means complete acceptable coverage or no managed inputs, 1 means a violation, and 2 means unverified. The full wrapper returns nonzero for either problem. Existing CI and private candidate controls still apply.

```sh
"$PYTHON" "$VERSAT_HARNESS_ROOT/scripts/dependencies/check.py" --root . --base origin/main --details
```

An optional `stricter` list names advisories that must always block. Exceptions are disabled by default. If organizational policy allows them, the trusted launcher can provision an `authority` object with an external absolute `path`, reviewed file `sha256` and allowed `issuers`. Verify decision authority independently before pinning the file. Each authorized JSON array entry supplies `authorized` set to true, `issuer`, `reason`, `mitigation`, UTC epoch `expires` and ordered `scope` values for advisory, pip, normalized name, version, source, manifest path and target. An invalid authority record cannot grant a pass. Do not let a PR replace the launcher, policy or approved hashes.

For an existing equivalent native check set `equivalent` to a trusted executable's absolute `path` and reviewed `sha256`. This adapter owns the entire comparison, including stricter controls and advisory coverage. It receives JSON on stdin with `base`, `previous` and `candidate` path-to-content maps and `target`. It runs outside the project with a clean environment. Return 1 for violations and 2 for unavailable evidence. For 0, return JSON with `result` equal to `pass`, `inputs` equal to the canonical request digest from `validators/dependencies/policy.py`, complete `paths`, integer `coverage` and `findings` counts, and UTC epoch `observed` and `expires`. Only use this route after reviewing the adapter's behavior against the Standard.

### Qualification and maintenance

Run the two-platform rehearsal on initial adoption of the mechanism and changes affecting platform compatibility. Use a Mac for macOS and existing native Linux or a local Linux Docker container, including on Windows hosts. No new VMs are required. Ordinary PRs run the normal checks once in the project's environment. For the dedicated rehearsal, supply the approved wheelhouse with both sets of Harness wheels plus PyYAML 6.0.1, jsonschema 4.22.0 and packaging 24.2, and place pinned uv on PATH. Run `python tests/execution/check_dependency_adoption.py --base origin/main`. Fixture advisories exercise behavior independently of live verification.

For optional updates, run the [proposal example](../../project-templates/artifacts/validation/dependencies/propose.py) in a clean trusted consumer with the provider, Python, policy and wheelhouse configured above. The wheelhouse supplies reviewed newer versions. Keep the output outside the checkout.

```sh
"$PYTHON" "$VERSAT_HARNESS_ROOT/project-templates/artifacts/validation/dependencies/propose.py" requirements.in --uv /absolute/path/to/uv > /private/path/update.patch
```

Review the selected group, patch and full command outcome together. A patch can still require a changelog entry or other review work. Regenerate for other supported wheel targets where needed. Only activate the weekly example in an authorized environment. Removing the scheduled invocation leaves mandatory validation intact.

## Owned infrastructure

Follow the [inventory and offline runner guide](../../validators/infrastructure/README.md). The full wrapper checks coverage against the comparison base, even when the candidate omits the suite. The private candidate path repeats discovery during identity verification. Recheck current operational facts independently before promotion. Recreate unavailable local prerequisites and rerun locally. A targeted suite cannot establish readiness.
