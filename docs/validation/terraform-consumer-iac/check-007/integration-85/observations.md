# CHECK-007 — Operational review

Rechecked on 2026-12-20 after integrating PR #85 into PR #86. Source `655e991d3002e1e7f13ea07e906a3fc4c7d5ff19` on Darwin arm64 with Python 3.11.4. The local input digest was `c4e9442988c0d00ecbbf212a3f10b8c1b0e8c1e93354f1de9f002e1e8fa89531` both before and after the check. [Earlier evidence](../observations.md) remains historical.

The [first integrated delivery check](../../delivery-integration-before-approval.json) blocked the 21 dependent obligations pending human review. The developer approved the integrated review on 2026-12-20, including the stated limitations. All eight input digests still matched after approval. The [updated delivery check](../../delivery.json) covers the full 71 obligations.

> Aprovo o CHECK-007 da revisão integrada com essas ressalvas

The coordinator compared the previous review with the merged source. The infrastructure fixtures, Terraform adapter, infrastructure validators, operational runner, contract tests and ADRs 0029 and 0030 are unchanged from `810fa4a`. The release documentation now covers feature adoption alongside the operational decision. These are independent. No authority to operate cloud resources, migrate, purchase services or release a product follows.

| Reviewer or owner | Current observation | Required stop or remedy |
| --- | --- | --- |
| Consumer infrastructure owner | Mock plans cover Azure VNet and DMZ, Google Cloud VPC and firewall, AWS VPC and security groups, and a Supabase configuration. No live perimeter or managed-service equivalence established. | Verify actual attachment, routes, ingress, egress, identity and data privacy. Stop on unresolved access. |
| Change owner | Replayed exclusive access, drift, stale state and approval, destructive actions and changed destination. | Reconcile and obtain a newly bound plan before any authorized action. |
| Product and integration owners | First internal use removed deferrals. The synthetic list, withdrawal, substitution and dependency checks ran. Real CMS, search, consent, storage and delivery remain unverified. | Block promotion until operational controls and service evidence match the target. Recover authoritative content before rebuilding the index. |
| Repository maintainer | The mixed private workflow remains a blocker on both plans. | Preserve unrelated automation, remove Harness jobs through review and verify local candidate evidence. No hosted fallback. |
| Service operator | [Second operator](../../check-004/integration-85/operator-report.md) recorded 179 successful requests, HTTP rollback and separate row and file parity checks. One automatic import retry. No final replacement identity, multi-zone or live backend evidence. | Stop on failed health, roll back, fence writes for missing copies or dependencies and verify independent restores before failback. |
| Migration owner | The reversal fixture preserved the source, rejected mismatches and blocked conflicting writes. | Keep Azure available through TTL expiry and reconciliation. Reverse routing on failure. Retire legacy fields only after rollback expires and all clients and writes are reconciled. |

The [prior worksheet review](../observations.md) retains the assumptions, excluded charges and cloud-specific gaps. Recalculation using the unchanged synthetic inputs gave USD 113, 110 and 111 per month for Azure, Google Cloud and AWS before support, and USD 3,566.50 for migration and reversal. Require measured usage and current quotations before a decision.

Local policy replays, `test_service_contracts.py` and all eight legacy-client, rollback and pending-write combinations follow. Recovery objectives are fixture limits. The second Codex context used the same host and SQLite recovery was measured independently of nginx.

```text
Illustrative costs USD, monthly before support {'azure': 113, 'google': 110, 'aws': 111} one time 3566.50
consistent 0 Reviewed observations match. Execution requires separate authority.
missing exclusive 1 Stop and reconcile exclusive
missing scheduled_drift 1 Stop and reconcile scheduled_drift
missing pre_change_drift 1 Stop and reconcile pre_change_drift
missing reconciled 1 Stop and reconcile reconciled
missing identities_match 1 Stop and reconcile identities_match
missing authorized 1 Stop and reconcile authorized
moved state 1 Stop and reconcile serial
changed destination 1 Stop and reconcile account
expired approval 1 Stop and reconcile expired
unapproved delete 1 Stop and reconcile destructive
unapproved replace 1 Stop and reconcile destructive
unrestricted access 1 Stop and reconcile network or access
first internal use ['reassess first use or reactivation'] deferrals {}
private jobs blocked in all five cases
RTO/RPO in seconds (600, 60) True
RTO/RPO in seconds (601, 60) False
RTO/RPO in seconds (600, 61) False
test_integrations (test_service_contracts.ServiceTests.test_integrations) ... ok
test_per_cloud (test_service_contracts.ServiceTests.test_per_cloud) ... ok
test_recovery_boundaries (test_service_contracts.ServiceTests.test_recovery_boundaries) ... {"state": "restored", "recreated": 0}
{"missing_backup": "blocked", "dependency_outage": "blocked", "owner": "lab-operator", "contingency": "independent copy"}
{"destination": "standby", "rto_seconds": 0.0015699999930802733, "rpo_seconds": 0.0003890420193783939, "rows": 4, "files": 1}
{"destination": "primary", "rto_seconds": 0.0029518329829443246, "rpo_seconds": 0.0003890420193783939, "rows": 4, "files": 1}
{"destination": "primary", "rto_seconds": 0.004212500003632158, "rpo_seconds": 0.0003890420193783939, "rows": 4, "files": 1}
ok
test_reverse_and_reconcile (test_service_contracts.ServiceTests.test_reverse_and_reconcile) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.022s

OK
legacy, rollback, pending (True, True, True) removable False
legacy, rollback, pending (True, True, False) removable False
legacy, rollback, pending (True, False, True) removable False
legacy, rollback, pending (True, False, False) removable False
legacy, rollback, pending (False, True, True) removable False
legacy, rollback, pending (False, True, False) removable False
legacy, rollback, pending (False, False, True) removable False
legacy, rollback, pending (False, False, False) removable True
```
