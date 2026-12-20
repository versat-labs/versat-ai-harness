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

## Reader notes and announcement handoff

Start from the [project decisions](../../project-templates/base/specs/product/overview.md#product-communication) and the approved change or guide for each item. Resolve [announcement eligibility](../../standards/core/documentation.md#release-notes-and-product-announcements). Reconcile all merged work from the previous tag through the preview base against the changelog, including unexpected squash subjects. Correct missing, duplicate or misleading entries in an ordinary reviewed change before rolling over. Put impact, availability, action and accessible links in the source bullets. Use `###` within a version. Reserve `##` for section boundaries.

In local preview, use `source` for a safe change reference, `audience` for the eligible group, `benefit` for the outcome, `first_action` for the next step, `availability` for the real rollout condition and `channel` for the reviewed destinations. Use `draft` for prepared copy, `guidance` for contextual help alone, `notes-only` for routine work and `defer` for unresolved communication. Deferral preserves any required preparation. Preview output may contain private information. Keep it restricted and recover decisions from maintained sources.

### Export the verified version

Use the approved merge SHA, version and ISO date from the reviewed release. From the exact provider checkout, set `product` to the product checkout. Use a fresh staging directory outside both repositories. The following example reads Git blobs even when a later change is checked out.

```sh
stage=$(mktemp -d)
python -I -B - "$product" "$merge" "$version" "$day" "$stage" <<'PY'
import sys
from pathlib import Path
sys.path.insert(0, str(Path("validators/release").resolve()))
from product import blob, commit, contract, current, release_notes, slug
root, sha, number, day, stage = sys.argv[1:]
if commit(root, sha) != sha:
    raise ValueError("Supply the full verified merge commit")
product = contract(root, sha, slug(root))
if current(root, sha, product) != number:
    raise ValueError("Version differs from merged product")
body = release_notes(blob(root, sha, product.changelog), number, day)
output = Path(stage) / "docs" / "releases" / (number + ".md")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(body + "\n", encoding="utf-8", newline="\n")
print(output)
PY
```

Compare the file with the preview and the authorized GitHub publication after normalizing CRLF to LF and stripping outer whitespace. Reject missing, ambiguous, empty or conflicting sections. Fix the source through review and regenerate. Never add a second editable history or an extra tracked file to the routine PR. For other publication locations, verify reader access before linking.

### At production entry

Follow the [reader guide](../../docs/user-docs/guides/product-release.md) to verify free GitHub options. Hold a conflicting publication contract for review. Independently consolidate qualifying drafts into one operational task in the release runbook or tracker. Record product, version, audience, approved source revision, owner, rollout condition, selected procedures and restricted evidence location. At confirmed rollout follow the [publication matrix](../../docs/user-docs/guides/publish-product-documentation.md#product-announcements). Resolve and test final links first. Before grouping eligible items, exclude anyone already mailed for this product version, including pilot recipients and manual distributions. Unknown outcomes stay on hold. For example, after a pilot mailing to P and R, a general rollout to Q and R may email only Q. Update the post for R without a second email. Keep deployment and channel evidence separate from release readback.
