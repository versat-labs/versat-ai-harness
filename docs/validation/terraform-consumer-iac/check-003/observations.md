# Offline Terraform

The development root ran one built-in plan. The production fixture ran one plan each for Azure, Google Cloud, AWS and Supabase. Each ran format, backend-free read-only initialization, validation, built-in TFLint and counted Terraform tests. The Linux arm64 tool and provider selections are in the [catalog](../../../../scripts/infrastructure/providers.json), adapter constants and root locks. Terraform 1.14.5 and TFLint 0.60.0 ran in read-only Alpine containers with no network and no cloud environment passed. No live account, state, routing or delivery was tested.

The initial provider fixtures omitted extracted hashes, which made validation reject the cache. Both checksum forms were verified and retained. A first wrapper attempt passed the suites and failed the consumer changelog check. The synthetic change added its missing entry. The subsequent wrapper passed, followed by the current counted run with stronger network assertions. The two exit-1 runs below are deliberate single defects, explicit apply in the MVP and public data exposure in Azure. The targeted unit run bypassed readiness as expected.

```text
mock plans 1
development full 0
development ('--suite', 'unit') 0
development full 1
mock plans 4
production full 0
production full 1

Additional independent mutations
provider rejected
alias rejected
lock rejected
mock rejected
override rejected
empty rejected
implicit rejected
module rejected
action rejected
plugin rejected
tools missing rejected 2
malformed HCL rejected and marker absent
block changed stage
block changed use
block changed target
block changed commitments
removed inventory rejected

```
