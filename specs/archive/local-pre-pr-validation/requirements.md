---
sdd_version: 3
change: local-pre-pr-validation
requirements:
  - id: REQ-001
    statement: During bootstrap and maintenance the agent applies the validation policy associated with the repository visibility.
    acceptance:
      - For a private consumer, bootstrap configures only local project validation without asking the developer to choose a mode. Pushing a branch, opening a PR and updating it start zero GitHub Actions validation jobs, including optional reports and jobs on self-hosted runners.
      - For a public consumer retaining hosted validation, a branch update that also updates an open PR runs the same required suite only once for the same reviewed inputs. Required results remain available to the reviewer. A changed merge candidate is a new input.
      - For an existing private project using Actions, maintenance detects the conflict and proposes a reviewed migration to local-only validation without offering a mode choice. The migration identifies affected workflows, required checks and protections, the exact provider revision, custom checks to retain and a rollback path. Readiness remains pending while a validation workflow can still run or a required check is unresolved. Existing consumers adopt the new version explicitly.
  - id: REQ-002
    statement: One documented pre-PR command validates the proposed head against the merge base with its intended target in the reviewed reference environment.
    acceptance:
      - From a prepared private reference checkout, the maintainer can run all required suites, retained regressions, automated evaluations and applicable quality checks with one command before a PR exists. With diverging branches, change-sensitive checks use the actual merge base.
      - Missing target history, a mismatched provider, an unavailable or nonconforming reference environment, or an unidentified tested tree yields a specific non-passing outcome. Recovery instructions identify what to restore and rerun locally. An unavailable private reference machine leaves validation pending and never triggers an Actions fallback.
      - A targeted pass cannot mask a failing or omitted required suite. Failed assertions or commands, empty or all-skipped test suites, partial runs and unreadable results identify the affected check and block delivery.
  - id: REQ-003
    statement: The reviewer can inspect and reproduce attributable local evidence without disclosing sensitive machine or project data in the PR.
    acceptance:
      - The shareable record identifies local execution, tested project head, target tip, computed merge base, exact provider revision, input hashes, reference environment, executed checks, per-suite counts including skips, outcomes and overall result. The recorded scope distinguishes test counts from exit-status quality checks.
      - Using the record and documented prerequisites, a reviewer with project access can check out the same revisions, reproduce the run and compare scope, counts and outcomes. Missing evidence or an input, environment or origin mismatch prevents a passing assessment.
      - When project output contains synthetic credential, private-payload or machine-secret markers, the evidence intended for the PR excludes them while retaining reproducible failure information. A source label or hash alone cannot establish independent execution.
  - id: REQ-004
    statement: SDD planning, selected delivery validation and archive preparation apply the repository visibility policy and the evidence authority required by each check.
    acceptance:
      - In a worked private delivery, the approved plan identifies the local reference checks. A full passing local run with current assessments and all other required evidence allows documentary archive preparation and passes selected delivery with the archive guard for the reviewed candidate.
      - Before merge, compare the current PR head and target tip with the record. Moving either independently invalidates the prior readiness decision, even if the merge base stays the same. Recompute the comparison and establish current evidence before reporting readiness again. Missing, stale or failed evidence blocks delivery.
      - An independent review, supervised evaluation or service-side check required by the plan or platform retains its own evidence and authority. If it is pending, unavailable or failed, a local pass cannot satisfy it. Documentary readiness and observed merge remain separate outcomes.
  - id: REQ-005
    statement: A maintainer can migrate an active CI-bound change through the existing review gates and a reviewer can verify the transition.
    acceptance:
      - A worked migration starts with a Design approved for CI, records its original approval and evidence, identifies the earliest affected gate, reopens it and supersedes dependent approvals. It shows which revised artifacts need approval before local evidence can satisfy the new plan.
      - The example demonstrates when checks must rerun against the revised plan, head, base, provider and inputs. Earlier CI results remain attributable to their original plan and revision. A current approved plan and fresh evidence are required to resume delivery.
      - The Testing Standard, SDD guidance, composable templates and maintained examples agree on the visibility rule, execution origin and recovery. Maintainers and reviewers can follow the canonical and translated user instructions to find the command, interpret the report and handle an unavailable reference machine.
---

# Requirements

The repository or organization owner authorizes version adoption and reviews changes to existing controls. The maintainer configures the consumer, runs validation and supplies the evidence. The reviewer checks the candidate, reproduces the run when needed and verifies independently required results. The acceptance arrays above define the observable contract for these roles.

The normative scope is GitHub consumer projects. The worked path can use the existing Python reference integration on a reviewed, supported machine. The macOS billing example motivates the issue without making a particular machine, account allowance or billing period a prerequisite. The Design review will settle the policy representation, command interface, evidence transport and means of observing workflow scheduling.
