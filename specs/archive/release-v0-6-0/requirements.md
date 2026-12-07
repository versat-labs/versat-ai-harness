---
sdd_version: 3
change: release-v0-6-0
requirements:
  - id: REQ-001
    statement: The reviewed release candidate identifies the same 0.6.0 package for both supported catalogs.
    acceptance:
      - VERSION, all three plugin manifests and the base template lock agree on 0.6.0. Both existing catalogs select v0.6.0 from the canonical repository.
      - The dated changelog section covers the five merges since v0.5.0 and the English, Spanish and Portuguese README files identify the selected version.
      - Package and repository checks pass for the reviewed candidate. A mismatched catalog reference fails validation.
  - id: REQ-002
    statement: The published GitHub release and its annotated tag identify the reviewed main commit.
    acceptance:
      - After required checks, review and merge, the remote annotated v0.6.0 tag resolves to that merge commit and the public GitHub release uses the dated changelog section as its notes.
      - A conflicting existing tag or release blocks creation and is reported. Previously published tags retain their original targets.
      - Publication evidence distinguishes the verified GitHub release from any installation or workspace update awaiting observation.
---

# Release acceptance

Maintainers verify the package before merge. An administrator verifies the tag and public release after merge. The release applies to the Harness repository. Existing consumers choose when to adopt it.
