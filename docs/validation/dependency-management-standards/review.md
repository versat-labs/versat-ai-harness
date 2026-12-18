# Issue 31 implementation review

The [development record](development.json) identifies the reviewed files by input digest, the comparison commit, the local environment and the observation dates. The [Tasks](../../../specs/archive/dependency-management-standards/tasks.md) are archived with documentary closure prepared. Initial qualification passed on macOS and Linux. The local review covers 16 acceptance scenarios and 17 retained regression obligations. Archive preparation and remote delivery are separate.

## Resolution and verification

- The [pre-migration record](base-macos.json) describes the observed resolution of the original three requirements on the Mac. The adoption path matches the original manifest digest and Git commit. The [Linux reproduction](base-linux.json) verified the eight original packages against the retained adoption resolution. Neither record describes historical deployments.
- The reference adds packaging 25.0 for version constraints, markers and extras. The installed validation toolchain and public sample used separately prepared PyPI wheels. Only the two observed ARM64 targets have been exercised.
- On each OS, CHECK-002 used a clean disposable provider snapshot and two installations each of the Harness and sample. The provider ID in that result identifies the disposable snapshot. The original project checkout stayed unchanged. An intentionally inconsistent direct pin failed, restoration passed, two compatible proposals matched and rollback restored the original consumer bytes. A generated package patch can still require a changelog entry. The ordinary wrapper retains that failure.
- Private verification used local fixture repositories and simulated GitHub responses. The change and release paths accepted matching reports with eight public packages. Review rejected missing dependency evidence, expired evidence and altered inputs for the change, and a changed release contract for the release. Existing composition tests kept private validation local and flagged an existing workflow for review. Real service enforcement remains unverified.
- Docker Desktop reused the existing local environment on the Mac. No VM was provisioned. The temporary Debian 12 ARM64 container ran CPython 3.11.18 as a non-root user without network, added capabilities or host mounts. The [record](development.json) includes the image digest, image ID and matching input digests. Both Linux and macOS reproduced each graph within their target. Compiled wheels can have different hashes across targets.
- Both platforms passed the same adoption, proposal and rollback rehearsal. The weekly example stayed disabled. Subsequent two-platform qualification is limited to changes that can affect compatibility.

## Advisory control

The Harness and public sample used current private cache entries from the reviewed GitHub feed. A public PyYAML control used version metadata only. The normalized spelling alone missed a known alert during development. The adapter now also queries the distribution spelling. The same observation produced a block on introducing 5.3.1, inherited risk for an unchanged 5.3.1 and no remaining match after moving to 6.0.2. The first fix reported was 5.4. Shared results contain digests and counts. Local authorized diagnostics provide the advisory, path and remediation. Refresh before reuse at expiry or on known source changes.

## Adoption and maintenance

The English, Portuguese and Spanish validation and maintenance guides point to the [same procedure](../../guides/project-validation.md#managed-dependencies). Each walkthrough used the public fixture and checked success, conflicting direct version, restoration and missing lookup authority. Additional probes rejected a damaged hash, a missing transitive pin and an embedded package index without rewriting the inputs. The saved exit codes use 0 for success, 1 for a violation and 2 for unavailable verification.

The Standard applies conditionally through the core index. No parallel Skill policy, additional owner form or new approval was introduced. A compatible patch uses normal validation. A library changing its public range still needs the existing compatibility review and required test suite. Reproducibility covers its build and does not force exact consumer versions.

The weekly schedule is commented out. The sample can be enabled through a trusted local scheduler or disabled by removing that job. Ordinary validation passed with scheduling disabled. A configured job with no successful observation in its current interval would remain unverified. No recurring operation, remote PR, publication or deployment was requested or observed.

## Component and publication review

The [macOS wheel inventory](components-macos.json) matches the nine Harness versions and eight sample versions to twelve distinct artifacts, with metadata and notice digests extracted from local wheels. These are validation inputs. No wheels or downloaded package code are included in the proposed distribution. The [Linux inventory](components-linux.json) covers the same twelve versions and the separate uv compiler. The twelve notice sets matched across platforms. Both environments used uv 0.13.10 for local regeneration, supplied by Homebrew on macOS and a PyPI wheel on Linux. The implementation adds original adapters, tests, example configuration and documentation. This review did not establish a right to redistribute the repository, its history or third-party software.

Distribution disposition is **defer**. The repository owner must identify authorized reviewers and supply verifiable grants and scope before distribution review. For a missing grant, the rights owner must supply it or exclude the affected material. For conflicting terms, the licensing reviewer must reconcile the terms or require replacement. For sensitive material, the security reviewer must remediate and recheck the proposed surface. For missing reviewer authority, the accountable owner must designate the reviewer and record that authority. These are review cases under the existing Licensing and Publication Standard. A successful package check clears none of them.

## Development evidence by scenario

Numbering follows Design R1. Each row identifies evidence for one assessment in Tasks. CHECK-002 covers both macOS and Linux.

| Local scenario | Evidence available |
| --- | --- |
| REQ-001.1 | Provider matrix tests count the shared Standard once. Empty repository discovery returns no dependency result. Existing provider cases reject broken locks. |
| REQ-001.2 | Temporary Git cases cover two roots, missing pairs, new and deleted inputs, symlinks, uncovered formats and a pinned native adapter. |
| REQ-001.3 | Workflow tests select one full event check. The local wrapper and private report replays use the reviewed target. No hosted private validation was added. |
| REQ-001.4 | Inspection and targeted tests preserve offline and partial behavior. The ordinary command runs the required suites without a monitoring field. |
| REQ-002.1 | Two clean installations per project matched on each OS, with four installations on macOS and four on Linux. |
| REQ-002.2 | The real consumer probes detected drift, missing transitive metadata, an invalid hash and a prohibited source. The restored lock passed. |
| REQ-002.3 | The graph test retains a library range and checks markers, extras and cycles. Consumer regression tests keep failing required checks effective. |
| REQ-002.4 | All three guide paths reproduced drift and repair. The consumer reverted to its original tracked bytes and earlier provider. |
| REQ-004.1 | Public observations include source, time and exact coverage counts. Low and moderate cases remain visible in restricted details. |
| REQ-004.2 | The public critical control blocked introduction. The synthetic transitive finding retains a path and remediation fallback without a patched version. |
| REQ-004.3 | An unchanged affected version stayed visible. A stricter decision still blocked it. |
| REQ-004.4 | Authority tests exercise revoked evidence, unknown issuers, missing mitigation, changed scope and expiry. Both report variants enforce freshness. |
| REQ-004.5 | Incomplete observations, unknown severity and old results cannot pass. The private replay checked omission and input mismatches. |
| REQ-005.1 | Two proposals matched, two compatible pins were grouped and a major upgrade stayed separate. The rehearsal also checked pre-1.0 grouping, security priority and a conflict. |
| REQ-005.2 | Maintenance guidance separates activation from observed operation. The example remained inactive. |
| REQ-005.3 | Validation ran without a scheduler. Proposal generation did not change the source or its provider reference. |

| Retained impact and scenario | Evidence available |
| --- | --- |
| 1.2 | The clean provider fixture verified the expanded Standards lock. |
| 1.3 | Profile selection retained overlapping technologies and the migration Standard. |
| 1.5 | Provider contract cases exercise invalid references and dirty providers before execution. |
| 2.0 | The hash-checked installations reproduced each reachable graph on macOS and Linux using the same reviewed inputs. |
| 3.0 | Library range support and separate compatibility tests remain in force. ADR-0027 remains indexed. |
| 4.0 | Public name authorization precedes lookups. The workflow uses read access. Shared summaries omit dependency paths. |
| 5.1 | The component inventory binds versions, wheel hashes and notice digests. Grants and reviewer authority remain unverified. |
| 5.2 | The distribution review above defers all four unresolved cases. |
| 6.1 | Existing consumer and CI cases preserve seeded failures independently of package resolution. |
| 6.2 | Targeted suite results cannot replace full checks. |
| 6.3 | Runner cases preserve attempt history, timeouts, interruptions and empty-suite failures. |
| 6.4 | Inspection with an unusable policy still succeeds without creating an attempt. SDD inspection reads input digests only. |
| 7.1 | Visibility composition selects local Python assets only for a private consumer. |
| 7.2 | Event selection tests check the public PR, default-branch and feedback paths separately. |
| 7.3 | The legacy workflow remains flagged for review. The original custom test and the prior checkout survive adoption and rollback. |
| 8.1 | The three guides link to common prerequisites, commands, recovery and private execution instructions. |
| 8.2 | Recorded per-language exit codes match the documented results. Both platform rehearsals confirmed adoption and rollback. |
