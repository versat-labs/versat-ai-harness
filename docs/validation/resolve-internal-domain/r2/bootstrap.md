# CHECK-002 · Supervised bootstrap after integration

Coordinator `/root` ran two fresh native contexts sequentially with no inherited conversation. Each received the linked R1 brief unchanged, an empty consumer, the clean provider and exact commit, the prepared Python 3.11.4 interpreter with bytecode disabled and local-only instructions. Questions went to the coordinator. Each case had one attempt, up to 480 seconds of agent work and 600 seconds overall with verification. The coordinator handled package checks. UTC observation windows include setup and replay on 2026-12-16.

The Skill came from `skills/project-bootstrap/SKILL.md` at `7e02dbc3addd1acc2ec0d81066ede32eb60c0622`, a development checkout with VERSION 0.6.0. Tasks R2 digest `4cc3fe58aff59c6df3e78b7be5fd07f55a708b125a86edee42502dda8865fd09` covers this evaluation. The coordinator checked provider cleanliness, compared source inputs, preserved a temporary copy of each original fixture and captured its file hashes before replay. The shared session permissions provide no isolation. Exact model settings, token usage and full tool traces were unavailable. No remote operations were requested or observed. No production data or credentials were supplied.

## Library · attempt 1

- [Shared library brief](../../../../tests/skills/bootstrap/library.md) · `/root/r2_library` · 17:03:09–17:06:59 UTC, at most 230 seconds.
- **Intake passed.** The only follow-up before handoff was “Who should be listed as the owner of `record-tools` in the project manifest?” The coordinator supplied `data-platform`, accepted the description from the brief and deferred other uncertainties. The agent requested approval at the first planning review and stopped without it.
- **Context and identity passed.** The overview describes inconsistent imports, dates and identifiers. Benefits remain hypotheses. The private medium-criticality Python library has no classification field or hosted workflow. No classification was requested. [Independent verification](library.json) confirmed 13 unique Standards, eight planning scenarios, and no file changes during replay.
- **Application check failed.** The agent reported successful asset selection, instructions, provider, planning and runner inspection. Its single `bash scripts/validate/run.sh --quality-base origin/main` exited 1. The empty directory lacked Git history and a comparison base. The [runner report](library-runner.json) rejects the empty unit suite. Zero tests executed. Runtime support, pilot scope and real product outcomes remain unknown.

## ERP · attempt 1

- [Cross-functional ERP brief](../../../../tests/skills/bootstrap/erp.md) · `/root/r2_erp` · 17:06:59–17:09:40 UTC, at most 161 seconds.
- **Intake passed.** The agent asked “Who is the accountable owner (team or person) for `order-ledger`?” and offered a description based on the brief. The coordinator supplied `operations-platform`, accepted the description and deferred remaining uncertainties. The agent stopped at the first approval request.
- **Context and identity passed.** The draft preserved the sales and finance reconciliation problem, two spreadsheets, approved orders, outstanding invoices and the proposed synthetic pilot. The private high-criticality software project uses Python and FastAPI. No classification was requested or written. No hosted workflow was generated. [Independent verification](erp.json) confirmed 14 distinct paths, including Python once, eight planning scenarios and no changes during replay.
- **Application check unverified.** The agent reported successful asset selection, instructions, provider and planning checks. `scripts/testing/run.py inspect --root .` returned 2 because the optional executor was deferred. The manifest inventory confirms there is no validation configuration. No application tests were executed. Access rules, baselines, status definitions and operational needs remain open.

## Independent review and scope

For each project the coordinator inspected the conversation, generated identity, file inventory, product draft and unapproved planning files. Only Proposal and Requirements were present in the change. Both `python -B scripts/testing/provider.py --root <consumer>` and `python -B validators/sdd/validate.py --root <consumer> --change project-bootstrap --phase planning --json` exited 0 against the clean provider. The linked JSON records preserve stdout data, original file hashes and discovery excerpts. Machine-specific paths in the runner report were replaced with placeholders.

Both attempts passed the bootstrap criteria without retries or interruptions. Service configuration and application readiness remain unverified. No defect injection or further planning was part of these cases. The CHECK-002 input SHA-256 was `09cc466204deb7462acbe50675e46732b641c4e51a6f5ccb2b35d6971b7e5a87` before and after the cases. Changes to those inputs require fresh evaluation.
