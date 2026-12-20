# CHECK-008 — Guide walkthrough

Rechecked on 2026-12-20 after integrating PR #85 into PR #86. Source `655e991d3002e1e7f13ea07e906a3fc4c7d5ff19` on Darwin arm64 with Python 3.11.4. The local input digest was `d9932212ce7e390ae25cb4e0fd3df60833d5c1ea03c5f2177d9204955c10e12c` both before and after the check. [Earlier evidence](../observations.md) remains historical.

The localization script and the three guide paths passed. Reviewed Bootstrap, Maintenance, SDD, validation and product release in English, Portuguese and Spanish against the merged guidance. The new release-note examples explain adoption and the first action. Publication leaves lifecycle unchanged in every language. A production destination or the first operational user requires production evidence even without a new tag.

Followed the common local commands using the [migration](../../check-002/integration-85/observations.md) and [MVP and production](../../check-003/integration-85/observations.md) fixtures. Confirmed the owner decision, provider preservation and reversal, private execution, blocked unknown use, target and commitment changes, missing tools and public exposure. Verified the example inventory against its schema and 444 relative Markdown destinations in the changed non-dossier files before adding this evidence. No remote publication was exercised.

```text
{"relative_links": 444, "missing": [], "inventory": "pass"}
five guides en pass
five guides .pt pass
five guides .es pass
ui: inapplicable (Harness has no product UI)
docs: en/es/pt coverage passed
```
