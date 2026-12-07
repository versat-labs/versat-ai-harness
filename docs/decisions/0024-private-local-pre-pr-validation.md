# ADR-0024 — Bind private project validation to a locally tested PR candidate

- Status: Accepted with Design R1
- Decision evidence: The developer replied “Aprovo o Design R1 e o ADR-0024. Pode avançar para as Tasks.” in the issue #73 Codex chat.
- Change: [Issue #73](https://github.com/versat-labs/versat-ai-harness/issues/73), approved Proposal and Requirements R2
- Related decisions: ADR-0013, ADR-0014, ADR-0015, ADR-0017, ADR-0018, ADR-0022 and ADR-0023

## Context

The project manifest already declares visibility. The Python consumer wrapper verifies the pinned provider, runs quality checks and executes suites. Its example workflow can schedule a full run twice for one branch update. Its suite report omits the quality result, the PR target tip and the merge base. Committing a report containing the final commit ID would itself create another commit.

## Decision

Use the project visibility to compose validation assets. Private projects that adopt the release execute project validation exclusively on a reviewed local reference environment. Public projects can retain hosted PR validation. The Testing Standard owns this rule. The reviewed project configuration describes the environment and required work. It has no private CI override. Existing independent or platform-enforced controls keep their own approval and evidence requirements.

Keep two evidence records with different lifetimes. The SDD dossier retains approved checks, assessments and evidence for the assessed inputs through archive preparation. A separate, versioned report binds the final committed candidate to the target repository, head, target tip, merge base, provider, Tasks plan and actual run. Generate the report outside tracked source and share its sanitized contents through an access-controlled PR attachment or existing restricted artifact location. A reviewer verifies the report against the current refs and reproduces the command when needed. The pure verifier reads the supplied report and observations. It never starts suites, publishes a status or grants merge authority.

The decision qualifies the universal automated CI language in ADR-0015 and the consumer event assumptions in ADRs 0017 and 0022 for private adoption. Required suite contents, quality comparisons, translation checks and independent supervised evaluations remain in force. The optional public documentation report from ADR-0023 is excluded from private composition. The verified controls of ADR-0018 still apply to public repositories.

## Alternatives and consequences

- A runner preference prompt or configurable private CI fallback would permit an unintended Actions run.
- Scheduling an Actions job with conditional steps or moving it to a self-hosted runner still uses Actions for project validation.
- Keeping the final report in the candidate commit makes its head binding circular. Hashing only source inputs would miss a changed target tip.
- Publishing an automated success status from the maintainer's machine would add credentials and a new trust relationship. Local evidence supports review. Where branch protection specifically requires an independent service result, the repository must obtain that result or reconcile the conflict through authorized governance before adoption can be declared ready.

The final local run may repeat checks performed before archival. That cost buys evidence for exactly the candidate the reviewer sees. Reviewers need access to current PR refs and to the sanitized report through merge review. A changed head or target invalidates the prior decision.
