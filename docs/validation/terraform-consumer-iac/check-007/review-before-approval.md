# Operational review for issue 25

**Decision pending with the human reviewer.** The requested decision covers the Harness reference, its acceptance boundaries and the independent Codex rehearsal. The decision confers no authority to apply infrastructure, buy services, migrate Azure, promote a consumer or publish a release.

The 2026-12-20 review uses local candidate `0e7772aead157bfbb75b632a30542a04910cce57`. The [independent record](../check-004/independent-replay.md) and [measurements](../check-004/independent-measurements.json) supplement the [two earlier lab runs](../check-004/measurements.json). The approving person must decide whether the documented limits are acceptable. The second operator worked in a fresh context on the same Docker host with prepared tools. No human operator or second host is claimed.

## Independent result

The 87-second run sampled 175 requests with zero errors, at least two ready replicas per sample and a maximum probe time of 367 ms. Four of 34 hotfix requests returned the initial version. Preserve compatibility across overlapping builds and check that old replicas have drained before retiring fields. No broken response was observed. All 82 samples during rejection and 25 during replica interruption returned the fixed build. Rollout completion is indirect evidence of replacement. The runner does not trace the successor or inspect EndpointSlices directly.

The synthetic standby passed after 0.066 s. Primary restores passed at 0.133 s and 0.199 s from the same simulated failure. The measured recovery point gap was 0.000405 s. Four rows and one file matched, and the index was rebuilt. An incomplete copy and unavailable dependency both blocked restore. The lab was removed. The run required no cloud credentials or troubleshooting by the original operator.

## Decision by responsibility

| Responsible party | Observed behavior | Stop condition and required response |
| --- | --- | --- |
| Harness maintainers | The [offline checks](../check-003/observations.md) exercise pinned tools, read-only locks and explicit mock plans. The host, reviewed Python environment and Docker socket are trusted prerequisites. | Missing tools, incomplete mocks or unsafe HCL must leave readiness blocked. Restore approved inputs and rerun. Keep real credentials, subscriber data, raw plans and state out of shared reports. |
| Consumer infrastructure owner and authorized executor | The [replay](controls.txt) accepted matching synthetic plan observations and rejected a stale approval, changed destination, wrong state serial, drift gaps, lost exclusion and destructive actions without specific approval. The lab recovered an identity map in memory. | Authenticate the reviewer and observations independently. Stop writers on drift or identity mismatch. Reconcile encrypted versioned state with actual resources under exclusion and obtain a fresh approved plan. No real backend locking, restoration or apply was tested. |
| Consumer product owner | Internal use or a production target blocked automatic development deferrals. Publication alone has no operational effect. | Confirm stage, use, target, criticality and commitments before promotion. A live MVP needs production evidence. A development-only MVP may defer orchestration and recovery drills with reasons and triggers. |
| Repository administrator | A private Harness validation job blocked the synthetic visibility review even when conditional, inherited, optional or self-hosted. [Private replay](../check-005/observations.md) includes both free and paid cases. | Retain local-only validation under ADR-0024. Review inherited jobs and protections, preserve unrelated automation and restore the reviewed local machine if needed. Real GitHub settings were outside this exercise. |
| Service operator | The independent lab recorded real HTTP samples through cluster DNS, failed readiness, rollback, scale-out and replica termination. SQLite, file parity and index rebuilding were checked separately. | Stop promotion on failed health. Roll back to the previous healthy release. Keep writes fenced if data is missing, a dependency is unavailable or an objective is exceeded. Restore an independent copy and recheck before failback. |

The [runner](../../../../tests/execution/check_service_recovery.py) measures probe latency including the kubectl call. The availability sample covers one local cluster. The alert records come from the runner. A production operator must separately verify telemetry delivery, application reads of recovered data, failure across zones, recovery of a live backend and end-to-end timing including infrastructure startup. Test limits of 600 seconds RTO and 60 seconds RPO passed at the boundary and failed one second beyond each limit. Consumer objectives and retention still require owner approval.

## Provider parity and costs

| Target | Native configuration exercised with mocks | Remaining evidence |
| --- | --- | --- |
| [Azure](../../../../tests/fixtures/infrastructure/production/azure/main.tf) | VNet, separate subnets, ingress rule for TCP 443 to the DMZ | Security group attachment, outbound filtering, managed identity, AKS and Front Door |
| [Google Cloud](../../../../tests/fixtures/infrastructure/production/google/main.tf) | Custom VPC, subnets and HTTPS firewall rule targeting the edge tag | Workload tagging, routing, default egress restrictions, service accounts, GKE and Cloud CDN |
| [AWS](../../../../tests/fixtures/infrastructure/production/aws/main.tf) | VPC, subnets without automatic public IPs, edge ingress 443 and egress 8443 to the private range | Route tables, security group attachment, private data access, IAM, EKS and CloudFront |

The common outputs describe intended routes, scaling bounds, delivery, caching and service identity. The product's infrastructure owner must verify effective firewall paths, private routing, TLS, restricted egress, scaling and cache behavior on the actual target. Block rollout on public data access, unresolved exposure or unknown grants. The same service contract does not establish cloud equivalence.

The integration owner must demonstrate real subscription, withdrawal and suppression before claiming native mailing support. Use a reviewed consent store and delivery adapter if needed. CMS and search use substitute endpoints. Restore authoritative content before rebuilding search. Supabase project planning leaves native schema, access policy and independent row and object recovery to the consumer.

The [worksheet](../../../../tests/fixtures/infrastructure/README.md) uses arbitrary US-region inputs dated 2026-12-19 for two replicas, 100 GB each of storage, backup and outbound traffic. Recomputed monthly totals before support were USD 113 for Azure, 110 for Google Cloud and 111 for AWS. The illustrative transfer of USD 10, engineering of USD 3,000, overlap of USD 56.50 and reversal reserve of USD 500 total USD 3,566.50. Excluded costs include support, taxes, DNS, requests, control planes and feature gaps. Obtain actual pricing and a workload forecast before selecting a destination.

## Last safe reversal

The synthetic Azure to Google Cloud exercise held mismatched copies, reversed routing for failed health, replayed new keys and froze conflicting writes. Preserve Azure and backward-compatible schema through TTL expiry and write reconciliation. On failure freeze writes, reverse routing and compare both copies before reopening. Retire the source or remove old fields only after rollback expiry, legacy client retirement, parity and owner approval. Actual DNS, replication and failover remain untested.

## Approval requested

Confirm that the ownership model, trust assumptions, cloud gaps, illustrative costs, last safe reversal point and independent runbook evidence are acceptable for the Harness reference. Require separate live evidence from each consumer. If any limit is unacceptable, identify the control and expected evidence before closing CHECK-007.
