---
sdd_version: 3
change: trilingual-user-facing-content
requirements:
  - id: REQ-001
    statement: A developer can follow the Harness guidance to add or revise canonical English UI text or user documentation with equivalent Spanish and Portuguese content.
    acceptance:
      - Starting from the user guide, a developer can follow one UI example and one Markdown example, locate each English source and both translations, run the documented check and correct an omitted translation.
      - When English meaning changes, the authoring and review instructions cover both translations, including how to record that an existing rendering remains accurate. Reviewers can distinguish automated coverage results from review of meaning.
      - When classifying a public guide, an internal PR template and an SDD artifact, the guidance applies trilingual coverage to the guide and preserves the assigned languages for the other two.
  - id: REQ-002
    statement: Product UI text is available in each required locale and missing coverage is observable.
    acceptance:
      - For a representative interface with a label and a parameterized message, selecting each supported language displays the intended localized text with the supplied parameter.
      - Adding an English message without its Spanish or Portuguese entry, supplying a blank value, or losing a required substitution parameter fails validation and identifies the message and affected locale, including when runtime fallback would display English.
      - New user-visible text introduced outside the project's localization mechanism is detected by the project's coverage check or identified by a documented UI review step.
  - id: REQ-003
    statement: Every maintained user-facing Markdown document has an English source and usable .es.md and .pt.md siblings.
    acceptance:
      - A new guide in the published documentation area with either localized sibling missing or empty fails validation with the path and affected language. Supplying both populated siblings clears that finding.
      - Renaming or deleting an English guide while leaving its localized siblings behind reports the orphaned paths. A coordinated move of all three documents preserves coverage.
      - When switching languages or following links between localized guides, readers reach the corresponding page and can recognize links to English-only technical material. Review of the translated instructions confirms equivalent actions and outcomes.
  - id: REQ-004
    statement: Developers receive reproducible translation coverage results locally and in GitHub Actions for the Harness and adopting consumer projects.
    acceptance:
      - Pushing a commit to a feature branch without an open PR runs the translation check on the pushed revision. PR validation also exposes the result. A missing required translation fails the check and correcting it restores a pass.
      - For the same revision and project scope, local and CI runs identify the same missing locales and artifacts. The translation check runs alongside the existing required suites.
      - An adopting project with documentation and no UI still checks its documentation and reports UI as inapplicable. An unreadable or missing configured source produces an actionable failure.
      - The Harness checks its maintained user-facing Markdown and an adopting project can apply the same contract to its own UI and documentation using its reviewed Harness version.
---

# Requirements

The primary actor is the Versat SDD developer who creates the interface or document. Reviewers verify that localized content conveys the intended meaning. End users should be able to complete the same documented action in all three languages.

For Markdown, the English source keeps its existing name, for example `quickstart.md`, alongside `quickstart.es.md` and `quickstart.pt.md`. For UI resources the locale identities are English, Spanish and Portuguese. The project may use its framework's resource names. Public documentation is classified by audience, including user-facing root documents. Generated evidence, archived dossiers and internal technical references retain their existing classification.
