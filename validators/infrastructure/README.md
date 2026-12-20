# Terraform consumer validation

Use the exact provider selected by the consumer. Follow [ownership and stage](../../standards/core/infrastructure.md), the [Terraform Standard](../../standards/technologies/terraform.md) and [local candidate validation](../../docs/guides/project-validation.md). No Terraform installation is needed for a project consuming only externally owned APIs.

## Inventory and coverage

After confirming the stage in project v3, declare `terraform`, regenerate the Standards lock and merge [suite.yaml](../../project-templates/artifacts/validation/terraform/suite.yaml) into `.versat/validation.yaml` under `suites`. Append `terraform` to `required_suites`. Preserve independent checks. Add every source and lock directory, `.versat/infrastructure.yaml`, project manifest, Standards lock, owner review and runbook to included inputs and applicable SDD scopes. Do not include credentials or real state. Commit the reviewed inputs.

Use the [closed schema](../../schemas/infrastructure.schema.yaml). This development example uses the [MVP root](../../tests/fixtures/infrastructure/mvp). Replace observations with findings from the linked review. The validator checks declarations and coverage. Reviewers must verify authorship, evidence, actual services, overlapping accounts and inherited workflows independently.

```yaml
schema_version: 1
decision:
  owner: content
  review: specs/product/overview.md
  runbook: operations.md
  rationale: Synthetic site before launch
  stage: development
  use: none
  intended: none
  target: development
  commitments: []
  observations: {security: pass, testing: pass, ownership: pass, backup_review: pass}
  defer:
    availability: {reason: No users, trigger: Before first use}
    monitoring: {reason: No live service, trigger: Before first use}
    recovery: {reason: Rebuildable example, trigger: Before durable content}
    rollout: {reason: Single developer, trigger: Before first use}
roots:
  - owner: content
    path: infra/mvp
    scope: content/dev
    target: development
    capabilities: [cms, list]
    cli: 1.14.5
    integrity: 288cee1f5cc6d6c189c523427976f753e526b69ea2dfc016bd1de8a9fa8e2ad3
    drift_days: 7
modules: []
fixtures: []
retirements: []
```

Use a single reviewed destination per inventory. Bind prior owner, path, scope and review in `retirements` for transfers or removal. Keep the inventory as an audit record. Classify every Terraform directory separately. Scope and canonical paths cannot overlap. A fixture classification grants no deployment authority. For modules vendor only reviewed local expressions and outputs, with revision `local` or a full upstream commit and separate review of source provenance. Hash the sorted sequence of UTF-8 filenames, each followed by NUL and the binary SHA-256 of that file, using SHA-256. The adapter accepts only local references to that content. Unsupported resources, direct remote downloads, aliases, overrides, real providers, arbitrary executable hooks and incomplete mocks must be removed or separately reviewed before expanding the adapter.

For a live service update the manifest and decision together, describe actual and intended use, set the real target and supply findings for all applicable controls. Production includes an internal MVP. Recheck standby, restore, access, observability and rollback on commitment or destination changes. Report failed controls separately from unverified ones. Verify shutdown, retention and disposal before accepting retirement.

## Prepared reference machine

Use Python 3.11 and the provider's reviewed validation dependencies. Provision the following outside the consumer in a trusted, read-only directory identified by `VERSAT_TERRAFORM_TOOLS`. Verify each upstream release and license, review advisories and retain the artifact hashes before running untrusted inputs. Use a dedicated local Docker engine with the pinned Linux arm64 [image and binary digests](../../scripts/infrastructure/native.py). No remote context or implicit pulls. Prepare these inputs in a separate authorized acquisition step.

- Extract the Linux arm64 Terraform 1.14.5 and TFLint 0.60.0 binaries into `bin/`. ZIP SHA-256 values are `7dbd03721e8f933ba0426fc292d7a6549a61c0cb1c7c821729f6982c7bce4b05` and `8f01d273e58f44f6ed10e198fa1f5d0a8080b01869de64658528275e943ef47a`. Use only built-in lint rules.
- Stage the reviewed Python wheels for python-hcl2 7.3.1, lark 1.2.2, regex 2026.12.19, python-dateutil 2.9.0.post0 and six 1.17.0 under `hcl/` using an offline installer and the host platform. Keep the tool environment outside project control.
- Place the original provider ZIP files under `mirror/registry.terraform.io/<namespace>/<provider>/terraform-provider-<provider>_<version>_linux_arm64.zip`. Compare the [catalog](../../scripts/infrastructure/providers.json) with the reviewed upstream checksums and each committed lock. The ZIP and extracted package hashes cover different representations. The prepared mirror is the only installation source.

Run `python tests/execution/check_terraform_reference.py` from the provider or `bash scripts/validate/run.sh --quality-base origin/main` from a configured consumer with the verified provider exported as `VERSAT_HARNESS_ROOT`. Expect both development and production fixtures to pass and each defective copy to fail. Each root must pass format, backend-free read-only init, validate, lint and explicit counted mock plans. The adapter exits 1 for violations and 2 when prerequisites cannot be established. Restore missing pins, tools, comparison history or evidence and repeat the full run locally. Inspect the restricted attempt directory. Share only root ordinals, rule categories and counts. A targeted suite never grants readiness.

The native containers receive only selected inputs and tools, ephemeral working storage, no credentials, no live backend and no network. Keep the host, Python dependencies and Docker control socket trusted. Review project commands independently before executing any candidate. See the [capability worksheet and recovery guide](../../tests/fixtures/infrastructure/README.md) for service gaps and operator prerequisites.

## Consumer execution boundary

The consumer compares scheduled and pre-change drift, quarantines concurrent writers and reconciles emergency edits before accepting any plan. Under exclusive access compare the authorized saved plan digest, repository, revision, account, workspace, inputs, provider and module locks, state lineage, serial and reviewer against fresh observations. Protect the saved plan and raw JSON like state. Use `python scripts/infrastructure/review.py` with a restricted sanitized JSON object on stdin containing `approved` and `observed` as exercised by [the state test](../../tests/execution/test_infrastructure_context.py). Expiry is Unix time in seconds. Every replacement or deletion needs an explicitly approved address. Unknown access or routing stops the check. Authenticate the source and reviewer separately. The helper neither authenticates nor applies anything.

Only the authorized consumer executor may apply the reviewed saved plan under continued exclusion. After interruption freeze writers, verify encrypted remote state versions against real identities, reconcile an independent recovery copy and inspect a fresh plan for unintended recreation before reopening writes. Never restore stale state blindly.
