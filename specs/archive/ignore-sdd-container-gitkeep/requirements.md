---
sdd_version: 3
change: ignore-sdd-container-gitkeep
requirements:
  - id: REQ-001
    statement: Baseline selection must ignore the exact container marker paths while retaining every affected dossier ID within the selected containers.
    acceptance:
      - For each container, adding, modifying or deleting its tracked .gitkeep in a baseline diff alongside a real dossier selects only the real ID.
      - An untracked .gitkeep at the root of either container alongside an untracked file inside a dossier selects only the real ID.
      - Changing example/.gitkeep inside either container selects example even when that nested marker is the dossier's only changed path.
      - When a real dossier is deleted, its old ID remains selected. When renamed within the selected scope, both its old and new IDs remain selected.
      - Archive-only baseline selection ignores the archive container marker and still selects only real changed archive IDs when both containers contain changes.
  - id: REQ-002
    statement: The archive guard must apply its existing delivery rules to the IDs that remain after marker exclusion.
    acceptance:
      - With a valid prepared archive and a container marker in the same baseline diff, delivery with --require-archive passes for the explicit change both with and without the baseline.
      - With a container marker and a real changed dossier missing its required archive, the baseline guard fails and identifies that dossier.
      - With only container markers changed and no explicit change ID, the baseline guard fails with ARCHIVE_SELECTION for the empty selection.
---

# Requirements

These scenarios apply to developers running local delivery validation and CI jobs using a trusted Git baseline. For REQ-001, the two containers are `specs/changes/` and `specs/archive/`. An explicit change ID continues to participate in the guard's selection alongside IDs derived from the baseline.
