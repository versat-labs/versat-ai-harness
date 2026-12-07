# GitHub scheduling observations

On 2026-12-07 the operator pushed isolated branches to one authorized private consumer and one public consumer, opened draft PRs targeting main, then pushed an empty update commit to each branch. The standalone pushes were observed before either PR existed. Querying all Actions runs by head SHA, then all jobs and attempts for each run, gave the following results. Two reads after the public jobs completed agreed. The main refs retained their original tips and both PRs remained drafts.

| Event | Private Actions jobs | Public jobs assigned a runner | Public run |
| --- | ---: | --- | --- |
| Standalone push | 0 | Branch lint | [Push on opening head](https://github.com/versat-labs/autonomous-company/actions/runs/47923912301) |
| PR opened | 0 | Native full suite and project records | [Opening PR run](https://github.com/versat-labs/autonomous-company/actions/runs/47924002645) |
| Push with PR open | 0 | Branch lint | [Push on updated head](https://github.com/versat-labs/autonomous-company/actions/runs/47924106389) |
| PR synchronized by the same push | 0 | Native full suite and project records | [Updated PR run](https://github.com/versat-labs/autonomous-company/actions/runs/47924117874) |

Each private branch head contained zero files under `.github/workflows/`. Actions were enabled at repository level. Three previously registered workflows, including macOS validation, were already disabled manually. No optional, reusable or self-hosted Actions job appeared on either head. The branch summary reported no required contexts. The detailed protection and effective rules endpoints returned HTTP 403, so inherited protections remain unverified. A separate GitHub App suite was queued with zero check runs on the private update. Its outcome remains unverified. This exercise establishes Actions scheduling on the observed refs. Private repository identifiers, PR links and raw receipts stay within the authorized audience.

The public branch used the candidate overlay's event configuration and three job conditions with the consumer's existing pinned actions, native full-suite command and required job name. Both PR runs executed `bash scripts/validate/run.sh` successfully on Ubuntu 24.04. Each job excluded by its condition was skipped with no runner assigned. The PR checks view showed the successful required `validate` result alongside the skipped push job of the same name. Classic protection required that context and a human review. Review remained required. This was a scheduling rehearsal with the consumer's existing provider pin. The exact heads, runner assignments, run attempts and observation window are recorded in [the structured evidence](scheduling-live.json). [Public draft PR](https://github.com/versat-labs/autonomous-company/pull/27).

## Earlier baseline

Before the rehearsal, six sampled private PR heads returned zero matching push or PR runs. Both heads of an earlier public PR had one successful PR validation and zero matching push runs under its older workflow. These historical runs preceded the candidate configuration. [Earlier public PR](https://github.com/versat-labs/autonomous-company/pull/9).
