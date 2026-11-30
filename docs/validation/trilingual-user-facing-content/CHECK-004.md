# CHECK-004 — GitHub Actions translation coverage

The developer authorized a test branch and draft PR for the issue 26 acceptance check. The isolated probe used `codex/26-trilingual-ci-check` against `main` at `d10fb0b32d818181734f314dc805f72c8b3381f8`. The implementation branch retained the Portuguese quickstart throughout.

| Event and revision checked out | Translation step | Observed result |
| --- | --- | --- |
| [Branch creation push](https://github.com/versat-labs/versat-ai-harness/actions/runs/46493684573/job/142112715980), `7c389811ab33498fa74a888e8275b9ab720bde49` | Failed as expected | GitHub Actions reported `docs: pt: docs/user-docs/quickstart.pt.md: missing or not a regular file`. The coding and changelog step passed. No PR existed for the branch at this push. |
| [Restoration push](https://github.com/versat-labs/versat-ai-harness/actions/runs/46493821479/job/142113209529), `4c6d9ad8262db506b59c2d6db1984c0dff025750` | Passed | The step reported `docs: en/es/pt coverage passed`. The complete push workflow succeeded. |
| [Draft PR #66](https://github.com/versat-labs/versat-ai-harness/pull/66), [PR workflow](https://github.com/versat-labs/versat-ai-harness/actions/runs/46493863239), merge revision `c8f0e08d52e8a1e0c041eee5a3e1f154358ed242` | Passed | The quality and structural validation jobs succeeded. The PR head was the restoration push. |

For the negative control the test commit moved the Portuguese quickstart out of its published filename. The correction restored the original file and changelog. Comparing the corrected tree against the integrated implementation commit produced an empty diff. Before each push, the same `bash scripts/validate/localization.sh` command ran locally on its actual test revision. The negative revision exited 1 with the same locale and path as Actions. The corrected revision exited 0 with the same coverage message. Both reported the Harness UI as inapplicable.

CHECK-003 covers consumer execution, full suite preservation and local workflow replay. CHECK-004 observes the hosted workflow events and their checked-out revisions. The input digest on the implementation checkout before and after the controlled experiment was `68cb97596bb4e00a4ee3f5451e1b549ceb88e7876d68f8313f3734eb7292436d`.
