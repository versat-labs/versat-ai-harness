# Optional validation assets

The `python/` directory contains project-relative files, including the hidden `.versat/` directory. Compose it over `base` and the selected profile only when adopting the explicit Python executor. It is an optional artifact, not a profile copy or an automatically installed capability.

Read the [first-use guide](../../../docs/guides/project-validation.md) before applying the files. Supply real project tests and dependencies, resolve identity and Standards from the canonical index, and select a clean provider at an exact version/full commit. No test scaffold is supplied that can falsely pass empty discovery.

Review each destination first. Preserve existing test commands, custom framework wrappers, configuration and CI; merge/adapt the reference only after reviewing differences. The separate public overlay example workflow intentionally contains an unresolved commit placeholder. Replace it with the selected provider commit and use the project's existing private-checkout authorization if required. Do not treat copying it as configured or observed CI.

The thin project wrapper verifies its provider and runs quality checks and all required suites. It can be called with `bash scripts/validate/run.sh --quality-base origin/main`; executable mode is optional. Keep a reviewed rollback of the wrapper, configuration, CI and lockfile together. [Composition and migration](../../README.md) remain the shared contract.

## Translation checks

The [worked project](../../../tests/fixtures/localization) publishes `guides/` and renders a screen from `messages/`. In a consumer adopting this layout, copy [check.sh](localization/check.sh) to `scripts/validate/translations.sh`. Append [suite.yaml](localization/suite.yaml) as one item under `suites` in `.versat/validation.yaml`, and add `translations` to `required_suites`. Retain the existing unit suite, including the rendered-screen test. Add `guides`, `messages` and `screen.py` to the existing input roots covering the project command, configuration, lock and tests. The executor supplies the interpreter and verified provider as separate arguments. Run the full wrapper in the environment required by project visibility. The checkout and lock must select a revision containing these assets.

Adapt publication paths to the intended readers. For a docs-only project, append `--docs-only` to the suite's argument array and include only applicable input roots. For a different UI resource grammar, keep the documentation check and replace the JSON invocation with the framework's required tests for raw locale entries, parameter parity and rendered output. For example, exercise singular and plural forms in a native plural-message catalog, including a missing locale entry with fallback enabled. Keep the previous pin, workflow, suite configuration and wrapper together for rollback.

## Advisory documentation report

The `documentation/` directory contains an independent, optional GitHub Actions example for public projects. Adopt it through a reviewed change using the exact Harness commit selected in the consumer lockfile. It reports mechanical results from the PR check details with read-only access and leaves the required suites in place. See [documentation reporting](../../../docs/guides/project-validation.md#documentation-reporting).

## Compose by visibility

Run `python scripts/bootstrap/validation_assets.py --root <consumer>` from the pinned provider. It reads `.versat/project.yaml`, lists applicable asset directories and inventories local workflows for review. Supply `--observed-visibility` when you have verified the actual target. Copy the shared `python/` files over the selected base/profile using a reviewable diff. For a private repository, keep every project validation job local. Skip the optional documentation workflow and configure the v2 reference environment, ignored attempt path and pre-PR command in the [private validation guide](../../../docs/guides/project-validation.md#private-pre-pr-validation). For a public repository retaining Actions, add the `public/` overlay and optionally the documentation overlay. Internal visibility preserves its existing execution contract.

For maintenance, inventory all existing workflow entry points, reusable workflows, optional reports, inherited requirements, effective branch protections and status names. Preserve custom commands, present conflicts and list the old pin and configuration for rollback. A mixed job needs reviewed reconciliation. A private migration is pending while any validation job can still run or a required status is unresolved. Before reporting effective setup, compare actual repository visibility and settings. Scaffolding alone only establishes local configuration.

## Managed package checks

The Python wrapper runs the [dependency check](../../../docs/guides/project-validation.md#managed-dependencies) on full validation. Adopt the provider and lock together. Include the native files in suite inputs, prepare authorized package sources and preserve existing commands. Use the local pre-PR route for private projects. The optional [proposal example](dependencies/propose.py) and [inactive weekly schedule](dependencies/weekly.cron.example) require separate setup. Neither runs during ordinary checks.

The Terraform asset is a [suite fragment](terraform/suite.yaml). Merge it into the existing suites and preserve mandatory checks, custom commands and visibility. See [input coverage and setup](../../../validators/infrastructure/README.md).
