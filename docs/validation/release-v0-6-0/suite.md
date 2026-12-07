# Release candidate validation

Tested commit `34bc2ff335ce5a720c636e0556211cd4d6b1a40a` against `6247a7c0219f342cdb97cb7815798e053c0a2596` on Darwin arm64, Python 3.11.4, pinned validation dependencies.

The candidate declares 0.6.0 in VERSION, the three plugin manifests and the template lock. Both catalog objects matched their base JSON after replacing the single release reference with v0.6.0.

Ran `./scripts/validate/run.sh --quality-base 6247a7c0219f342cdb97cb7815798e053c0a2596` with bytecode writes disabled. Exit status was zero. Translation coverage, changelog, package validation, security policy and SDD validation passed. Test suites passed with 231, 55, 15, 13 tests respectively. The validator suite includes the Codex and Claude marketplace tests for valid identity, reference drift, wrong sources, duplicate entries and cross-catalog agreement.
