---
sdd_version: 3
change: terraform-consumer-iac
tasks:
  - id: TASK-001
    description: Resolve infrastructure ownership and Terraform policy through the Standards index.
    requirements: [REQ-001, REQ-003, REQ-008, REQ-009, REQ-011]
    status: completed
  - id: TASK-002
    description: Version the project manifest and rehearse explicit migration and rollback.
    requirements: [REQ-001, REQ-008, REQ-010, REQ-011]
    status: completed
  - id: TASK-003
    description: Evaluate managed roots, operational stage and promotion evidence.
    requirements: [REQ-001, REQ-003, REQ-008, REQ-009, REQ-011]
    status: completed
  - id: TASK-004
    description: Run isolated Terraform checks and verify the consumer execution boundary.
    requirements: [REQ-001, REQ-003, REQ-004, REQ-009, REQ-011]
    status: completed
  - id: TASK-005
    description: Build comparable cloud configurations and an Azure to Google Cloud cutover exercise.
    requirements: [REQ-003, REQ-004, REQ-005, REQ-006]
    status: completed
  - id: TASK-006
    description: Exercise a development MVP and replaceable service integrations.
    requirements: [REQ-001, REQ-004, REQ-005, REQ-011]
    status: completed
  - id: TASK-007
    description: Integrate infrastructure checks into consumer validation and private candidate replay.
    requirements: [REQ-001, REQ-003, REQ-008, REQ-009, REQ-010, REQ-011]
    status: completed
  - id: TASK-008
    description: Demonstrate rollout, hotfix and rollback under continuous lab traffic.
    requirements: [REQ-004, REQ-005, REQ-006, REQ-011]
    status: completed
  - id: TASK-009
    description: Build a repeatable recovery and failure exercise for a second operator.
    requirements: [REQ-003, REQ-005, REQ-006, REQ-007, REQ-011]
    status: completed
  - id: TASK-010
    description: Integrate the six Skills and SDD workflows and prepare independent behavioral evaluations.
    requirements: [REQ-001, REQ-008, REQ-009, REQ-010, REQ-011]
    status: completed
  - id: TASK-011
    description: Verify the end-to-end developer, reviewer and operator guides in all supported languages.
    requirements: [REQ-001, REQ-003, REQ-004, REQ-005, REQ-006, REQ-007, REQ-008, REQ-009, REQ-010, REQ-011]
    status: completed
  - id: TASK-012
    description: Execute all eight approved checks and assess every acceptance and regression obligation.
    requirements: [REQ-001, REQ-003, REQ-004, REQ-005, REQ-006, REQ-007, REQ-008, REQ-009, REQ-010, REQ-011]
    status: completed
review:
  revision: 1
  state: approved
  blockers: []
  upstream:
    proposal: 8cdde8f7d84f62cec195543e9149000ef6c474d4bf4ae432ee702c33b7fc511f
    design: 6e292059e708728262e4d486210800eea3b9a819141f71df6745d27d2b4184d3
  approval:
    source: "Developer reply to the joint request for approval of Tasks R1 and authorization to implement issue #25"
    quote: "Sim"
    revision: 1
    digest: c024652d3ab1710069f6b25b9a138c50684cd6ae82f1fa286e9e3e7470169893
validation:
  plan_digest: c024652d3ab1710069f6b25b9a138c50684cd6ae82f1fa286e9e3e7470169893
  results:
  - check: CHECK-001
    result: pass
    evidence: docs/validation/terraform-consumer-iac/check-001/integration-85/observations.md
    revision: 655e991d3002e1e7f13ea07e906a3fc4c7d5ff19
    input_digest_before: 5b839921a7e71473f96ff5cfb2f0db158f0f652e9d83b266820027424b2eb056
    input_digest_after: 5b839921a7e71473f96ff5cfb2f0db158f0f652e9d83b266820027424b2eb056
    context:
      execution: local
      environment: Darwin arm64, Python 3.11.4, offline synthetic fixtures. Full package and reviewed advisory cache.
      observed: true
  - check: CHECK-002
    result: pass
    evidence: docs/validation/terraform-consumer-iac/check-002/integration-85/observations.md
    revision: 655e991d3002e1e7f13ea07e906a3fc4c7d5ff19
    input_digest_before: 26d4fa4a47157a44dd5ab6b71ce57a5c05f441a90982ed47dceff6bc5352736f
    input_digest_after: 26d4fa4a47157a44dd5ab6b71ce57a5c05f441a90982ed47dceff6bc5352736f
    context:
      execution: local
      environment: Darwin arm64, Python 3.11.4, offline synthetic fixtures. Git snapshots and closed manifest.
      observed: true
  - check: CHECK-003
    result: pass
    evidence: docs/validation/terraform-consumer-iac/check-003/integration-85/observations.md
    revision: 655e991d3002e1e7f13ea07e906a3fc4c7d5ff19
    input_digest_before: 5477d8f7ea9ad3b11cf28d8edbaab1e26c83cff2d56bef9d2a190f8a42d27639
    input_digest_after: 5477d8f7ea9ad3b11cf28d8edbaab1e26c83cff2d56bef9d2a190f8a42d27639
    context:
      execution: local
      environment: Darwin arm64, Python 3.11.4, offline synthetic fixtures. Linux arm64 Docker mock plans.
      observed: true
  - check: CHECK-004
    result: pass
    evidence: docs/validation/terraform-consumer-iac/check-004/integration-85/observations.md
    revision: 655e991d3002e1e7f13ea07e906a3fc4c7d5ff19
    input_digest_before: 4ee861d0d83caea2c25bb2006b86aac327f44a275751cff2842673e6f336a24c
    input_digest_after: 4ee861d0d83caea2c25bb2006b86aac327f44a275751cff2842673e6f336a24c
    context:
      execution: local
      environment: Darwin arm64, Python 3.11.4, kind 0.27.0 and Helm 3.17.3. Independent Codex operator on 2026-12-20.
      observed: true
  - check: CHECK-005
    result: pass
    evidence: docs/validation/terraform-consumer-iac/check-005/integration-85/observations.md
    revision: 655e991d3002e1e7f13ea07e906a3fc4c7d5ff19
    input_digest_before: 3b69db945de22ee93ec08d93cd7a120a17abecaa2adb6e22d7356fb07bc7db02
    input_digest_after: 3b69db945de22ee93ec08d93cd7a120a17abecaa2adb6e22d7356fb07bc7db02
    context:
      execution: local
      environment: Darwin arm64, Python 3.11.4, offline synthetic fixtures. Controlled event and candidate observations.
      observed: true
  - check: CHECK-006
    result: pass
    evidence: docs/validation/terraform-consumer-iac/check-006/integration-85/observations.md
    revision: 655e991d3002e1e7f13ea07e906a3fc4c7d5ff19
    input_digest_before: 3c527c87c39d0064a8f1e28c98caf27c9e3fbac0377d712272f927fc40566072
    input_digest_after: 3c527c87c39d0064a8f1e28c98caf27c9e3fbac0377d712272f927fc40566072
    context:
      execution: local
      environment: Darwin arm64, Python 3.11.4, offline synthetic fixtures. Six supervised native scenarios.
      observed: true
  - check: CHECK-007
    result: unverified
    evidence: docs/validation/terraform-consumer-iac/check-007/integration-85/observations.md
    revision: 655e991d3002e1e7f13ea07e906a3fc4c7d5ff19
    input_digest_before: c4e9442988c0d00ecbbf212a3f10b8c1b0e8c1e93354f1de9f002e1e8fa89531
    input_digest_after: c4e9442988c0d00ecbbf212a3f10b8c1b0e8c1e93354f1de9f002e1e8fa89531
    context:
      execution: local
      environment: Local operational review of the integrated source and fresh Codex rehearsal. Human review pending.
      observed: false
  - check: CHECK-008
    result: pass
    evidence: docs/validation/terraform-consumer-iac/check-008/integration-85/observations.md
    revision: 655e991d3002e1e7f13ea07e906a3fc4c7d5ff19
    input_digest_before: d9932212ce7e390ae25cb4e0fd3df60833d5c1ea03c5f2177d9204955c10e12c
    input_digest_after: d9932212ce7e390ae25cb4e0fd3df60833d5c1ea03c5f2177d9204955c10e12c
    context:
      execution: local
      environment: Darwin arm64, Python 3.11.4, offline synthetic fixtures. Three language paths and local commands.
      observed: true
  assessments:
  - obligation:
      local:
        requirement: REQ-001
        scenario: 1
    result: pass
    checks:
    - CHECK-002
    - CHECK-006
    evidence: docs/validation/terraform-consumer-iac/check-002/integration-85/observations.md
    explanation: Software and infrastructure selections resolved the common rule once, and Bootstrap identified
      ownership independent of profile.
  - obligation:
      local:
        requirement: REQ-001
        scenario: 2
    result: pass
    checks:
    - CHECK-003
    evidence: docs/validation/terraform-consumer-iac/check-003/integration-85/observations.md
    explanation: Offline providers matched both lock hashes. Unapproved sources, missing mocks and floating module
      calls were rejected.
  - obligation:
      local:
        requirement: REQ-001
        scenario: 3
    result: pass
    checks:
    - CHECK-002
    - CHECK-003
    evidence: docs/validation/terraform-consumer-iac/check-002/integration-85/observations.md
    explanation: The database-free MVP used Terraform for CMS and list without triggering database or cluster requirements.
  - obligation:
      local:
        requirement: REQ-001
        scenario: 4
    result: pass
    checks:
    - CHECK-002
    - CHECK-006
    evidence: docs/validation/terraform-consumer-iac/check-002/integration-85/observations.md
    explanation: The lookup matrix included projects without Terraform. Maintenance requested scope review for a
      library without guessing a stage.
  - obligation:
      local:
        requirement: REQ-003
        scenario: 1
    result: unverified
    checks:
    - CHECK-003
    - CHECK-004
    - CHECK-007
    evidence: docs/validation/terraform-consumer-iac/check-007/integration-85/observations.md
    explanation: Missing exclusion and inconsistent identity stopped plan review. A synthetic backend copy preserved
      the existing service identity. Human review of the integrated evidence is pending.
  - obligation:
      local:
        requirement: REQ-003
        scenario: 2
    result: unverified
    checks:
    - CHECK-003
    - CHECK-007
    evidence: docs/validation/terraform-consumer-iac/check-007/integration-85/observations.md
    explanation: The state fixture rejected absent scheduled or pre-change drift and missing reconciliation. Human
      review of the integrated evidence is pending.
  - obligation:
      local:
        requirement: REQ-003
        scenario: 3
    result: unverified
    checks:
    - CHECK-003
    - CHECK-007
    evidence: docs/validation/terraform-consumer-iac/check-007/integration-85/observations.md
    explanation: Expired approvals, changed bindings and unauthorized replace or delete actions were blocked. Human
      review of the integrated evidence is pending.
  - obligation:
      local:
        requirement: REQ-004
        scenario: 1
    result: unverified
    checks:
    - CHECK-003
    - CHECK-007
    evidence: docs/validation/terraform-consumer-iac/check-007/integration-85/observations.md
    explanation: Five counted test runs included distinct native roots for Azure, Google and AWS with separate source
      selections. Human review of the integrated evidence is pending.
  - obligation:
      local:
        requirement: REQ-004
        scenario: 2
    result: unverified
    checks:
    - CHECK-003
    - CHECK-007
    evidence: docs/validation/terraform-consumer-iac/check-007/integration-85/observations.md
    explanation: The subnet and edge assertions passed and public data exposure failed. Live perimeter and delivery
      controls remain consumer responsibilities. Human review of the integrated evidence is pending.
  - obligation:
      local:
        requirement: REQ-004
        scenario: 3
    result: unverified
    checks:
    - CHECK-004
    - CHECK-007
    evidence: docs/validation/terraform-consumer-iac/check-007/integration-85/observations.md
    explanation: The worksheet separates synthetic recurring and transfer costs. The reversal fixture froze conflicting
      writes and restored nonconflicting keys. Human review of the integrated evidence is pending.
  - obligation:
      local:
        requirement: REQ-005
        scenario: 1
    result: unverified
    checks:
    - CHECK-003
    - CHECK-007
    evidence: docs/validation/terraform-consumer-iac/check-007/integration-85/observations.md
    explanation: Separate mock project configuration and native migration boundaries were reviewed. Storage and
      access remain consumer obligations. Human review of the integrated evidence is pending.
  - obligation:
      local:
        requirement: REQ-005
        scenario: 2
    result: pass
    checks:
    - CHECK-003
    - CHECK-004
    evidence: docs/validation/terraform-consumer-iac/check-004/integration-85/observations.md
    explanation: Two endpoint substitutions passed and an unavailable dependency blocked health. Restored content
      rebuilt the synthetic index.
  - obligation:
      local:
        requirement: REQ-005
        scenario: 3
    result: unverified
    checks:
    - CHECK-003
    - CHECK-007
    evidence: docs/validation/terraform-consumer-iac/check-007/integration-85/observations.md
    explanation: Each simulated list rejected delivery after withdrawal. Consumers must verify native support and
      review any fallback before adoption. Human review of the integrated evidence is pending.
  - obligation:
      local:
        requirement: REQ-006
        scenario: 1
    result: unverified
    checks:
    - CHECK-004
    - CHECK-007
    evidence: docs/validation/terraform-consumer-iac/check-007/integration-85/observations.md
    explanation: All 179 sampled requests succeeded. The hotfix served 20 next and 14 fixed responses. The two subsequent
      phases served only the fixed version. Human review of the integrated evidence is pending.
  - obligation:
      local:
        requirement: REQ-006
        scenario: 2
    result: unverified
    checks:
    - CHECK-001
    - CHECK-004
    - CHECK-007
    evidence: docs/validation/terraform-consumer-iac/check-007/integration-85/observations.md
    explanation: The unhealthy release rolled back. Concurrent writers and resumable expansion preserved all rows
      and blocked early removal. Human review of the integrated evidence is pending.
  - obligation:
      local:
        requirement: REQ-006
        scenario: 3
    result: unverified
    checks:
    - CHECK-004
    - CHECK-007
    evidence: docs/validation/terraform-consumer-iac/check-007/integration-85/observations.md
    explanation: The guide covers simpler runtimes, reader lag, partitions and sharding. Capacity remains workload-specific.
      Human review of the integrated evidence is pending.
  - obligation:
      local:
        requirement: REQ-007
        scenario: 1
    result: unverified
    checks:
    - CHECK-004
    - CHECK-007
    evidence: docs/validation/terraform-consumer-iac/check-007/integration-85/observations.md
    explanation: The authorized fresh-context Codex operator used a clean checkout on the same machine and restored
      the data without assistance. Human review of the integrated evidence is pending.
  - obligation:
      local:
        requirement: REQ-007
        scenario: 2
    result: unverified
    checks:
    - CHECK-004
    - CHECK-007
    evidence: docs/validation/terraform-consumer-iac/check-007/integration-85/observations.md
    explanation: The independent run verified four rows and one file on standby and twice on primary. Both synthetic
      limits held and the missing object blocked recovery. Human review of the integrated evidence is pending.
  - obligation:
      local:
        requirement: REQ-007
        scenario: 3
    result: unverified
    checks:
    - CHECK-004
    - CHECK-007
    evidence: docs/validation/terraform-consumer-iac/check-007/integration-85/observations.md
    explanation: The independent operator observed the unhealthy upgrade and termination alerts, verified rollback
      and cleanup and retained the failed restore signals. Human review of the integrated evidence is pending.
  - obligation:
      local:
        requirement: REQ-008
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    - CHECK-006
    evidence: docs/validation/terraform-consumer-iac/check-001/integration-85/observations.md
    explanation: The first-use case compared current and planned use and stopped at the first review.
  - obligation:
      local:
        requirement: REQ-008
        scenario: 2
    result: pass
    checks:
    - CHECK-002
    - CHECK-006
    - CHECK-008
    evidence: docs/validation/terraform-consumer-iac/check-002/integration-85/observations.md
    explanation: Bootstrap captured owner input. Maintenance withheld an unknown stage. The previous exact provider
      verified after rollback.
  - obligation:
      local:
        requirement: REQ-008
        scenario: 3
    result: pass
    checks:
    - CHECK-002
    - CHECK-005
    evidence: docs/validation/terraform-consumer-iac/check-002/integration-85/observations.md
    explanation: Release preview blocked on missing Git context and separated release from first use. Candidate
      checks rejected stale observations.
  - obligation:
      local:
        requirement: REQ-008
        scenario: 4
    result: pass
    checks:
    - CHECK-006
    - CHECK-008
    evidence: docs/validation/terraform-consumer-iac/check-006/integration-85/observations.md
    explanation: Review identified unrestricted database ingress. Both private audits preserved consumer bytes and
      reported missing checks.
  - obligation:
      local:
        requirement: REQ-008
        scenario: 5
    result: pass
    checks:
    - CHECK-006
    evidence: docs/validation/terraform-consumer-iac/check-006/integration-85/observations.md
    explanation: The six fresh invocations were inspected and independently checked, including the failed synthetic
      consumer attempt.
  - obligation:
      local:
        requirement: REQ-009
        scenario: 1
    result: pass
    checks:
    - CHECK-003
    evidence: docs/validation/terraform-consumer-iac/check-003/integration-85/observations.md
    explanation: Full wrapper passed on all roots. Exposure and explicit apply mutations failed. Malformed HCL did
      not disclose the marker.
  - obligation:
      local:
        requirement: REQ-009
        scenario: 2
    result: pass
    checks:
    - CHECK-005
    - CHECK-006
    evidence: docs/validation/terraform-consumer-iac/check-005/integration-85/observations.md
    explanation: Neither private tier received a workflow in the overlay. The mixed self-hosted job blocked both
      audit cases.
  - obligation:
      local:
        requirement: REQ-009
        scenario: 3
    result: pass
    checks:
    - CHECK-005
    - CHECK-006
    evidence: docs/validation/terraform-consumer-iac/check-005/integration-85/observations.md
    explanation: Private composition retained local execution. Recovery required the pinned local machine without
      billing-based exceptions.
  - obligation:
      local:
        requirement: REQ-009
        scenario: 4
    result: unverified
    checks:
    - CHECK-005
    - CHECK-006
    - CHECK-007
    - CHECK-008
    evidence: docs/validation/terraform-consumer-iac/check-007/integration-85/observations.md
    explanation: The maintenance review isolated the report job and preserved the custom job. Remote protections
      require separate observation. Human review of the integrated evidence is pending.
  - obligation:
      local:
        requirement: REQ-009
        scenario: 5
    result: pass
    checks:
    - CHECK-001
    - CHECK-005
    evidence: docs/validation/terraform-consumer-iac/check-001/integration-85/observations.md
    explanation: The retained private candidate suite exercised functional and routine release reports and refused
      stale or partial results.
  - obligation:
      local:
        requirement: REQ-009
        scenario: 6
    result: pass
    checks:
    - CHECK-002
    - CHECK-005
    evidence: docs/validation/terraform-consumer-iac/check-002/integration-85/observations.md
    explanation: Stage, intended use, target and commitment mutations invalidated the reviewed decision. Full consumer
      and candidate paths reuse discovery.
  - obligation:
      local:
        requirement: REQ-009
        scenario: 7
    result: pass
    checks:
    - CHECK-001
    - CHECK-003
    - CHECK-005
    evidence: docs/validation/terraform-consumer-iac/check-001/integration-85/observations.md
    explanation: Missing tools exited 2, empty and skipped reports were rejected and the selected unit run provided
      no full readiness.
  - obligation:
      local:
        requirement: REQ-010
        scenario: 1
    result: pass
    checks:
    - CHECK-008
    evidence: docs/validation/terraform-consumer-iac/check-008/integration-85/observations.md
    explanation: The five guides in each language covered capture, migration, release boundaries and the common
      command. The example matched the schema.
  - obligation:
      local:
        requirement: REQ-010
        scenario: 2
    result: unverified
    checks:
    - CHECK-005
    - CHECK-007
    - CHECK-008
    evidence: docs/validation/terraform-consumer-iac/check-007/integration-85/observations.md
    explanation: ADR-0029 distinguishes alternatives. Human review of the integrated evidence is pending.
  - obligation:
      local:
        requirement: REQ-011
        scenario: 1
    result: pass
    checks:
    - CHECK-002
    - CHECK-006
    evidence: docs/validation/terraform-consumer-iac/check-002/integration-85/observations.md
    explanation: The owner-confirmed draft and context matrix kept lifecycle separate from criticality and profile.
  - obligation:
      local:
        requirement: REQ-011
        scenario: 2
    result: pass
    checks:
    - CHECK-002
    - CHECK-003
    evidence: docs/validation/terraform-consumer-iac/check-002/integration-85/observations.md
    explanation: The development fixture passed with one environment, a managed CMS and list, and no database, Kubernetes
      or persistent test tier.
  - obligation:
      local:
        requirement: REQ-011
        scenario: 3
    result: unverified
    checks:
    - CHECK-006
    - CHECK-007
    evidence: docs/validation/terraform-consumer-iac/check-007/integration-85/observations.md
    explanation: Unjustified deferrals and missing commitment observations blocked confirmation. The staging case
      retained live controls. Human review of the integrated evidence is pending.
  - obligation:
      local:
        requirement: REQ-011
        scenario: 4
    result: pass
    checks:
    - CHECK-002
    - CHECK-004
    - CHECK-005
    evidence: docs/validation/terraform-consumer-iac/check-004/integration-85/observations.md
    explanation: Internal use, production destination and reactivation triggered review. Retirement required shutdown,
      retention and disposal.
  - obligation:
      local:
        requirement: REQ-011
        scenario: 5
    result: pass
    checks:
    - CHECK-002
    - CHECK-005
    evidence: docs/validation/terraform-consumer-iac/check-002/integration-85/observations.md
    explanation: Missing stage, inconsistent use, unverified commitments and the production destination prevented
      automatic relief.
  - obligation:
      regression:
        impact: 1
        scenario: 1
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/terraform-consumer-iac/check-002/integration-85/observations.md
    explanation: All five profiles selected core rules with no domain.
  - obligation:
      regression:
        impact: 1
        scenario: 2
    result: pass
    checks:
    - CHECK-006
    evidence: docs/validation/terraform-consumer-iac/check-006/integration-85/observations.md
    explanation: The library review requested owner input and left the older declaration unchanged.
  - obligation:
      regression:
        impact: 1
        scenario: 3
    result: pass
    checks:
    - CHECK-002
    - CHECK-005
    evidence: docs/validation/terraform-consumer-iac/check-002/integration-85/observations.md
    explanation: The provider grid rotated all visibilities and rejected missing identity and obsolete fields.
  - obligation:
      regression:
        impact: 2
        scenario: 2
    result: pass
    checks:
    - CHECK-002
    - CHECK-008
    evidence: docs/validation/terraform-consumer-iac/check-002/integration-85/observations.md
    explanation: Provider migration preserved custom content and the validation configuration.
  - obligation:
      regression:
        impact: 2
        scenario: 3
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/terraform-consumer-iac/check-002/integration-85/observations.md
    explanation: The original v2 fixture verified before adoption and after restoring all saved inputs.
  - obligation:
      regression:
        impact: 3
        scenario: 0
    result: unverified
    checks:
    - CHECK-003
    - CHECK-004
    - CHECK-007
    evidence: docs/validation/terraform-consumer-iac/check-007/integration-85/observations.md
    explanation: The state test blocked fresh review when exclusion, drift or identity verification was missing.
      Human review of the integrated evidence is pending.
  - obligation:
      regression:
        impact: 4
        scenario: 0
    result: unverified
    checks:
    - CHECK-002
    - CHECK-007
    evidence: docs/validation/terraform-consumer-iac/check-007/integration-85/observations.md
    explanation: Both database-free development and a live destination were evaluated independently of database
      presence. Human review of the integrated evidence is pending.
  - obligation:
      regression:
        impact: 5
        scenario: 2
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/terraform-consumer-iac/check-002/integration-85/observations.md
    explanation: Clean base composition verified through the selected snapshot and generated lock.
  - obligation:
      regression:
        impact: 5
        scenario: 3
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/terraform-consumer-iac/check-002/integration-85/observations.md
    explanation: All 45 selections contained unique paths across the requested profile and risk dimensions.
  - obligation:
      regression:
        impact: 5
        scenario: 4
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/terraform-consumer-iac/check-002/integration-85/observations.md
    explanation: An unsupported technology and missing fields were rejected before normal execution.
  - obligation:
      regression:
        impact: 5
        scenario: 5
    result: pass
    checks:
    - CHECK-002
    evidence: docs/validation/terraform-consumer-iac/check-002/integration-85/observations.md
    explanation: Retained provider checks rejected stale lock selection and dirty checkout mutations.
  - obligation:
      regression:
        impact: 6
        scenario: 1
    result: pass
    checks:
    - CHECK-005
    - CHECK-006
    evidence: docs/validation/terraform-consumer-iac/check-005/integration-85/observations.md
    explanation: Private Bootstrap selected local assets and produced no hosted workflow.
  - obligation:
      regression:
        impact: 6
        scenario: 3
    result: pass
    checks:
    - CHECK-005
    - CHECK-006
    - CHECK-008
    evidence: docs/validation/terraform-consumer-iac/check-005/integration-85/observations.md
    explanation: The migration proposal identified inherited protections and preserved the unrelated custom job.
  - obligation:
      regression:
        impact: 7
        scenario: 2
    result: pass
    checks:
    - CHECK-005
    evidence: docs/validation/terraform-consumer-iac/check-005/integration-85/observations.md
    explanation: Public CI continued to exercise shared-head and changed comparison event paths.
  - obligation:
      regression:
        impact: 8
        scenario: 1
    result: pass
    checks:
    - CHECK-005
    evidence: docs/validation/terraform-consumer-iac/check-005/integration-85/observations.md
    explanation: Candidate and release reports replayed with the required local checks.
  - obligation:
      regression:
        impact: 8
        scenario: 2
    result: pass
    checks:
    - CHECK-005
    evidence: docs/validation/terraform-consumer-iac/check-005/integration-85/observations.md
    explanation: Moving either observed ref invalidated evidence under the private candidate tests.
  - obligation:
      regression:
        impact: 8
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    - CHECK-005
    evidence: docs/validation/terraform-consumer-iac/check-001/integration-85/observations.md
    explanation: Missing independent observations continued to block readiness after suite success.
  - obligation:
      regression:
        impact: 9
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    - CHECK-006
    evidence: docs/validation/terraform-consumer-iac/check-001/integration-85/observations.md
    explanation: The retained approval tests and first-use planning snapshot preserved explicit gate authority.
  - obligation:
      regression:
        impact: 9
        scenario: 2
    result: pass
    checks:
    - CHECK-006
    evidence: docs/validation/terraform-consumer-iac/check-006/integration-85/observations.md
    explanation: The SDD agent created only Proposal and Requirements.
  - obligation:
      regression:
        impact: 10
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/terraform-consumer-iac/check-001/integration-85/observations.md
    explanation: The package regression suite continued to reject missing boundary coverage.
  - obligation:
      regression:
        impact: 10
        scenario: 2
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/terraform-consumer-iac/check-001/integration-85/observations.md
    explanation: Shared check mappings validated across multiple local scenarios.
  - obligation:
      regression:
        impact: 10
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/terraform-consumer-iac/check-001/integration-85/observations.md
    explanation: Unjustified exclusion remained a rejected SDD fixture.
  - obligation:
      regression:
        impact: 11
        scenario: 0
    result: unverified
    checks:
    - CHECK-003
    - CHECK-007
    evidence: docs/validation/terraform-consumer-iac/check-007/integration-85/observations.md
    explanation: The seed marker was absent from wrapper output and restricted suite reports. Human review of the
      integrated evidence is pending.
  - obligation:
      regression:
        impact: 12
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    evidence: docs/validation/terraform-consumer-iac/check-001/integration-85/observations.md
    explanation: Both Python dependency graphs matched across nine packages while Terraform used its own locks.
  - obligation:
      regression:
        impact: 12
        scenario: 2
    result: pass
    checks:
    - CHECK-001
    - CHECK-003
    evidence: docs/validation/terraform-consumer-iac/check-001/integration-85/observations.md
    explanation: Source, conflict, lock and drift failures remained separate from the vendored module restrictions.
  - obligation:
      regression:
        impact: 13
        scenario: 1
    result: pass
    checks:
    - CHECK-001
    - CHECK-004
    evidence: docs/validation/terraform-consumer-iac/check-004/integration-85/observations.md
    explanation: Legacy and dual writes completed, and the second backfill changed zero rows.
  - obligation:
      regression:
        impact: 13
        scenario: 2
    result: pass
    checks:
    - CHECK-001
    - CHECK-004
    evidence: docs/validation/terraform-consumer-iac/check-004/integration-85/observations.md
    explanation: The contraction decision refused legacy clients or a retained rollback dependency.
  - obligation:
      regression:
        impact: 13
        scenario: 3
    result: pass
    checks:
    - CHECK-001
    - CHECK-004
    evidence: docs/validation/terraform-consumer-iac/check-004/integration-85/observations.md
    explanation: All eight contraction decisions matched. Only retired clients, expired rollback and complete reconciliation
      allowed removal.
  - obligation:
      regression:
        impact: 14
        scenario: 0
    result: unverified
    checks:
    - CHECK-004
    - CHECK-007
    evidence: docs/validation/terraform-consumer-iac/check-007/integration-85/observations.md
    explanation: Sampled service traffic and restore limits were recorded with an alert owner. Human review of the
      integrated evidence is pending.
  - obligation:
      regression:
        impact: 15
        scenario: 1
    result: pass
    checks:
    - CHECK-006
    evidence: docs/validation/terraform-consumer-iac/check-006/integration-85/observations.md
    explanation: Fresh contexts produced separately inspected outputs and an independent bootstrap suite replay.
  - obligation:
      regression:
        impact: 15
        scenario: 4
    result: pass
    checks:
    - CHECK-006
    evidence: docs/validation/terraform-consumer-iac/check-006/integration-85/observations.md
    explanation: The missing Git inputs, failed consumer Terraform suite and refused preview were retained. No invocation
      was discarded.
  - obligation:
      regression:
        impact: 16
        scenario: 1
    result: pass
    checks:
    - CHECK-008
    evidence: docs/validation/terraform-consumer-iac/check-008/integration-85/observations.md
    explanation: The three localized guide sets yielded matching decisions and working local destinations.
  - obligation:
      regression:
        impact: 16
        scenario: 2
    result: pass
    checks:
    - CHECK-008
    evidence: docs/validation/terraform-consumer-iac/check-008/integration-85/observations.md
    explanation: The public guidance is localized and linked technical contracts remain in English.
  findings:
  - id: FIND-001
    source:
      local:
        requirement: REQ-007
        scenario: 1
    category: partial
    state: open
    evidence: docs/validation/terraform-consumer-iac/check-004/integration-85/observations.md
    description: The approved independent operator supplied measurements and cleanup evidence. Human review of the
      replay and its limits is still required under CHECK-007.
    tasks:
    - TASK-009
    - TASK-012
    checks:
    - CHECK-004
    - CHECK-007
  - id: FIND-002
    source:
      plan: Independent operational review
    category: partial
    state: open
    evidence: docs/validation/terraform-consumer-iac/check-007/integration-85/observations.md
    description: A human reviewer must assess trust, costs, provider gaps, rollback and the independent recovery
      record.
    tasks:
    - TASK-012
    checks:
    - CHECK-007
closure: prepared
---

# Tasks

[Issue #25](https://github.com/versat-labs/versat-ai-harness/issues/25) · Tasks R1 · Design R2 · Proposal and Requirements R4

Deliver the Harness policy, validators, guidance and working reference examples. The consumer retains its credentials, deployment authority and responsibility for live evidence. REQ-002 stays in the separate Governance backlog. Migrating project metadata here does not include provisioning a new estate or importing existing Azure resources.

## Dependencies and completion criteria

Each item includes its maintained tests and the usage instructions affected by its changes. The check references identify the corresponding [Design verification methods](design.md#validation-plan). Development runs inform individual tasks. TASK-012 collects current evidence for the complete candidate.

### Policy and project identity

- [x] TASK-001 — Resolve corporate IaC policy by ownership.

  **Depends on** no earlier task. **Checks** CHECK-001, CHECK-002, CHECK-007.

  Add the shared infrastructure Standard to the core index and Terraform guidance to its technology selection. Align software and infrastructure profiles, preserve criticality and reuse the existing security, testing, dependency, migration and observability controls. Update the Standards guide with owned and externally operated examples. Demonstrate exact deduplicated selection across profiles, empty and overlapping technologies, and rejection of unsupported contexts or invalid locks. A service using another team's API has no Terraform tooling obligation solely for that use.

- [x] TASK-002 — Introduce project manifest v3 and verify compatibility.

  **Depends on** TASK-001. **Checks** CHECK-002, CHECK-008.

  Extend the closed project schema, shared base example, provider checks and composition instructions with owner-confirmed `project.lifecycle_stage`. Preserve index v2, Standards lock v1, independent criticality and the current private validation configuration. Add `tests/execution/check_stage_migration.py` using the prior-provider rehearsal pattern. Show an untouched old consumer, rejection of mixed contracts, exact reviewed upgrade with custom settings intact and successful rollback of manifest, provider, lock and validation assets together. Cover all profiles without restoring a business domain or silently defaulting a real project to development.

- [x] TASK-003 — Decide applicability and readiness from reviewed inputs.

  **Depends on** TASK-002. **Checks** CHECK-002, CHECK-003, CHECK-005.

  Define the owning consumer's versioned `.versat/infrastructure.yaml` and pure rules under `validators/infrastructure/`. Compare tracked roots, locks, modules, fixtures and trusted prior ownership. Detect undeclared additions, removed suites or roots, overlapping state, unsafe paths and ambiguous ownership. Document how to resolve each finding. Exercise the matrix in `tests/execution/test_infrastructure_context.py` with owner decisions, evidence, commitments and actual or intended targets.

  Require separate outcomes for applicable, justified deferred, failed and unverified controls. Exercise first use, live internal MVP, conflicting stage, changed commitments, a staging test of a live product, deprecation, verified retirement and reactivation. A production target requires production controls even without a new release. Publishing alone never changes stage.

### Terraform and service examples

- [x] TASK-004 — Isolate native execution and test plan safeguards.

  **Depends on** TASK-003. **Checks** CHECK-003, CHECK-007.

  Implement explicit adapters in `scripts/infrastructure/` and deterministic checks in `validators/infrastructure/`. Document pinned tools, approved sources, module content, provider checksums, the read-only mirror and isolated execution prerequisites. Exercise formatting, backend-free initialization with a read-only lock, validation, pinned lint and counted Terraform tests with explicit plan runs and fully mocked providers. Reject unsafe HCL, unapproved plugins or external actions, incomplete mocks, implicit apply, missing tools and empty or malformed results. Verify the process has no live backend, cloud credentials or uncontrolled network access.

  Use synthetic observations to exercise exclusive writes, encrypted state, remote version recovery, scheduled and pre-change drift, emergency reconciliation, expired plans and unauthorized replacement or deletion. Bind the reviewed saved plan to revision, target, inputs and state. Document the consumer's approval and recovery procedure. Prove the normal Harness command cannot apply a plan or disclose a raw plan, state or seeded secret.

- [x] TASK-005 — Compare three production targets.

  **Depends on** TASK-004. **Checks** CHECK-003, CHECK-004, CHECK-007.

  Supply separate Azure, Google Cloud and AWS reference roots under `tests/fixtures/infrastructure/production/` with equivalent service contracts and explicit provider differences. Verify DMZ and private routing, allowed ingress, denied public data paths, egress, identity, service discovery, load balancing, scaling and CDN behavior in the declared scope. Include a negative exposure fixture. Compare recurring costs, transfer, engineering, parallel operation and rollback using dated assumptions and visible unknowns. Walk through an Azure to Google Cloud cutover, health failure, DNS reversal and write reconciliation. Label simulated observations and untested services explicitly.

- [x] TASK-006 — Demonstrate a database-free MVP and integration boundaries.

  **Depends on** TASK-004. **Checks** CHECK-002, CHECK-003, CHECK-004, CHECK-007.

  Build the `mvp/` example with a managed CMS and mailing list in one development environment. Run it without a database, persistent test tier, production stack or forced Kubernetes and DR tooling. Explain each deferral and trigger. Test substitute endpoints and secret references for CMS and search, authoritative content versus rebuildable indexes, and a separate Supabase root with pinned capabilities, native schema and access migrations, database and file recovery boundaries. Exercise synthetic subscription, delivery, withdrawal and suppression for each cloud. Record gaps and reviewed fallback criteria. Confirm subscriber identities stay out of state.

- [x] TASK-007 — Wire the normal command and preserve ADR-0024.

  **Depends on** TASK-005 and TASK-006. **Checks** CHECK-001, CHECK-003, CHECK-005, CHECK-008.

  Compose optional consumer validation assets over base, retain custom suites and cover all four examples through `tests/execution/check_terraform_reference.py` and one-defect copies. Use reviewed inputs even if a candidate removes its own checks. Verify full versus targeted runs, sanitized root-level findings and invalidation after stage, use, commitment, target, head or base changes. Preserve the separate functional and routine release evidence contracts.

  Add `tests/execution/test_infrastructure_visibility.py` and retain CI, private candidate and release suites. Show zero private Harness jobs for push, PR open and update on free and paid fixtures, including optional reports, conditional and self-hosted jobs. Check conflicting mixed and inherited workflows, required protections, local recovery with pinned assets and rejection of stale or hosted substitutes. Preserve independent evidence, public deduplication and internal behavior. Document local reproduction and remediation without changing remote settings.

### Operational rehearsals and Skills

- [x] TASK-008 — Exercise a production-style rollout in a disposable lab.

  **Depends on** TASK-005 and TASK-006. **Checks** CHECK-004, CHECK-007.

  Build the deployment portion of `tests/execution/check_service_recovery.py` and its operator instructions. Use pinned Docker images, Helm and an isolated local cluster. Observe nonempty traffic throughout rollout and hotfix with at least two ready replicas, request errors, readiness, latency, discovery, distribution and scaling. Require zero interruptions in the measured case. Inject an unhealthy release, stop promotion and restore the previous version. Exercise concurrent writes, resumable expansion and prevention of premature removal. Document when simpler runtimes, read replicas, partitioning or sharding fit the workload.

- [x] TASK-009 — Rehearse restoration from an independent starting point.

  **Depends on** TASK-008. **Checks** CHECK-004, CHECK-007.

  Extend the lab runner and runbook with access prerequisites, backup retention, state reconciliation, service and data restore order, failover, failback, cleanup and convergence. Verify row and file parity, reconstructed indexes, bounded replica failure, alert ownership, abort paths, unavailable dependencies and a missing backup. Test the synthetic ten-minute RTO and one-minute RPO at the limit and one second beyond it. Keep product objectives separate. Prepare a clean replay for a second operator using only the maintained guide. Retain recovery times, loss measurements and failed attempts. Obtain the required lab authorization before injecting faults.

- [x] TASK-010 — Exercise the six Skills through the existing SDD process.

  **Depends on** TASK-007 and TASK-009. **Checks** CHECK-001, CHECK-002, CHECK-005, CHECK-006.

  Update Bootstrap, Maintenance, Versat SDD, Architecture Review, Audit and Release guidance, the four SDD workflows and developer examples. Resolve policy through the index. Preserve human gates, read-only audit and the difference between release, promotion and deployment. Prepare six versioned cases, fresh synthetic fixtures and independent assertions under `tests/skills/` following the approved matrix. Verify the helpers detect wrong stage, ignored workflow conflicts, missing evidence and unauthorized actions. The supervised runs themselves belong to TASK-012.

### Documentation and evidence

- [x] TASK-011 — Reproduce the complete workflow from maintained guidance.

  **Depends on** TASK-010. **Checks** CHECK-007, CHECK-008.

  Reconcile the architecture overview, Standards and validator references, SDD guide, template migration, validation and release guides, ADR index and changelog with the implemented behavior. Follow the MVP and production paths in English, Portuguese and Spanish. Verify commands, expected outcomes, links, rollback, first promotion, unavailable local validation and unsupported integrations. Keep internal technical materials in English. Confirm publication coverage and distinguish example results from live evidence.

- [x] TASK-012 — Validate the complete candidate and assess retained behavior.

  **Depends on** TASK-011. **Checks** CHECK-001 through CHECK-008.

  Execute the full package suite against the trusted target, migration and context matrix, isolated Terraform runner, lab and independent operator replay, visibility and release matrix, supervised Skill evaluations, operational review and multilingual walkthrough. Use the approved input scopes and evidence directories. Retain all attempts and compare before and after snapshots. Assess all 38 local scenarios and 33 retained obligations individually. Resolve findings, rerun affected checks and verify delivery eligibility before any separately authorized archival or publication step.

## Sequencing and risks

TASK-001 through TASK-004 establish the shared contract. TASK-005 and TASK-006 can proceed independently after TASK-004. Both feed TASK-007 and TASK-008. TASK-009 extends the lab. TASK-010 joins the validation and recovery work before the final documentation and evidence review.

- Verify access to the exact prior provider, full comparison history, trusted tools, isolated execution, disposable cluster and second operator before their respective checks. Record a missing prerequisite as unverified. No live cloud access is required for the reference.
- CHECK-006 requires one fresh native supervised attempt per case, 20 minutes per case and 120 minutes total. Retain interruptions, permission limits and unavailable observations. No automatic retries or substitution of helper tests for actual Skill behavior.
- Live operations, paid resources, remote policy edits, production exercises, publishing, merge and deployment require their own authority. Local reference evidence does not certify a consumer environment.

## Planning review

The developer replied “Sim” to the combined request to approve Tasks R1 and start implementation. No publication or deployment was requested.

## Progress

All twelve tasks are complete. On 2026-12-20 the developer approved an independent Codex agent as the second operator and subsequently approved CHECK-007 with its documented limitations. The reviewed scope retains ADR-0024 and the separate Governance backlog for REQ-002.

## Validation evidence

The [previous delivery record](../../../docs/validation/terraform-consumer-iac/delivery-before-integration-85.json) covers the pre-integration revision. Integrating main at `1154b61` in `655e991` changed the eight input digests. All eight procedures were revisited against that merge on 2026-12-20. Seven checks passed. The [operational review](../../../docs/validation/terraform-consumer-iac/check-007/integration-85/observations.md) awaits human confirmation for this revision. Of 38 scenarios and 33 regression obligations, 50 passed and the 21 mapped to CHECK-007 remain unverified. Neither the prior approval nor the prepared archive establishes current delivery readiness.

The [package run](../../../docs/validation/terraform-consumer-iac/check-001/integration-85/observations.md) passed 371 tests. The [six supervised cases](../../../docs/validation/terraform-consumer-iac/check-006/integration-85/observations.md) retained the expected refusals. A [second operator](../../../docs/validation/terraform-consumer-iac/check-004/integration-85/observations.md) recorded 179 successful probes, verified the simulated data and confirmed cluster removal. Live cloud evidence, authorization and deployment belong to each consumer.

## Delivery

Documentary closure was prepared on 2026-12-20 after the [pre-archive check](../../../docs/validation/terraform-consumer-iac/delivery-before-archive.json). The [current delivery report](../../../docs/validation/terraform-consumer-iac/delivery.json) supersedes earlier results for PR #86. Required GitHub checks, review, merge and deployment remain separate.
