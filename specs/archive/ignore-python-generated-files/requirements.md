---
sdd_version: 3
change: ignore-python-generated-files
requirements:
  - id: REQ-001
    statement: Git must ignore untracked Python virtual environment and bytecode cache directories in the Harness checkout.
    acceptance:
      - An untracked file under the documented root .venv directory is ignored.
      - An untracked file under a nested __pycache__ directory is ignored.
      - Files outside the excluded directories are not ignored solely by the new rules.
  - id: REQ-002
    statement: Existing ignore behavior and documented local validation remain intact, and the change is recorded for maintainers.
    acceptance:
      - Existing root ignore patterns and the .env.example exception remain effective.
      - The README's existing local validation instructions remain applicable and the Unreleased changelog describes the change.
      - The complete maintained repository validation suite passes with actual evidence.
---

# Requirements

These scenarios apply to maintainers working in the Harness repository. Git ignore rules do not remove files or stop tracking files already committed. Verification must avoid deleting the existing local environment or caches.
