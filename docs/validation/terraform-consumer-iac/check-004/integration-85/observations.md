# CHECK-004 — Independent operational rehearsal

Rechecked on 2026-12-20 after integrating PR #85 into PR #86. Source `655e991d3002e1e7f13ea07e906a3fc4c7d5ff19` on Darwin arm64 with Python 3.11.4. The local input digest was `4ee861d0d83caea2c25bb2006b86aac327f44a275751cff2842673e6f336a24c` both before and after the check. [Earlier evidence](../observations.md) remains historical.

An authorized second Codex operator used a clean copy and a fresh context on the same host. The coordinator checked all four source hashes, compared the [operator report](operator-report.md) with [measurements](attempt-01.jsonl), [diagnostics](attempt-01.stderr.txt) and [cleanup](attempt-01.cleanup.json), and recomputed phase totals. See the [preflight](preflight.txt) and [attempt](attempt-01.json).

All 179 requests succeeded. Rollout mixed 21 initial and 20 next responses. Hotfix mixed 20 next and 14 fixed responses. Keep old contracts readable during overlap. All 80 failed-upgrade probes and 24 interruption probes served the fixed version. Peak sampled latency was 166 ms. A transient import failure cleared on automatic retry in the same run. The later readiness failure was intentional.

The missing copy and dependency outage blocked recovery. Standby and both primary checks matched four rows and one file inside the fixture limits. Cleanup succeeded. These are sampled local results with separate data checks. Replacement identity, final replica count and live cloud behavior remain unverified.
