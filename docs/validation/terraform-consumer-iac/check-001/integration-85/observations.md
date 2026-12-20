# CHECK-001 — Package and regression checks

Rechecked on 2026-12-20 after integrating PR #85 into PR #86. Source `655e991d3002e1e7f13ea07e906a3fc4c7d5ff19` on Darwin arm64 with Python 3.11.4. The local input digest was `5b839921a7e71473f96ff5cfb2f0db158f0f652e9d83b266820027424b2eb056` both before and after the check. [Earlier evidence](../observations.md) remains historical.

The first full run of `./scripts/validate/run.sh --quality-base 1154b61262d6fbdd309052f40c00a87884192dde` on the clean merge exited 0. All 371 tests passed across four groups. The comparison used the new main tip, the locked environment and an unexpired reviewed advisory cache. Both dependency graphs matched. Coverage included missing prerequisites, stale evidence, incomplete scenarios and archive enforcement. Legacy dossier warnings remain historical. This package run is separate from [live delivery validation](../../delivery.json).

```text
ui: inapplicable (Harness has no product UI)
docs: en/es/pt coverage passed
Quality comparison base: 1154b61262d6fbdd309052f40c00a87884192dde
Changelog: required by 57 path(s), including 'docs/architecture/overview.md'.
Changelog: found a new Unreleased entry.
Ruff: checking 24 changed Python source file(s).
All checks passed!
24 files already formatted
{"result": "pass", "inputs": "79a9217d77c4ba7ca348d799b0045bdb0f2d47289cdc73f6ba2dfb23cfc625fc", "base_graph": "94a7bd0f874d2fb035a7c6d210f968a8a6068c4b28715877fc2461aa8367590b", "candidate_graph": "94a7bd0f874d2fb035a7c6d210f968a8a6068c4b28715877fc2461aa8367590b", "policy": "db80a1b82f04c45bb4e4f0a13af3f768c7e2791f0cb881313aff42cd5af2be38", "target": "Darwin/arm64/3.11.4", "source": "github-reviewed-pip", "observation": "a42e2c7b99618a365d6ffcfabe95f004f4052bde08d676a894d15aba96c429c4", "observed": 1797697968, "expires": 1797784368, "coverage": 9, "findings": 0}
Portable Plugin package validation passed.
Ran 250 tests in 53.167s
Ran 93 tests in 153.250s
Ran 15 tests in 1.754s
Ran 13 tests in 0.239s
Versat AI Harness package, SDD contract and validator tests passed.
```
