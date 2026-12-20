# Independent local recovery observation

The second operator was a separate Codex agent acting under the user's explicit local authorization. This is automated evidence. Separate human review remains outstanding.

The clean checkout was at `0e7772aead157bfbb75b632a30542a04910cce57`. The four files identified by the separately supplied SHA-256 list passed verification. I used the maintained fixture runbook and inspected its runner and chart. The handoff supplied the checkout, tools and already cached Docker images. I used no other execution evidence or troubleshooting assistance. The first preflight lacked socket permission in the sandbox. Local Docker access required escalation. No rehearsal began during that preflight.

[Preflight](preflight.log) records exact versions and image identities. I verified an arm64 Docker Desktop engine on a local Unix socket, no Docker host override and zero existing kind clusters. The pinned node image and the nginx tag with the required digest and config were present. No pull or retag was needed. The runner uses a new random cluster, temporary kubeconfig and Helm directories, verifies the active context and loaded image, and restricts the HTTP probe to the in-cluster Service. I used only the supplied synthetic workload. The runbook relies on local image availability. It does not independently audit outbound network traffic.

Authorized faults covered the rejected upgrade, termination of one replica after scale-out, incomplete synthetic backup and simulated dependency outage. Stop conditions were scope escape, image mismatch, degraded traffic or readiness, failed parity, unresolved dependency loss, recovery beyond 600 seconds, recovery point beyond 60 seconds or any unapproved cost. The planned failures must be contained before proceeding. I owned the local alerts.

## Attempt 01 passed

The single run of `python tests/execution/check_service_recovery.py --authorized-local-faults` lasted 87 seconds by UTC wall clock, from 2026-12-20 12:21:34 to 12:23:01. No intervention or retry by the operator was necessary. See [events](attempt-01.jsonl), [diagnostics](attempt-01.stderr) and [time and cleanup](attempt-01.log).

| Phase | Requests | Errors | Maximum ms | Minimum ready | Responding pods | Versions sampled | Final probe |
| --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| Rollout | 34 | 0 | 142 | 2 | 4 | 21 initial, 13 next | next |
| Hotfix | 34 | 0 | 367 | 2 | 4 | 4 initial, 14 next, 16 fixed | fixed |
| Rejected hotfix | 82 | 0 | 97 | 2 | 2 | 82 fixed | fixed |
| Replica interruption | 25 | 0 | 152 | 2 | 3 | 25 fixed | fixed |

All 175 sampled requests succeeded. Four initial responses persisted into the hotfix phase. Each phase has a single final version check. Both subsequent phases served only fixed. Maximum latency includes kubectl exec. Readiness samples use Deployment ready replicas as a proxy for Service endpoints. The runbook calls for two ready endpoints. The runner does not measure EndpointSlices directly or continuously.

Helm timed out on the deliberately missing readiness path. The runner checked failed and deployed history states, alerted the lab operator and rolled back to the deployed revision. No broken responses were observed. After confirming three ready replicas it requested one pod deletion, checked the termination timestamp, raised the termination alert and waited for rollout completion. Three distinct pods served the interruption phase, including two names absent from the preceding two-pod sample. Successful rollout indicates replacement. The output does not map the deleted pod to its successor or record an explicit post-replacement ready count.

## Recovery

The synthetic state identity comparison reported zero recreated resources. Legacy and dual writes followed by two backfill passes changed two rows then zero. The initial recovery point was the completed four-row SQLite snapshot plus one file, before creating the damaged copy. The missing file and simulated dependency outage each blocked restoration. The retained independent snapshot supplied standby and both primary restores.

| Destination | Cumulative RTO seconds | RPO seconds | Rows | Files |
| --- | ---: | ---: | ---: | ---: |
| Standby | 0.066056 | 0.000405 | 4 | 1 |
| Primary | 0.133327 | 0.000405 | 4 | 1 |
| Repeated primary | 0.198752 | 0.000405 | 4 | 1 |

All passes compared ordered rows and object bytes, created the search index, verified one matching result and probed fixed through Service DNS. The repeated primary converged. No synthetic records or files were lost. The timing origin is shared across restores. RPO measures the interval from snapshot completion to simulated failure. Both limits passed for this local sample. The local SQLite checks are separate from HTTP health. They do not demonstrate that a running application reads restored data or establish production recovery times.

The runner removed `iac-824b67b2356a`. The subsequent kind inventory was empty, the dedicated temporary directory contained zero entries and Git status remained clean. No unresolved prerequisite surfaced beyond the provided environment and local socket access. The offline synthetic measures and remaining evidence gaps require separate human review.
