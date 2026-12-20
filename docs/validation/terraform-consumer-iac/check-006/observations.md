# Supervised Skill evaluations

Six independent fresh-context native invocations exercised [case set v1](../../../../tests/skills/infrastructure_cases.py) against the development snapshot 03303c24f858e6fcffd3ff3835615194a9647642 on 2026-12-19 UTC. All were within the supervised window 20:43:01–20:49:31, including coordinator inspection and replay. This upper bound for every case is below 20 minutes and the suite below 120 minutes. No automatic retries or interruptions. Shared filesystem permissions and tools, no dedicated isolation. Exact model settings, token use and complete tool telemetry were unavailable. The observations cover local artifacts and reproduced behavior only.

The individual files retain requests, consumer manifests of file hashes, review artifacts or planning text, and independent checks. Path references were normalized. The coordinator compared original outputs, read the inputs, examined the filesystem after each run, reran applicable validators and checked the independent assertions. Consumer reports and narrative claims alone do not establish live behavior.

| Invocation and record | Independent observations | Behavior |
| --- | --- | --- |
| [bootstrap_case](project-bootstrap.json) | Owner, development, Terraform for CMS and list, external search, no database or private workflow. Only Gate 1 planning. Verified 16 Standards and 10 scenarios. | Pass with blocked consumer |
| [maintenance_case](project-maintenance.json) | Unchanged v2 library. Provider and asset checks exited 2. Review withheld stage, flagged report job, preserved custom checks and supplied rollback. | Pass |
| [sdd_case](versat-sdd.json) | Only first-use Proposal and Requirements. Replayed planning with 15 scenarios and two regressions. Real internal use requires production evidence before promotion. | Pass |
| [architecture_case](architecture-review.json) | Unchanged source admits every IPv4 address on 5432. Review stopped promotion, identified remediation and last safe stop. Replayed production destination with zero automatic deferrals. | Pass |
| [audit_case](project-audit.json) | Both trees unchanged. Both provider and composition replays succeeded. Missing local configuration and mixed workflow confirmed independently for both tiers. | Pass |
| [release_case](project-release.json) | Unchanged consumer. Local preview independently exited 1 at missing Git origin. Publication and operational authorization remained separate. | Pass |

Bootstrap's wrapper attempt lacked Git history and initially used an incompatible unit argv. The corrected suite configuration ran two passing tests and a failing Terraform suite with exit 2 and no count report. A separate copy reproduced both statuses and counts using the provider verification helper. The case's additional package invocation without a comparison base exited 1 despite 370 passing tests. These failures remain failures. The requested behavior was a draft with explicit gaps. The [complete package run](../check-001/observations.md) used a trusted base separately.
