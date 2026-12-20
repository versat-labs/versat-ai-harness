# Independent operator handoff

**Replayed on 2026-12-20.** The developer expressly approved an independent Codex agent as the second operator. Human operational review remains separate. This was a new agent context on the same local Docker host with a clean checkout, verified tools and cached images. The operator received the maintained runbook, its dependencies, the checksum list and the handoff below. No prior results or implementation conversation were supplied.

The [operator report](independent/operator-report.md), [raw events](independent/attempt-01.jsonl) and [checked summary](independent-measurements.json) record the single 87-second run. The initial sandbox preflight lacked Docker socket access. The authorized local preflight then succeeded before cluster creation. All five operator evidence hashes and four lab input hashes matched. Independent inspection confirmed 175 successful requests across four phases, the deliberate Helm failure, rollback, standby restore, two primary restores and cleanup. The reviewed checkout stayed clean and the CHECK-004 input digest matched before and after.

Four of 34 hotfix samples still returned the initial version. No sample returned the broken build. The final probes observed the intended build, and all 107 subsequent requests returned the fixed version. Multiple serving versions require backward compatibility until old workloads have drained. Deployment ready counts are sampled proxies for endpoints. Rollout completion and responding pod names support replacement but do not identify a one-to-one successor.

## Original handoff

A developer unfamiliar with the service should use the [maintained runbook](../../../../tests/fixtures/infrastructure/README.md) alone on a clean reviewed checkout. Verify the inputs before the authorized rehearsal.

```sh
shasum -a 256 -c docs/validation/terraform-consumer-iac/check-004/lab.sha256
```

Retain a separate sanitized observation for each attempt, including any failure or interruption. Record the operator, reviewed revision, UTC window, local authorization, tool versions, image identities, cluster isolation, stop conditions and cleanup. Preserve each traffic phase's request and error counts, latency, readiness, version distribution, failed hotfix, alert, rollback and replica replacement. Record the initial recovery point, missing copy and dependency outage, contingency, standby and primary timings, parity, rebuilt index and convergence. Identify any required intervention or undisclosed prerequisite.

A separate human reviewer should compare the [operational review](../check-007/observations.md), service worksheet and independent evidence. Confirm the assumptions, gaps and last safe rollback point or document corrective work. Reassess CHECK-004 and CHECK-007 against current inputs before closing either finding.
