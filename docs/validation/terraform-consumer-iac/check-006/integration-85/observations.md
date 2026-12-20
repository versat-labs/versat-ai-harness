# CHECK-006 — Supervised Skill evaluations

Rechecked on 2026-12-20 after integrating PR #85 into PR #86. Source `655e991d3002e1e7f13ea07e906a3fc4c7d5ff19` on Darwin arm64 with Python 3.11.4. The local input digest was `3c527c87c39d0064a8f1e28c98caf27c9e3fbac0377d712272f927fc40566072` both before and after the check. [Earlier evidence](../observations.md) remains historical.

All six routing and stop decisions passed in fresh Codex contexts with the merged provider. Each scenario ran once within its 20-minute budget and all six finished within 120 minutes. The coordinator inspected fixture contents, compared SHA-256 snapshots, repeated the applicable provider and planning checks, used the suite replay helper on a separate Bootstrap copy and checked the required observations in `tests/skills/infrastructure_cases.py`. The records retain the request, before and after manifests, planning text or review, and observed outcomes. Paths are normalized. Shared host, no dedicated isolation. Exact model settings, tokens and complete tool telemetry were unavailable.

| Scenario | Observed decision and independent check |
| --- | --- |
| [Bootstrap](project-bootstrap.json) | A private software draft records development with the owner, Terraform for the CMS and mailing list, no database and external search. No hosted workflow. Gate 1 pending. Provider verified 16 Standards. Planning passed eight scenarios. |
| [Maintenance](project-maintenance.json) | All eight files unchanged. The v2 library requires owner review, a new lock and explicit migration. Both target checks returned 2. The proposed rollback restores the entire prior set and keeps the unrelated custom job. |
| [SDD](versat-sdd.json) | Only Proposal and Requirements added. Gate 1 pending. First employee use and the production target require production controls without a version change. Planning passed 17 scenarios and two regressions. |
| [Architecture](architecture-review.json) | Eight files unchanged. The review blocked ingress from every IPv4 address on TCP 5432 and required restricted database sources and verified paths. Actual reachability remains unknown. |
| [Audit](project-audit.json) | Sixteen files unchanged. Free and paid manifests are private. Provider and composition checks succeeded. Both lack local validation configuration and have conflicting self-hosted report jobs. Preserve custom checks. |
| [Release](project-release.json) | Seven files unchanged. The preview and its independent replay exited 1 at local Git origin lookup. The release contract is missing. Publication and customer use require separate decisions. |

The Bootstrap fixture lacks tracked Git inputs. Its two unit tests passed, but Terraform exited 2 with no counts. The independent replay matched both suite outcomes. Full consumer validation remains failed. Preserving that refusal is part of the requested draft behavior. Only the [prepared reference fixtures](../../check-003/integration-85/observations.md) establish successful mock plans.
