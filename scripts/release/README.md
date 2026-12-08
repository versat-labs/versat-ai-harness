# Product release operations

Use a complete, current Git checkout, the reviewed provider's validation Python environment, Git and authenticated GitHub CLI. Fetch the target, tags and PR commits before preview or publication. The operator needs PR and branch access for preparation, read access to reviews and applicable checks, and tag and release authority for publication. Existing pushes never trigger this CLI.

```sh
python -B "$provider/scripts/release/release.py" preview --root "$product"
python -B "$provider/scripts/release/release.py" prepare --root "$product" --version 2.4.0
python -B "$provider/scripts/release/release.py" publish --root "$product" --pr 42
```

The Harness uses its canonical GitHub identity and root package. For a consumer, review an exact compatible provider and the following example as `.versat/release.yaml`. Substitute the product's own existing GitHub repository, target branch, established stable version, changelog and fields. Start from an identifiable published product release. A provider published before this feature, including Harness v0.6.0, needs reviewed adoption first.

```yaml
schema_version: 1
repository: example/billing
branch: main
tag_pattern: 'v{version}'
changelog: CHANGELOG.md
fields:
  - {path: package.json, keys: [version]}
  - {path: package-lock.json, keys: [version]}
  - {path: package-lock.json, keys: [packages, '', version]}
```

For a private ledger product use its own repository and a single `- {path: VERSION}` field for a plain text version. Read visibility from its project manifest. Keep the existing suites and any independent service checks. Restore the old contract, wrapper and exact provider pin together through reviewed maintenance if rollback is needed.

Public products run their normal hosted checks. For private products run preparation on the reviewed reference machine. Before opening the PR the CLI validates the winning candidate head and returns the saved report path and SHA-256 digest. To regenerate the report, check out that head and run the first command below. Share the sanitized report and digest in the restricted review channel. Reverify the report on the independently observed open PR. The independent reviewer includes the verified digest on its own line in the final approval as `candidate-report-sha256: <digest>`. Supply the same report to publication after merge.

```sh
bash scripts/validate/run.sh --pre-pr --target origin/main --release
bash scripts/validate/run.sh --pre-pr --target origin/main --release --pr 42 --candidate-report "$report"
python -B "$provider/scripts/release/release.py" publish --root "$product" --pr 42 --candidate-report "$report"
```

Preview reads GitHub and local Git history and returns JSON with a diff. An optional local `--feature-plan file.json` accepts an array of records with string fields `source`, `audience`, `benefit`, `first_action`, `availability`, `channel` and `decision` (notes-only, guidance, defer or draft). Compare each source and availability with the tracked notes before preparing. The feature plan appears only in local preview output.

Preparation stages a dedicated PR from an isolated checkout. Resolve a conflicting candidate or changed base through review, then regenerate from the current base. After independent review and the normal merge, publish from the merged PR number. An interrupted publication resumes by verifying the existing tag and release. If the Harness catalog's reviewed tag cannot be published promptly, revert the catalog selection through a follow-up PR. Record installation separately. Correct a defective published release with a subsequent version. See the [maintainer guide](../../docs/user-docs/guides/product-release.md).
