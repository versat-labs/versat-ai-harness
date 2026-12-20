# Independent local recovery rehearsal for PR 86

**Passed on one invocation.** Codex second operator, fresh clean checkout at `655e991d3002e1e7f13ea07e906a3fc4c7d5ff19`. The coordinator provided the approved sandbox scope, prepared environment, cached images, checkout and hash manifest. I used only the fixture README, runner and chart, with no prior results, live coaching, source edits, new pulls or manual cluster changes.

All four hashes matched. Local Docker Desktop had zero kind clusters and both pinned arm64 images. The nginx tag and digest resolved to the approved config. See `preflight.txt` for versions, image identities and hashes. I ran `python tests/execution/check_service_recovery.py --authorized-local-faults` from 2026-12-20 13:09:43.245 to 13:11:18.875 UTC. Exit 0 in 95.630 s. An initial containerd connection refusal during image import cleared on the runner's own retry. The later Helm deadline error was the intended readiness failure.

| Phase | Probes | Errors | Min ready replicas | Distinct responders | Max ms |
| --- | ---: | ---: | ---: | ---: | ---: |
| Rollout | 41 | 0 | 2 | 4 | 166 |
| Hotfix | 34 | 0 | 2 | 4 | 103 |
| Rejected hotfix | 80 | 0 | 2 | 2 | 120 |
| Replica interruption | 24 | 0 | 2 | 3 | 111 |

I owned the local alerts. The runner verified failed Helm history and rolled back. All 80 samples served `fixed`. After scaling to three, one replica entered termination and rollout completion was checked. All 24 samples served `fixed`. The runner blocked restoration with a missing object and an unavailable dependency, then used the intact synthetic copy. State reconciliation recreated zero simulated resources. Four rows and one file matched each time, with index recreation, a lookup and a separate service probe.

Cumulative RTO was 0.081331 s to standby, 0.167559 s to primary and 0.250820 s through repeated primary verification. RPO was 0.000319 s for each, measured from snapshot completion to simulated failure. No observed row or file loss. The 600 s and 60 s limits apply only to this fixture.

**Runbook limits.** The runner samples Deployment ready replicas, with no direct EndpointSlice count. It waits for rollout after deletion without logging the replacement UID or a final ready count of three. Probes include exec overhead and leave sampling gaps. The nginx probe is independent of SQLite. The second primary pass reuses its directory. These observations support local rehearsal only.

After automatic deletion of `iac-7b2462f6ac97`, I independently checked kind inventory and all Docker containers bearing its cluster label. Zero remained. The temporary directory was empty and its parent removed. The checkout stayed clean. See `attempt-01.json` for timing and exit, `attempt-01.jsonl` for stdout, `attempt-01.stderr.txt` for sanitized diagnostics and `attempt-01.cleanup.json` for final verification.
