---
sdd_version: 3
change: release-v0-6-0
status: accepted
owner: Versat
summary: Publish the five merged changes since v0.5.0 as v0.6.0 from reviewed main.
risk: medium
impact:
  state: assessed
  summary: Advance the exact package reference under the existing release procedure. The plugin validator and marketplace tests already cover package identity and catalog agreement.
  items:
    - source:
        change: claude-marketplace-release
        requirement: REQ-002
        scenarios: [1, 2, 3]
        requirements_digest: 7dc126dedc6196c8f950bafb878622dc04a7cca71e9e013721725be023ee1e91
      current_contract:
        path: scripts/release/README.md
        locator: "## Release order"
        digest: 32c7a9a547580c801b29cb68ddb535e0cc21f1cdc19e694c76a6640a3cdb3cf7
      effect: preserve
      targets: [REQ-001]
      reason: Keep both catalog identities, their source and exact version selection for the new release.
review:
  revision: 1
  state: approved
  blockers: []
  upstream: {}
  approval:
    source: Developer reply in the release chat after presentation of Proposal and Requirements revision 1.
    quote: "Aprovo a revisão 1 da proposta e dos requisitos da v0.6.0. Pode avançar para o desenho da release."
    revision: 1
    digest: db6077973bc1400e999150560f5423e5c7c537e6874383c9d31366d0b092dc6d
---

# Release v0.6.0

GitHub main at `6247a7c0219f342cdb97cb7815798e053c0a2596` includes five merges since the published v0.5.0. Their changes include local pre-PR validation for private consumers, translation checks and PR documentation reports. The package still declares 0.5.0. A minor release reflects the added capabilities.

Maintainers will prepare the package metadata, template lock, dated release notes and English, Spanish and Portuguese README guidance. Users will be able to identify the exact published version and its changes. The administrator will publish the annotated tag on the reviewed merge commit after CI and verify the release on GitHub. If main advances, compare the additional changes and reconcile release scope before tagging.

The release uses the existing package and release procedure. Workspace configuration, consumer migrations, preview distribution and functional code changes are outside scope. No Shortcut Story was supplied.
