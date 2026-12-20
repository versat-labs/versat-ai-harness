# Standards validation

Run `python scripts/testing/provider.py --root <consumer>` from a clean pinned provider. It checks the version 3 manifest and version 2 index, exact core, profile, technology and criticality path selection, and version 1 lock provenance and digests. Unknown contexts and incompatible inputs return exit 2. Follow the [migration guide](../../docs/user-docs/guides/project-maintenance.md#upgrade-to-project-schema-3) for obsolete manifests or lock paths.

## Git convention coverage

The [Git Standard](../../standards/core/git.md) defines branch and commit naming. During initial adoption, PR review checks compliance. The current structural validation entry point does not inspect Git history, enforce naming or verify Shortcut associations. A passing structural check is not evidence of these checks.

Any future validator must use the canonical policy, support its Shortcut prefix extension and distinguish syntactic validity from externally verified Story association. Blocking CI enforcement requires a separate governed rollout covering commit ranges, existing history and generated merge commits.
