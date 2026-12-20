# CHECK-005 — Visibility and candidate evidence

Rechecked on 2026-12-20 after integrating PR #85 into PR #86. Source `655e991d3002e1e7f13ea07e906a3fc4c7d5ff19` on Darwin arm64 with Python 3.11.4. The local input digest was `3b69db945de22ee93ec08d93cd7a120a17abecaa2adb6e22d7356fb07bc7db02` both before and after the check. [Earlier evidence](../observations.md) remains historical.

Unittest discovery under `tests/execution` passed all 17 focused tests. Private consumers retain local execution on free and paid plans. Neither a conditional step nor a self-hosted runner satisfies the restriction. Retain unrelated automation. Candidate evidence must bind current refs, baseline, release classification and the full required run. Public and internal behavior stays unchanged. This used controlled repositories and event data. Remote rulesets and unknown inherited settings require independent checks.

```text
test_private_composition (test_infrastructure_visibility.Visibility.test_private_composition) ... ok

----------------------------------------------------------------------
Ran 1 test in 0.018s

OK
test_localization_runs_for_push_and_pr_and_matches_local (test_ci.CiTests.test_localization_runs_for_push_and_pr_and_matches_local) ... ok
test_missing_baseline_does_not_launch_validation (test_ci.CiTests.test_missing_baseline_does_not_launch_validation) ... ok
test_missing_or_unverified_supervised_evidence_blocks_delivery (test_ci.CiTests.test_missing_or_unverified_supervised_evidence_blocks_delivery) ... ok
test_reference_ci_runs_full_new_and_retained_suites_and_exposes_failure (test_ci.CiTests.test_reference_ci_runs_full_new_and_retained_suites_and_exposes_failure) ... ok
test_structural_workflow_executes_baseline_and_archive_branches (test_ci.CiTests.test_structural_workflow_executes_baseline_and_archive_branches) ... ok
test_validation_failure_propagates_in_both_workflow_branches (test_ci.CiTests.test_validation_failure_propagates_in_both_workflow_branches) ... ok
test_dependency_assessment_runs_once_on_reviewed_events (test_ci.DependencyWorkflowTests.test_dependency_assessment_runs_once_on_reviewed_events) ... ok
test_shared_and_public_composition (test_ci.VisibilityCompositionTests.test_shared_and_public_composition) ... ok

----------------------------------------------------------------------
Ran 8 tests in 2.246s

OK
test_full_archive_replay_and_ref_freshness (test_private_candidate.CandidateTests.test_full_archive_replay_and_ref_freshness) ... ok
test_private_guard_requires_report_and_verifies_every_affected_dossier (test_private_candidate.CandidateTests.test_private_guard_requires_report_and_verifies_every_affected_dossier) ... ok
test_release_report_and_stale_replay (test_private_candidate.CandidateTests.test_release_report_and_stale_replay) ... ok
test_report_accepts_existing_identifier_and_version_contracts (test_private_candidate.CandidateTests.test_report_accepts_existing_identifier_and_version_contracts) ... ok
test_unavailable_dirty_partial_and_failed_results (test_private_candidate.CandidateTests.test_unavailable_dirty_partial_and_failed_results) ... ok
test_reject_missing_and_stale_for_both_report_types (test_private_candidate.DependencyEvidenceTests.test_reject_missing_and_stale_for_both_report_types) ... ok

----------------------------------------------------------------------
Ran 6 tests in 45.877s

OK
test_private (test_product_release.ProductReleaseTests.test_private) ... ok
test_public (test_product_release.ProductReleaseTests.test_public) ... ok

----------------------------------------------------------------------
Ran 2 tests in 69.225s

OK
```
