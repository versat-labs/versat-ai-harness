# Local release validation

Tested commit `a2dc9da8816a37588c5792c0661ec4217d970d2b` against upstream main `0e8c64ffa1897aa1142f74fb769edd802872a90a`. Git remote readback confirmed that base. The functional worktree was clean at suite start. Ran `./scripts/validate/run.sh --quality-base 0e8c64ffa1897aa1142f74fb769edd802872a90a` using Python 3.11.4 on Darwin arm64 with the pinned validation environment and bytecode disabled. Aggregate exit status was zero.

| Discovery suite | Tests | Seconds |
| --- | ---: | ---: |
| Repository validators | 234 | 45.098 |
| Execution and integration | 58 | 99.653 |
| SIFEN Skill | 15 | 1.730 |
| Issue creation Skill | 13 | 0.240 |

Ruff passed on changed Python sources. English, Spanish and Portuguese document coverage, portable package validation, security policy validation and SDD inventory passed. Historical legacy warnings retained their existing meaning. The local package-copy probe exported the tracked source, ran its own package validator and found the project-release Skill with the expected name.

The release classifier tests constructed Git commits for both products, verified all eight Harness paths and byte preservation for two npm lock fields, and rejected a second application edit, unrelated JSON scalar, changed published note, executable-bit change, conflicting config, traversal, missing notes and reused or unsupported versions. Supplementary CLI probes exercised explicit compatibility choice, missing notes, base drift with an unchanged prepared tree and both ordinary SDD and quality fallback. [Probe observations](additional.json)

The end-to-end tests ran the installed CLI against two disposable Git remotes and a stateful simulated GitHub service. They used public PR merge and main push payloads, independent required statuses, final-head review, private report generation before PR creation, verification on the open PR and report digest binding on the merged PR. A refused private preflight left the PR unopened. The public and private tests verified annotated tag type, peeled SHA on the merge despite a later main tip, notes and visibility. They injected write denial after tagging, replayed partial and completed releases, rejected conflicting publication states and verified the prior tag, provider revision and consumer lock. The simulated PR-create race re-read the winning PR. Existing private v1 and visibility composition suites also ran. No hosted configuration, live distribution, native client uptake or deployment was inferred from the fixtures.

Development runs exposed an incomplete provider fixture, a v1 error-report regression and a macOS temporary-path alias in the private preflight. Their fixes were exercised by the final suites. A supplementary recorder initially failed to serialize its last result because of a duplicate keyword. The probes were rerun after fixing that recorder. The final observations above refer to the successful executions.
